"""Lease, requeue, and receipt policy for explicitly requested local runs."""
import hashlib
import hmac
import json
import secrets
from time import time as now
import work_timeline

from council import line
from model_runtime import MODEL
import task_routing
import work_schedule

DEFAULTS = {"seconds": 90, "output_tokens": 320}
NEW_DEFAULTS = {"seconds": 90, "output_tokens": 2048}
FAILURES = frozenset({"timeout","malformed","unavailable","refused","truncated","canceled"})


def limits(settings):
    if not isinstance(settings,dict) or settings.keys()-DEFAULTS.keys():
        raise ValueError("Provide local time and output limits only.")
    result = NEW_DEFAULTS | settings
    for key, low, high in (("seconds",5,120),("output_tokens",64,4096)):
        if type(result[key]) is not int or not low <= result[key] <= high:
            raise ValueError(f"{key} must be a whole number between {low} and {high}.")
    return result


def policy(run):
    configured=run.get("execution_limits",DEFAULTS)
    return dict(provider="Ollama",model=MODEL,network="loopback only",fallback=False,
                limits=configured,context_tokens=8192 if configured["output_tokens"]>512 else 4096,
                route=task_routing.assess(run))


def visible(run):
    current=run.get("execution")
    if current and current["state"]=="Claimed" and now()>=current["deadline"]:
        return dict(current,state="Expired")
    return current


def public(run):
    public_run = {key:value for key,value in run.items() if key!="_claim_digest"}
    if "execution" in run:
        public_run["execution"]=visible(run)
    if start:=work_schedule.visible(run):
        public_run["start_schedule"]=start
    return public_run


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _fingerprint(run):
    packet={key:run.get(key) for key in ("id","revision","template","contract_version",
                                       "brief","source","profile_facts","handoff","task_requirements")}
    if "not_before" in run:
        packet["not_before"]=run["not_before"]
    artifacts=run.get("artifact_versions") or run.get("profile_versions") or []
    packet["previous_version"]=artifacts[-1]["version"] if artifacts else None
    if run.get("roadmap_link"):
        packet["roadmap_link"] = run["roadmap_link"]
    from assignment_notes import context
    if notebook:=context(run): packet["notebook_context"]=notebook
    return digest(json.dumps(packet,sort_keys=True,ensure_ascii=True))


def _active(run):
    return run.get("execution",{}).get("state")=="Claimed"


def finish(run,state,**metadata):
    if not _active(run):
        return
    result=run["execution"]
    t=now()
    result.update(state=state,ended_at=t,elapsed_seconds=round(max(0,t-result["claimed_at"]),2), **metadata)
    run.pop("_claim_digest",None)


def _ticket(run, token, *, allow_expired=False):
    if not _active(run) or not isinstance(token,str) or len(token)>100 or not hmac.compare_digest(
            run.get("_claim_digest",""),digest(token)):
        raise PermissionError("The live execution ticket is required.")
    if not allow_expired and now()>=run["execution"]["deadline"]:
        raise ValueError("The execution claim expired. Refresh and claim again.")


def lease(run,data,seat):
    if run.get("workflow") not in (3,4) or run["status"]!="Worker":
        raise PermissionError("Execution claims are for the assigned artifact writer.")
    operation=data.get("operation")
    if data.keys() & {"limits","execution_limits","model","provider","fallback"}:
        raise ValueError("Only the owner can set execution limits; the route is fixed.")
    if operation=="claim":
        if policy(run)["route"]["decision"]!="local_draft":
            raise ValueError("This task cannot run in the current local model runner; use human review or revise the Owner work order.")
        current=visible(run)
        if current and current["state"]=="Claimed":
            raise ValueError("Another execution already holds this assignment.")
        if current:
            history=run.setdefault("execution_history",[])
            if len(history)>=19:
                raise ValueError("Execution attempt limit reached. The owner can requeue a new order.")
            if _active(run):
                finish(run,"Expired")
            history.append(run["execution"])
        token=secrets.token_urlsafe(24)
        t=now()
        configured=policy(run)
        run["revision"]+=1
        run["_claim_digest"]=digest(token)
        run["execution"]=dict(**configured,state="Claimed",actor=seat["id"],claimed_at=t,
                              deadline=t+configured["limits"]["seconds"],source_digest=_fingerprint(run))
        return {"claim":token,"limits":configured["limits"]}
    if operation not in ("check","fail"):
        raise ValueError("Choose claim, check, or fail.")
    _ticket(run,data.get("claim"),allow_expired=operation=="fail")
    if operation=="fail":
        failure=data.get("failure")
        if not isinstance(failure,str) or failure not in FAILURES:
            raise ValueError("Choose a supported execution failure.")
        finish(run,"Expired" if visible(run)["state"]=="Expired" else "Failed",failure=failure)
        run["revision"]+=1
    return {}


def check_submission(run,data):
    claim=data.get("claim")
    if _active(run) or claim is not None:
        _ticket(run,claim)
        tokens=data.get("output_tokens")
        if tokens is not None and (type(tokens) is not int or
                not 0 <= tokens <= run["execution"]["limits"]["output_tokens"]):
            raise ValueError("Reported output exceeds the owner-approved token limit.")
        inputs=data.get("input_tokens")
        # Legacy small calls use 4096 context; expanded calls use 8192.
        # At most two calls contribute to the combined usage receipt.
        # This validates a client report; it is not a provider billing meter.
        input_limit=16384 if run["execution"]["limits"]["output_tokens"]>512 else 8192
        if inputs is not None and (type(inputs) is not int or not 0<=inputs<=input_limit):
            raise ValueError(f"Reported input tokens must be a whole number from 0 to {input_limit}.")
        return True
    if data.keys() & {"output_tokens","input_tokens"}:
        raise ValueError("Usage requires a live execution claim.")
    return False


def owner_control(run,data,action):
    if run.get("workflow") not in (3,4) or run["status"] not in ("Worker","Independent QA"):
        raise ValueError("Only a pending writer or independent QA seat may be changed.")
    if type(data.get("revision")) is not int or data["revision"]!=run["revision"]:
        raise ValueError("Assignment changed; refresh the ledger.")
    note=line(data.get("note"),400,"Owner reason")
    if action=="cancel-execution":
        if not _active(run):
            raise ValueError("This assignment has no execution claim to cancel.")
        finish(run,"Canceled",owner_reason=note)
        event="Amo canceled execution: "+note
    else:
        key,section=("seat",run["section"]) if run["status"]=="Worker" else ("qa_seat","QA")
        number=data.get("seat_number")
        if type(number) is not int or not 1<=number<=10 or number==run[key]:
            raise ValueError("Choose a different worker seat from 1 to 10.")
        event=f"Amo reassigned {section} worker {run[key]} → {number}: {note}"
        run.update({key:number,"role":f"{section} worker {number}"})
        run["seat_reassignments"]=run.get("seat_reassignments",0)+1
        finish(run,"Reassigned",owner_reason=note)
    run["revision"]+=1
    run["trail"].append(event)
    work_timeline.stamp(run,"Amo",run["status"],kind="control")
    return run
