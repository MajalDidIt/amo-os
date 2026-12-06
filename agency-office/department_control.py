"""Owner-operated department claim gate; review evidence stays in the ledger."""
import json

import council
import work_execution
import work_timeline


def _setup(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS department_controls (
        section TEXT PRIMARY KEY, paused INTEGER NOT NULL, note TEXT NOT NULL,
        changed_at TEXT NOT NULL)""")


def status(conn,section):
    _setup(conn)
    row=conn.execute("SELECT paused,note,changed_at FROM department_controls WHERE section=?",(section,)).fetchone()
    return dict(section=section,paused=bool(row[0]) if row else False,
                note=row[1] if row else None,changed_at=row[2] if row else None)


def all_status(conn,departments):
    _setup(conn)
    return {section:status(conn,section) for section in departments}


def change(conn,data,departments):
    section=data.get("section")
    if not isinstance(section,str) or section not in departments:
        raise ValueError("Choose an existing department.")
    if set(data)-{"action","section","note","request_id"}:
        raise ValueError("Department control accepts only a section and reason.")
    note=council.line(data.get("note"),400,"Owner reason")
    paused=data["action"]=="department-pause"
    current=status(conn,section)
    if current["paused"]==paused:
        raise ValueError("Department already "+("paused." if paused else "resumed."))
    changed_at=council.timestamp()
    conn.execute("INSERT OR REPLACE INTO department_controls VALUES(?,?,?,?)",
                 (section,int(paused),note,changed_at))
    canceled=0
    if paused:
        # The bounded OmniRoute rehearsal depends on both Design and QA.
        # Persist cancellation even if a floor is resumed before its polling
        # loop next observes the pause. Never revive work merely by unpausing.
        if section in ('Design','QA') and conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='omni_task_runs'").fetchone():
            for identity,doc in conn.execute('SELECT id,doc FROM omni_task_runs').fetchall():
                job=json.loads(doc)
                if job['status'] in ('Stopped','Failed','Hold','Owner review'):
                    continue
                job.update(status='Hold',error='Department paused; request invalidated and new Owner approval required',revision=job['revision']+1)
                job['events'].append(dict(at=changed_at,event='Owner floor pause',section=section,note=note))
                conn.execute('UPDATE omni_task_runs SET doc=? WHERE id=?',(json.dumps(job),identity))
        for run_id,doc in conn.execute("SELECT id,doc FROM runs"):
            run=json.loads(doc)
            if run.get("section")!=section or run.get("execution",{}).get("state")!="Claimed":
                continue
            previous=run["status"]
            work_execution.finish(run,"Canceled",owner_reason="Department paused: "+note)
            run["revision"]+=1
            run["trail"].append("Amo paused "+section+" model claims: "+note)
            work_timeline.stamp(run,"Amo",previous,kind="control")
            conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run_id))
            canceled+=1
    return dict(section=section,paused=paused,note=note,changed_at=changed_at,canceled_claims=canceled)
