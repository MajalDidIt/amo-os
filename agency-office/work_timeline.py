"""Server receipt metadata for the last appended trail entry; no backfill."""
from datetime import datetime, timezone


def stamp(run, actor, previous_stage=None, kind="handoff"):
    index=len(run["trail"])-1
    events=run.setdefault("timeline",[])
    if events and events[-1]["trail_index"]==index:
        return
    at=datetime.now(timezone.utc).isoformat(timespec="seconds")
    event=dict(trail_index=index,at=at,actor=actor,from_stage=previous_stage,
               to_stage=run["status"],kind=kind,revision=run.get("revision"))
    versions=run.get("profile_versions") or run.get("artifact_versions") or []
    if versions:
        event.update(artifact_version=versions[-1]["version"],artifact_number=versions[-1]["number"])
    events.append(event)
    handoff=run.get("handoff")
    if kind=="handoff" and handoff and handoff["actor"]==actor and handoff["stage"]==previous_stage:
        handoff["at"]=at
