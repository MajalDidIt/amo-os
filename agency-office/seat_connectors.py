"""First local seat adapter: bounded reads of an existing Graphify snapshot."""
import hashlib
import json
import os
import re
import uuid
from pathlib import Path

from council import timestamp
from context_choice import TEMPLATES
import work_execution

GRAPH_FILE=Path.home()/"amo os documents"/"graphify-out"/"graph.json"
TOOL="graphify.relationships"
TOPICS={"session":"amo_os/session.py","task-lifecycle":"amo_os/skills/manage_task_lifecycle.py",
        "handoff":"amo_os/skills/session_end_handoff.py","foundation":"amo_os/foundation.py"}
MODULES=frozenset([*TOPICS.values(),"amo_os/registry.py","amo_os/runtime.py",
                   "amo_os/skills/prepare_session_start_brief.py"])
RELATIONS=frozenset({"calls","imports","imports_from","references","uses","re_exports","indirect_call"})
MAX_BYTES=4*1024*1024
MAX_CALLS=3


def _signature(stat):
    return [stat.st_dev,stat.st_ino,stat.st_size,stat.st_mtime_ns]


def _file_signature():
    try:
        if GRAPH_FILE.resolve(strict=True)!=GRAPH_FILE.absolute() or not GRAPH_FILE.is_file():
            return None
        return _signature(GRAPH_FILE.stat())
    except (OSError,RuntimeError):
        return None


def _graph():
    initial=_file_signature()
    if not initial or initial[2]>MAX_BYTES:
        raise ValueError("The fixed Graphify snapshot is unavailable or oversized.")
    try:
        with GRAPH_FILE.open("rb") as stream:
            if _signature(os.fstat(stream.fileno()))!=initial:
                raise ValueError("The Graphify snapshot changed while opening.")
            raw=stream.read(MAX_BYTES+1)
            if len(raw)>MAX_BYTES or _signature(os.fstat(stream.fileno()))!=initial:
                raise ValueError("The Graphify snapshot changed while reading.")
        data=json.loads(raw)
    except (OSError,json.JSONDecodeError,UnicodeError):
        raise ValueError("The Graphify snapshot could not be read.") from None
    if not isinstance(data,dict) or not isinstance(data.get("nodes"),list) or not isinstance(data.get("links"),list):
        raise ValueError("The Graphify snapshot needs node-link JSON.")
    nodes={}
    for row in data["nodes"]:
        if isinstance(row,dict) and isinstance(row.get("id"),str) and isinstance(row.get("source_file"),str) and row["source_file"] in MODULES:
            nodes[row["id"]]=row["source_file"]
    allowed=[]
    seen=set()
    for link in data["links"]:
        if not isinstance(link,dict):
            continue
        a,b,relation,confidence=(link.get(k) for k in ("source","target","relation","confidence"))
        if not all(isinstance(s,str) for s in (a,b,relation,confidence)):
            continue
        if (a not in nodes or b not in nodes or nodes[a]==nodes[b] or relation not in RELATIONS or
                confidence not in ("EXTRACTED","INFERRED","AMBIGUOUS")):
            continue
        location=link.get("source_location")
        # Do not project file paths from edge metadata or misattribute an unrelated location.
        if (link.get("source_file") not in (None,nodes[a]) or not isinstance(location,str) or
                not re.fullmatch(r"L\d{1,6}(?:-L?\d{1,6})?",location)):
            location=None
        record=(nodes[a],nodes[b],relation,confidence,location)
        if record not in seen:
            seen.add(record)
            allowed.append(dict(from_module=nodes[a],to_module=nodes[b],relation=relation,
                                confidence=confidence,location=location))
    if not nodes or not allowed:
        raise ValueError("No approved module relationships are present in this snapshot.")
    return dict(snapshot=hashlib.sha256(raw).hexdigest(),signature=initial,
                directed=data.get("directed") is True,links=allowed)


