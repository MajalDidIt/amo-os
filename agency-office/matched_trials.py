"""Pre-registered, owner-reviewed comparisons. No route changes or model calls."""
import hashlib
import json
import uuid

from council import line, timestamp
from profile_work import start as profile_start, current
import task_routing
import work_execution

MIN_CASES = 10


def start(conn, data, departments):
    a,b = data.get("design_seat"),data.get("challenger")
    if type(b) is not int or not 1<=b<=10 or a==b:
        raise ValueError("Choose two different Design workers.")
    if not data.get("tester_lens"):
        raise ValueError("Select a Tester Lab audience for the comparison.")
    requirements=task_routing.declaration(data)
    limits=work_execution.limits(data.get("execution_limits",{}))
    runs=[profile_start(dict(data,design_seat=s),uuid.uuid4().hex,departments) for s in (a,b)]
    for run in runs:
        run["execution_limits"]=limits
        if requirements:
            run["task_requirements"]=requirements
    lab=runs[0]["tester_lab"]
    group=json.dumps([sorted([a,b]),data["qa_seat"],lab["lens"],lab["rubric_version"]])
    signature=hashlib.sha256(" ".join(runs[0]["brief"].casefold().split()).encode()).hexdigest()
    conn.execute("""CREATE TABLE IF NOT EXISTS matched_trials(
        id TEXT PRIMARY KEY, peer TEXT NOT NULL, cohort TEXT NOT NULL, brief_hash TEXT NOT NULL,
        receipt TEXT, exclusion TEXT, UNIQUE(cohort,brief_hash))""")
    if conn.execute("SELECT 1 FROM matched_trials WHERE cohort=? AND brief_hash=?", (group,signature)).fetchone():
        raise ValueError("This worker pair already has this brief under the same QA rubric.")
    for r in runs:
        conn.execute("INSERT INTO runs(id,doc) VALUES(?,?)",(r["id"],json.dumps(r)))
    ids=[r["id"] for r in runs]
    conn.execute("INSERT INTO matched_trials VALUES(?,?,?,?,NULL,NULL)",(*ids,group,signature))
    return dict(id=ids[0],runs=ids)


def _candidate(r):
    artifact=current(r)
    review=next((x for x in reversed(r["profile_reviews"]) if artifact and x["version"]==artifact["version"]),{})
    valid=(r["status"] in ("Section CEO","Consultant Room","Head-Chef Engine","Owner review","Closed")
           and review.get("passed") is True and review.get("tester_result",{}).get("outcome")=="clear"
           and all(review["checks"].values()) and artifact["actor"]==f"design/worker-{r['seat']}"
           and review["actor"]==f"qa/worker-{r['qa_seat']}")
    execs=[*r.get("execution_history",[]),r.get("execution",{})]
    route=next((x for x in execs if artifact and x.get("state")=="Completed"
                and x.get("output_version")==artifact["version"]),{})
    return dict(run=r["id"],seat=r["seat"],phase=r["status"],ready=bool(valid),
                artifact=artifact,review=review.get("tester_result"),revisions=len(r["profile_versions"]),
                model=route.get("model"),seconds=route.get("elapsed_seconds"),
                input_tokens=route.get("reported_input_tokens"),output_tokens=route.get("reported_output_tokens"))


def _trials(conn, trial_id=None, *, pending=False):
    if not conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='matched_trials'").fetchone():
        return []
    sql="""SELECT t.id,t.cohort,t.receipt,t.exclusion,a.doc,b.doc FROM matched_trials t
           JOIN runs a ON a.id=t.id JOIN runs b ON b.id=t.peer"""
    rows=(conn.execute(sql+" WHERE t.id=?",(trial_id,)) if trial_id else
          conn.execute(sql+(" WHERE t.receipt IS NULL AND t.exclusion IS NULL" if pending else "")+" ORDER BY t.rowid DESC"))
    trials=[]
    for uid,cohort,receipt,exclusion,left,right in rows:
        x,y=json.loads(left),json.loads(right)
        seats,qa,lens,rubric=json.loads(cohort)
        candidates=[_candidate(r) for r in (x,y)]
        receipt=json.loads(receipt) if receipt else None
        excluded=(exclusion or sorted([x["seat"],y["seat"]])!=seats or
                  any(r["status"] in ("Stopped","Quarantined") or r["qa_seat"]!=qa or
                      r.get("seat_reassignments",0)>0 for r in (x,y)))
        ready=all(c["ready"] for c in candidates)
        if receipt and (not ready or [c["artifact"]["version"] for c in candidates]!=receipt["versions"]):
            excluded=True
        state="Excluded" if excluded else "Recorded" if receipt else "Ready" if ready else "In progress"
        # Both orders get identical declarations and limits when the pair is
        # created. Keep the original cohort for duplicate-brief protection.
        conditions=dict(requirements=x.get("task_requirements"),limits=x.get("execution_limits",work_execution.DEFAULTS))
        trials.append(dict(id=uid,cohort=cohort,brief=x["brief"],facts=x["profile_facts"],lens=lens,
                           qa=qa,seats=seats,rubric=rubric,candidates=candidates,receipt=receipt,state=state,
                           conditions=conditions,exclusion=(json.loads(exclusion)["reason"] if exclusion else None)))
    return trials


