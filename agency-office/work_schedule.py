"""Durable not-before admission for explicitly assigned local work."""
from datetime import datetime
import re
from time import time as now

import council
import work_timeline

START_FORMAT=re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z\Z")
WAITING="Waiting for prerequisites"


def parse(value):
    if isinstance(value,str) and START_FORMAT.fullmatch(value):
        try:
            return datetime.fromisoformat(value).timestamp()
        except ValueError:
            pass
    raise ValueError("Scheduled start must be UTC in YYYY-MM-DDTHH:MM:SSZ.")


def set_start(run,value):
    if value is None:
        run.pop("not_before",None)
    else:
        parse(value)
        run["not_before"]=value


def visible(run, *, paused=False):
    start=run.get("not_before")
    if start is None:
        return None
    status=run["status"]
    state=("waiting_for_prerequisites" if status==WAITING else "not_pending" if status!="Worker" else
           "paused" if paused else "waiting_for_time" if now()<parse(start) else "ready")
    return dict(not_before=start,state=state)


def require_ready(run, *, paused):
    schedule=visible(run,paused=paused)
    if schedule and schedule["state"]!="ready":
        if schedule["state"]=="paused":
            raise ValueError("Department paused; scheduled work cannot start.")
        raise ValueError("Scheduled work cannot start before "+schedule["not_before"]+".")


def change(run,data):
    from work_execution import visible as claim

    if run.get("workflow") not in (3,4) or run["status"] not in ("Worker",WAITING):
        raise ValueError("Only a pending typed work order can be scheduled.")
    if type(data.get("revision")) is not int or data["revision"]!=run["revision"]:
        raise ValueError("Assignment changed; refresh its schedule first.")
    if (claim(run) or {}).get("state")=="Claimed":
        raise ValueError("Cancel the active execution claim before changing the schedule.")
    if "not_before" not in data:
        raise ValueError("Provide a UTC start time or null to clear the schedule.")
    reason=council.line(data.get("note"),400,"Owner schedule reason")
    old=run.get("not_before")
    set_start(run,data["not_before"])
    if run.get("not_before")==old:
        raise ValueError("Choose a different scheduled start.")
    run["revision"]+=1
    summary=("set scheduled start to "+run["not_before"] if "not_before" in run else "cleared the scheduled start")
    run["trail"].append("Amo "+summary+": "+reason)
    work_timeline.stamp(run,"Amo",run["status"],kind="control")
    return run