def _setup(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS connector_probe(id TEXT PRIMARY KEY, doc TEXT NOT NULL)")
    conn.execute("""CREATE TABLE IF NOT EXISTS connector_grants(
        seat TEXT NOT NULL, tool TEXT NOT NULL, doc TEXT NOT NULL, PRIMARY KEY(seat,tool))""")
    conn.execute("""CREATE TABLE IF NOT EXISTS connector_events(
        id INTEGER PRIMARY KEY, seat TEXT NOT NULL, tool TEXT NOT NULL, event TEXT NOT NULL, at TEXT NOT NULL)""")


def _probe(conn):
    _setup(conn)
    row=conn.execute("SELECT doc FROM connector_probe WHERE id=?",(TOOL,)).fetchone()
    return json.loads(row[0]) if row else {}


def _grant(conn,seat):
    _setup(conn)
    row=conn.execute("SELECT doc FROM connector_grants WHERE seat=? AND tool=?",(seat,TOOL)).fetchone()
    return json.loads(row[0]) if row else {}


def context_topics(conn,run,seat):
    if seat["role"]!="Worker" or run.get("template") not in TEMPLATES:
        return []
    probe=_probe(conn)
    grant=_grant(conn,seat["id"])
    if (probe and grant.get("enabled") and grant.get("snapshot")==probe.get("snapshot") and
            _file_signature()==probe.get("signature")):
        return list(TOPICS)
    return []


def owner_access(conn,data,seats):
    action=data["action"]
    seat=data.get("seat_id")
    if not isinstance(seat,str) or seat not in seats or data.get("tool")!=TOOL:
        raise ValueError("Select an existing seat and the Graphify adapter.")
    verified=_probe(conn)
    eligible=seats[seat]["role"]=="Worker"
    if action=="connector-probe":
        graph=_graph()
        verified=dict(snapshot=graph["snapshot"],signature=graph["signature"],checked_at=timestamp(),
                      relationships=len(graph["links"]))
        conn.execute("INSERT OR REPLACE INTO connector_probe VALUES(?,?)",(TOOL,json.dumps(verified)))
    grant=_grant(conn,seat)
    if action=="connector-grant":
        enabled=data.get("enabled")
        if type(enabled) is not bool or not eligible:
            raise ValueError("Only a worker seat can be granted this adapter.")
        if enabled and (not verified or _file_signature()!=verified["signature"]):
            raise ValueError("Verify the current snapshot before granting access.")
        grant=dict(enabled=enabled,generation=uuid.uuid4().hex,
                   snapshot=verified.get("snapshot") if enabled else None,updated_at=timestamp())
        conn.execute("INSERT OR REPLACE INTO connector_grants VALUES(?,?,?)",(seat,TOOL,json.dumps(grant)))
        conn.execute("INSERT INTO connector_events(seat,tool,event,at) VALUES(?,?,?,?)",
                     (seat,TOOL,"granted" if enabled else "revoked",grant["updated_at"]))
    signature=_file_signature()
    status="unavailable" if not signature else "untested" if not verified else (
        "verified" if signature==verified["signature"] else "snapshot changed")
    enabled=grant.get("enabled",False)
    return dict(tool=TOOL,eligible=eligible,status=status,topics=list(TOPICS),granted=enabled,
                active=bool(enabled and status=="verified" and grant.get("snapshot")==verified.get("snapshot")),
                snapshot=verified.get("snapshot"),checked_at=verified.get("checked_at"),
                relationships=verified.get("relationships"),grant_changed_at=grant.get("updated_at"),
                approval="owner seat grant",auth="seat key and active claim",network="none",
                scope="Approved runtime module relationships only")


def invoke(conn,run,seat,data):
    if set(data)-{"action","id","revision","claim","tool","topic"} or data.get("tool")!=TOOL:
        raise ValueError("This adapter accepts only the fixed Graphify tool and a topic.")
    topic=data.get("topic")
    if not isinstance(topic,str) or topic not in TOPICS:
        raise ValueError("Choose a supported Graphify topic.")
    if not work_execution.check_submission(run,data):
        raise PermissionError("An active worker claim is required.")
    context_menu=run["execution"].get("context_topics")
    if context_menu is not None and topic not in context_menu:
        raise PermissionError("This topic was not authorized when the context claim opened.")
    grant=_grant(conn,seat["id"])
    verified=_probe(conn)
    if not grant.get("enabled") or grant.get("snapshot")!=verified.get("snapshot"):
        raise PermissionError("This seat needs a grant for the verified Graphify snapshot.")
    receipts=run["execution"].setdefault("tool_receipts",[])
    if len(receipts)>=(1 if context_menu is not None else MAX_CALLS):
        raise ValueError("Tool call limit reached for this execution claim.")
    graph=_graph()
    if graph["snapshot"]!=grant["snapshot"]:
        raise ValueError("The Graphify snapshot changed; the owner must verify and grant again.")
    anchor=TOPICS[topic]
    matches=[edge for edge in graph["links"] if anchor in (edge["from_module"],edge["to_module"])]
    matches.sort(key=lambda edge:(edge["confidence"]!="EXTRACTED",edge["from_module"],edge["to_module"],edge["relation"]))
    receipt=dict(id=uuid.uuid4().hex,tool=TOOL,actor=seat["id"],topic=topic,snapshot=graph["snapshot"],
                 count=min(8,len(matches)),at=timestamp(),grant_generation=grant["generation"])
    receipts.append(receipt)
    return dict(tool=TOOL,topic=topic,anchor=anchor,links=matches[:8],snapshot=graph["snapshot"],
                directed=graph["directed"],receipt=receipt["id"],truncated=len(matches)>8)


def verify_submission(conn,run,seat):
    receipts=run["execution"].get("tool_receipts",[])
    if not receipts:
        return
    grant=_grant(conn,seat["id"])
    verified=_probe(conn)
    if not grant.get("enabled") or _file_signature()!=verified.get("signature") or any(
        receipt["grant_generation"]!=grant["generation"] or receipt["snapshot"]!=verified.get("snapshot")
        for receipt in receipts):
        raise PermissionError("A tool grant changed. Cancel this claim and retry without stale evidence.")
