"""Local seat credentials. No provider, filesystem, or command execution authority."""
import hashlib
import json
import re
import secrets
from datetime import datetime, timedelta, timezone
import profile_work
import work_execution
import assignment_notes
import work_schedule


class AuthenticationError(PermissionError):
    pass


KEY_LIFETIME = timedelta(hours=24)


def utc_now():
    return datetime.now(timezone.utc)


def key_current(expires_at, now):
    if not expires_at:
        return False
    try:
        expiry = datetime.fromisoformat(expires_at)
    except (TypeError, ValueError):
        return False
    return expiry.tzinfo is not None and now < expiry


def directory(departments):
    seats = {}
    for section in departments:
        slug = re.sub(r"[^a-z0-9]+", "-", section.lower())
        roles = [(f"worker-{n}", "Worker", n) for n in range(1, 11)]
        roles.extend([("observer", "Observer", None), ("ceo", "Section CEO", None)])
        for suffix, role, number in roles:
            identity = f"{slug}/{suffix}"
            seats[identity] = dict(id=identity, section=section, role=role, number=number)
    identity = "office/head-chef"
    seats[identity] = dict(id=identity, section=None, role="Head-Chef Engine", number=None)
    return seats


def setup(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS agent_keys(seat TEXT PRIMARY KEY, digest TEXT UNIQUE, updated TEXT NOT NULL)")
    if "expires_at" not in {row[1] for row in conn.execute("PRAGMA table_info(agent_keys)")}:
        conn.execute("ALTER TABLE agent_keys ADD COLUMN expires_at TEXT")
    conn.execute("""CREATE TABLE IF NOT EXISTS agent_key_events(
        seq INTEGER PRIMARY KEY, seat TEXT NOT NULL, event TEXT NOT NULL, timestamp TEXT NOT NULL)""")


def digest(token):
    return hashlib.sha256(token.encode("ascii")).hexdigest()


def retirement_rows(conn):
    if not conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_retirements'").fetchone():
        return {}
    return dict(conn.execute("SELECT seat, archived_at FROM agent_retirements"))


def owner_access(conn, data, seats):
    setup(conn)
    action = data["action"]
    if action == "agent-directory":
        now = utc_now()
        retired=retirement_rows(conn)
        rows = {seat: (active, updated, expires) for seat, active, updated, expires in conn.execute(
            "SELECT seat, digest IS NOT NULL, updated, expires_at FROM agent_keys")}
        def display(seat):
            if seat["id"] in retired:
                return dict(seat,credential="retired",changed_at=retired[seat["id"]],expires_at=None)
            active, updated, expires = rows.get(seat["id"], (False, None, None))
            status = ("issued" if key_current(expires, now) else "expired") if active else (
                "revoked" if seat["id"] in rows else "not issued")
            return dict(seat, credential=status, changed_at=updated, expires_at=expires)
        return {"seats": [display(seat) for seat in seats.values()]}
    identity = data.get("seat_id")
    if not isinstance(identity, str) or identity not in seats:
        raise ValueError("Unknown seat.")
    if action == "agent-history":
        before = data.get("before")
        if before is not None and (type(before) is not int or not 1 <= before <= 2**63-1):
            raise ValueError("Invalid history cursor.")
        rows = conn.execute("SELECT seq,event,timestamp FROM agent_key_events WHERE seat=? "
                            "AND (? IS NULL OR seq<?) ORDER BY seq DESC LIMIT 26",
                            (identity,before,before)).fetchall()
        return dict(seat_id=identity, events=[dict(seq=s,event=e,timestamp=t) for s,e,t in rows[:25]],
                    next_before=rows[24][0] if len(rows)>25 else None)
    if identity in retirement_rows(conn):
        raise ValueError("This seat is retired.")
    now = utc_now()
    expires = (now + KEY_LIFETIME).isoformat(timespec="seconds") if action == "agent-issue" else None
    token = "amo_agent_" + secrets.token_urlsafe(32) if action == "agent-issue" else None
    old = conn.execute("SELECT digest FROM agent_keys WHERE seat=?", (identity,)).fetchone()
    if not token and (not old or not old[0]):
        return dict(seat_id=identity, credential="revoked" if old else "not issued")
    conn.execute("INSERT OR REPLACE INTO agent_keys(seat,digest,updated,expires_at) VALUES(?,?,?,?)",
                 (identity, digest(token) if token else None, now.isoformat(timespec="seconds"), expires))
    event = ("rotated" if old and old[0] else "issued") if token else "revoked"
    conn.execute("INSERT INTO agent_key_events(seat,event,timestamp) VALUES(?,?,?)",
                 (identity, event, now.isoformat(timespec="seconds")))
    result = dict(seat_id=identity, credential="issued" if token else "revoked")
    if token:
        result["token"] = token
        result["expires_at"] = expires
    return result


def authenticate(conn, token, seats):
    if not isinstance(token, str) or not re.fullmatch(r"amo_agent_[A-Za-z0-9_-]{43}", token):
        raise AuthenticationError("Seat key required.")
    setup(conn)
    row = conn.execute("SELECT seat, expires_at FROM agent_keys WHERE digest=?", (digest(token),)).fetchone()
    if not row or row[0] not in seats or not key_current(row[1], utc_now()) or row[0] in retirement_rows(conn):
        raise AuthenticationError("Seat key required.")
    return seats[row[0]]


def eligible(seat, run):
    if run["status"] == "Consultant Room" and run.get("council_plan"):
        return seat["role"] == "Section CEO" and seat["section"] in run["council_plan"]["departments"]
    if run.get("workflow") in (3,4) and run["status"] == "Independent QA":
        return seat["section"] == "QA" and seat["role"] == "Worker" and seat["number"] == run["qa_seat"]
    if not run.get("section") or run["status"] != seat["role"]:
        return False
    if seat["section"] is not None and run["section"] != seat["section"]:
        return False
    return seat["role"] != "Worker" or seat["number"] == run["seat"]


def assignment(run):
    result = dict(id=run["id"], section=run["section"], status=run["status"],
                  brief=run["brief"], revision=run.get("revision", 0), handoff=run.get("handoff"))
    if run.get("project"):
        result["project"] = run["project"]
    if start:=work_schedule.visible(run):
        result["start_schedule"]=start
    if run.get("workflow") in (3,4):
        if run.get("task_requirements"):
            result["task_requirements"]=run["task_requirements"]
        if notebook:=assignment_notes.context(run): result["notebook_context"]=notebook
        result.update(execution=work_execution.visible(run),execution_policy=work_execution.policy(run))
        if run["workflow"] == 3:
            result.update(kind="coworker-profile",profile_facts=run["profile_facts"])
            if run.get("tester_lab"):
                result["tester_lab"] = run["tester_lab"]
        else:
            result.update(kind="department-artifact",contract=run["contract"],
                          source=run["source"],template=run["template"],contract_version=run["contract_version"])
        if run.get("roadmap_link"):
            result["roadmap_link"] = run["roadmap_link"]
        result.update(artifact=profile_work.current(run),qa_review=next(reversed(profile_work.reviews(run)),None))
        if run.get("council_rounds") and run["status"] in ("Consultant Room","Head-Chef Engine","Owner review","Closed"):
            result["council"] = run["council_rounds"][-1]
    return result


def inbox(conn, seat):
    return dict(seat=seat, assignments=[assignment(run) for (value,) in
        conn.execute("SELECT doc FROM runs ORDER BY rowid") if eligible(seat, run := json.loads(value))])
