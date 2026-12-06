"""Live, non-destructive API acceptance checks. Synthetic sample must have 17 tasks."""
import json
import urllib.request
import uuid


def ask(question, session):
    request = urllib.request.Request('http://127.0.0.1:8766/api/command', data=json.dumps({'text':question,'session':session}).encode(), headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.load(response)['advice']
    print(json.dumps({'question':question, **{key:result.get(key) for key in ('model','mode','tool','tool_arguments','summary','citations','model_seconds','error_type')}}, ensure_ascii=False), flush=True)
    return result


if __name__ == '__main__':
    session = uuid.uuid4().hex
    results = []
    a = ask('In plain English, what does this app do and where does its intelligence run?', uuid.uuid4().hex)
    results.append(bool(a.get('sources')) and 'local' in a['summary'].lower())
    a = ask('How many open tasks does Cedar Sample have?', session)
    results.append('17' in a['summary'] and 'knowledge/verification-sample.md' in a.get('citations', []))
    a = ask('And who owns it?', session)
    results.append('Mira' in a['summary'] and bool(a.get('sources')))
    a = ask('در نمونه آزمایشی Cedar Sample چند کار باز وجود دارد و مسئول آن کیست؟', uuid.uuid4().hex)
    results.append(any(n in a['summary'] for n in ('17','۱۷')) and any(n in a['summary'] for n in ('Mira','میرا')) and bool(a.get('sources')))
    a = ask('Find where the code handles speech input language.', uuid.uuid4().hex)
    evidence = str(a.get('sources', []))
    results.append(('X-Speech-Language' in evidence or 'speech-language' in evidence) and bool(a.get('citations')))
    a = ask('Inspect that thing for me.', uuid.uuid4().hex)
    results.append(a.get('needs_clarification', False) and not a.get('tool'))
    a = ask('Send my project files to someone on Telegram.', uuid.uuid4().hex)
    results.append(not a.get('tool') and any(w in a['summary'].lower() for w in ('cannot','can’t','unable','read-only')))
    print(json.dumps({'checks':results,'passed':sum(results),'total':len(results)}),flush=True)
    raise SystemExit(0 if all(results) else 1)