def ready(conn):
    return [dict(id=t["id"],brief=t["brief"]) for t in _trials(conn,pending=True) if t["state"]=="Ready"]


def board(conn):
    trials=_trials(conn)
    groups={}
    for t in trials:
        group_key=(t["cohort"],json.dumps(t["conditions"],sort_keys=True))
        g=groups.setdefault(group_key,dict(seats=t["seats"],qa=t["qa"],lens=t["lens"],rubric=t["rubric"],
            conditions=t["conditions"],
            count=0,total=0,excluded=0,results={k:{str(s):0 for s in [*t["seats"],"tie"]} for k in ("utility","creativity")}))
        g["total"]+=1
        if t["state"]=="Excluded": g["excluded"]+=1
        if t["state"]!="Recorded": continue
        g["count"]+=1
        for key in ("utility","creativity"):
            g["results"][key][t["receipt"][key]]+=1
    for g in groups.values():
        if g["count"]<MIN_CASES: g["results"]=None
    return dict(trials=trials,groups=list(groups.values()),minimum=MIN_CASES)


def record(conn,data):
    uid=data.get("id")
    if not isinstance(uid,str) or not uid: raise ValueError("Select a matched trial.")
    trials=_trials(conn,uid)
    if not trials or trials[0]["state"]!="Ready":
        raise ValueError("Both original workers need a current passing QA receipt and no previous ballot.")
    t=trials[0]
    versions=[c["artifact"]["version"] for c in t["candidates"]]
    if versions!=data.get("versions") or data.get("verified") is not True:
        raise ValueError("Verify the source, privacy and authority of both displayed versions.")
    quotes=data.get("quotes")
    if not isinstance(quotes,list) or len(quotes)!=2: raise ValueError("Quote both artifacts.")
    cleaned=[]
    for q,c in zip(quotes,t["candidates"]):
        q=line(q,240,"Artifact excerpt")
        if not any(ch.isalnum() for ch in q) or not any(q in c["artifact"]["content"][k] for k in ("summary","next_step")):
            raise ValueError("Use literal evidence from each profile’s summary or next step.")
        cleaned.append(q)
    choices={k:str(c["seat"]) for k,c in zip("ab",t["candidates"])}|{"tie":"tie"}
    receipt=dict(versions=versions,quotes=cleaned,reason=line(data.get("reason"),500,"Comparison reasoning"),
                 reviewer="Amo",checked_at=timestamp(),verified=True)
    for key in ("utility","creativity"):
        val=data.get(key)
        if not isinstance(val,str) or val not in choices: raise ValueError("Choose A, B or tie for both criteria.")
        receipt[key]=choices[val]
    conn.execute("UPDATE matched_trials SET receipt=? WHERE id=?",(json.dumps(receipt),uid))
    return receipt


def exclude(conn,data):
    uid=data.get("id")
    if not isinstance(uid,str) or not uid or not _trials(conn,uid):
        raise ValueError("Choose an existing comparison.")
    reason=line(data.get("reason"),400,"Exclusion reason")
    receipt=dict(reason=reason,at=timestamp(),actor="Amo")
    if not conn.execute("UPDATE matched_trials SET exclusion=? WHERE id=? AND exclusion IS NULL",
                        (json.dumps(receipt),uid)).rowcount:
        raise ValueError("An exclusion reason is already recorded.")
    return receipt
