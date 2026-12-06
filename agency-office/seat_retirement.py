"""Owner-controlled seat retirement; all changes use the caller's write transaction."""
import hashlib
import json

import agent_access
import council
import roadmap_work
import seat_retirement_preview as planning
import work_execution
import work_timeline

QUARANTINED="Quarantined"


def preview(conn, identity, seats, departments):
    result=planning.inspect(conn,identity,seats,departments)
    if identity in agent_access.retirement_rows(conn):
        raise ValueError("This seat is retired.")
    last_event=None
    if conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_key_events'").fetchone():
        last_event=conn.execute("SELECT MAX(seq) FROM agent_key_events WHERE seat=?",(identity,)).fetchone()[0]
    revision=hashlib.sha256(json.dumps([result,last_event],sort_keys=True).encode()).hexdigest()
    return dict(result,revision=revision)


def require_available(conn, run, seats):
    stages=planning.stages_for(run)
    if not stages or run["status"] in planning.TERMINAL:
        return
    for identity in agent_access.retirement_rows(conn):
        if identity in seats and planning._relationships(seats[identity],run,stages):
            raise ValueError("This work depends on a retired seat. Choose a different work order or available seat.")


def retire(conn,data,seats,departments):
    identity=data.get("seat_id")
    if not identity or data.get("confirm_seat")!=identity:
        raise ValueError("Type the exact seat ID as confirmation.")
    note=council.line(data.get("note"),400,"Owner retirement reason")
    check=preview(conn,identity,seats,departments)
    if data.get("expected_preview")!=check["revision"]:
        raise ValueError("Seat retirement preview changed; refresh it before confirming.")
    if check["unclassified_open_runs"]:
        raise ValueError("Resolve unclassified open work before retiring a seat.")
    at=council.timestamp()
    quarantined=[]
    for item in check["affected"]:
        rid=item["run_id"]
        row=conn.execute("SELECT doc FROM runs WHERE id=?",(rid,)).fetchone()
        run=json.loads(row[0])
        previous=run["status"]
        work_execution.finish(run,"Canceled",owner_reason="Seat retired: "+identity)
        run["revision"]+=1
        run.update(status=QUARANTINED,role=QUARANTINED,
                   quarantine=dict(seat_id=identity,previous_stage=previous,reason=note,at=at))
        run["trail"].append("Amo quarantined work after retiring "+identity+": "+note)
        work_timeline.stamp(run,"Amo",previous,kind="control")
        roadmap_work.sync(conn,run)
        conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),rid))
        quarantined.append(rid)
    revoked=agent_access.owner_access(conn,{"action":"agent-revoke","seat_id":identity},seats)
    conn.execute("""CREATE TABLE IF NOT EXISTS agent_retirements (
        seat TEXT PRIMARY KEY, archived_at TEXT NOT NULL, note TEXT NOT NULL,
        quarantined_runs TEXT NOT NULL)""")
    conn.execute("INSERT INTO agent_retirements VALUES(?,?,?,?)",(identity,at,note,json.dumps(quarantined)))
    return dict(seat_id=identity,archived_at=at,credential="retired",
                key_revocation=revoked["credential"],quarantined_runs=quarantined)
