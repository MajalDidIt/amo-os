"""Reporting routes are recommendations, never permission or execution grants."""
import json
import uuid
from datetime import datetime, timezone
PORTFOLIOS = {
    'delivery': ('Design', 'Web Dev', 'Accessibility', 'Documentation', 'Product', 'Localization'),
    'growth': ('Research', 'Marketing', 'Customer Experience', 'Brand', 'Content'),
    'operations': ('QA', 'Operations', 'Knowledge', 'Data Analysis', 'Finance Review', 'Security Review', 'Independent Audit'),
}
MEMBERSHIP = {department: portfolio for portfolio, departments in PORTFOLIOS.items() for department in departments}
RESERVED = frozenset({'spending', 'publishing', 'access-change'})


def route(departments, risk, *, action='coordinate', stopped=False, paused=False, review_subject=None):
    if (not isinstance(departments, list) or not departments or len(departments) > 18 or
            any(not isinstance(d, str) or d not in MEMBERSHIP for d in departments) or
            len(set(departments)) != len(departments) or
            risk not in ('low', 'medium', 'high', 'unknown') or
            not isinstance(action,str) or action not in RESERVED | {'coordinate'} or
            type(stopped) is not bool or type(paused) is not bool or
            review_subject is not None and not isinstance(review_subject, str)):
        raise ValueError('Valid departments, risk, and coordination action required.')
    if stopped or paused:
        return dict(decision='blocked', coordinator=None, case_required=False)
    portfolios = sorted({MEMBERSHIP[d] for d in departments})
    if risk in ('high', 'unknown') or action in RESERVED or review_subject:
        identity = 'Amo'
    elif len(departments) == 1:
        identity = departments[0].lower().replace(' ', '-') + '/ceo'
    elif len(portfolios) == 1:
        identity = 'office/portfolio-' + portfolios[0]
    else:
        identity = 'office/head-chef'
    return dict(decision='recommendation-only', coordinator=identity,
                case_required=identity == 'Amo' or len(departments) > 1,
                portfolios=portfolios, independent_review=bool(review_subject),
                authority='No access, spending, publishing, or model grant')


def managers():
    return {f'office/portfolio-{key}': dict(id=f'office/portfolio-{key}',
            section=None, role='Portfolio Manager', number=None, portfolio=key)
            for key in PORTFOLIOS}


def _setup(conn):
    conn.execute('CREATE TABLE IF NOT EXISTS coordination_cases(id TEXT PRIMARY KEY,doc TEXT NOT NULL)')


def cases(conn):
    _setup(conn)
    return [json.loads(row[0]) for row in conn.execute('SELECT doc FROM coordination_cases ORDER BY rowid DESC')]


def _save(conn, case):
    conn.execute('INSERT OR REPLACE INTO coordination_cases VALUES(?,?)',
                 (case['id'], json.dumps(case)))
    return case


def _line(value, label):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 1200 or any(ord(c) < 32 for c in value):
        raise ValueError(f'{label} needs 1–1200 characters of plain single-line text.')
    return value.strip()


def _current(conn, identity, revision):
    _setup(conn)
    row = conn.execute('SELECT doc FROM coordination_cases WHERE id=?', (identity,)).fetchone()
    if not row:
        raise ValueError('Unknown coordination case.')
    case = json.loads(row[0])
    if type(revision) is not int or revision != case['revision'] or case['status'] in ('Resolved', 'Stopped'):
        raise ValueError('Coordination case changed or is closed; refresh.')
    return case


def open_case(conn, source, data, *, paused=False):
    if type(data.get('source_revision')) is not int or data['source_revision'] != source.get('revision'):
        raise ValueError('Source changed; refresh before coordination.')
    departments = data.get('departments')
    if not isinstance(departments, list) or source.get('section') not in departments:
        raise ValueError('Include the source department.')
    routing = route(departments, data.get('risk'), action=data.get('requested_action','coordinate'),
                    stopped=source.get('status') in ('Stopped','Quarantined'), paused=paused,
                    review_subject=data.get('review_subject'))
    if routing['decision'] == 'blocked':
        raise ValueError('Source work is stopped or paused.')
    if not routing['case_required']:
        return routing
    evidence, options = _line(data.get('evidence'),'Evidence'), _line(data.get('options'),'Options')
    if any(c['source_id'] == source['id'] and c['source_revision'] == source['revision'] and
           c['status'] not in ('Stopped','Resolved') for c in cases(conn)):
        raise ValueError('An open case already exists for this source version.')
    versions = source.get('artifact_versions',source.get('profile_versions',[]))
    case = dict(id='coord-'+uuid.uuid4().hex, workflow=1, source_id=source['id'],
                source_revision=source['revision'], artifact_version=versions[-1]['version'] if versions else None,
                departments=list(departments), risk=data['risk'], evidence=evidence, options=options,
                requested_action=data.get('requested_action','coordinate'),
                coordinator=routing['coordinator'], routing=routing, revision=0,
                status='Owner review' if routing['coordinator']=='Amo' else 'Coordination',
                created_at=datetime.now(timezone.utc).isoformat(), trail=['Owner opened coordination'])
    case['participants']=['office/portfolio-'+key for key in routing['portfolios']] if routing['coordinator']=='office/head-chef' else []
    case['positions']={}
    if case['participants']:
        case['status']='Portfolio consultation'
    return _save(conn,case)


def source_ready(case, source, paused=False):
    if (source.get('id') != case['source_id'] or source.get('revision') != case['source_revision'] or
            source.get('status') in ('Stopped','Quarantined') or paused):
        raise ValueError('Coordination source changed, stopped, or paused.')


def recommend(conn, identity, actor, revision, note, source, *, paused=False):
    case = _current(conn, identity, revision)
    if case['status']=='Portfolio consultation':
        if actor not in case['participants'] or actor in case['positions']:
            raise PermissionError('Only an affected manager without a recorded position may contribute.')
        source_ready(case,source,paused)
        case['positions'][actor]=_line(note,'Portfolio position')
        case['revision']+=1
        if len(case['positions'])==len(case['participants']):
            case['status']='Coordination'
        case['trail'].append('Affected manager recorded a position')
        return _save(conn,case)
    if actor != case['coordinator'] or actor == 'Amo' or case['status'] != 'Coordination':
        raise PermissionError('This coordinator cannot submit this recommendation.')
    source_ready(case,source,paused)
    case.update(status='Owner review',revision=case['revision']+1,
                recommendation=dict(actor=actor,note=_line(note,'Recommendation')))
    case['trail'].append('Coordinator recommended; no action executed')
    return _save(conn,case)


def assigned(case, identity):
    if case['status']=='Portfolio consultation':
        return identity in case['participants'] and identity not in case['positions']
    return case['status']=='Coordination' and case['coordinator']==identity


def resolve(conn, identity, revision, note):
    # Caller must enforce Owner authentication and fresh source state.
    case = _current(conn,identity,revision)
    if case['status'] != 'Owner review':
        raise ValueError('Wait for a coordinator recommendation.')
    case.update(status='Resolved',revision=case['revision']+1,
                owner_decision=dict(actor='Amo',note=_line(note,'Owner decision')))
    case['trail'].append('Owner recorded a planning decision; no execution grant')
    return _save(conn,case)


def stop(conn, identity, revision, note):
    case = _current(conn,identity,revision)
    case.update(status='Stopped',revision=case['revision']+1,stop_reason=_line(note,'Stop reason'))
    case['trail'].append('Owner stopped coordination')
    return _save(conn,case)
