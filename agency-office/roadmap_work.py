"""Commission accepted roadmap items without expanding seat authority."""
import json
import re
import uuid
from datetime import date

import council
import department_work
import profile_work
import work_execution
import task_routing
import work_timeline
import work_schedule


WAITING = "Waiting for prerequisites"
COMMISSIONABLE = ("Planned", "Needs recommission")


def _read(conn, run_id):
    row = conn.execute("SELECT doc FROM runs WHERE id=?", (run_id,)).fetchone()
    return json.loads(row[0]) if row else None


def _write(conn, run):
    conn.execute("UPDATE runs SET doc=? WHERE id=?", (json.dumps(run), run["id"]))


def _item(parent, item_id):
    if not parent or parent["status"] != "Closed":
        raise ValueError("Choose an Owner-accepted roadmap item.")
    item = next((i for i in parent.get("accepted_roadmap", []) if i["id"] == item_id), None)
    if item is None:
        raise ValueError("This roadmap item was not accepted. Refresh the Owner desk.")
    return item


def _due(value):
    if value is None or value == "":
        return None
    try:
        if isinstance(value, str) and date.fromisoformat(value).isoformat() == value:
            return value
    except ValueError:
        pass
    raise ValueError("Due date must be a real date in YYYY-MM-DD format.")


def _last_attempt(item):
    return next(reversed(item.get("attempts", [])), {})


def _dependencies(parent, item, runs=None):
    by_id = {i["id"]:i for i in parent["accepted_roadmap"]}
    edges = []
    for item_id in item.get("prerequisite_ids", []):
        dependency = by_id[item_id]
        attempt = _last_attempt(dependency)
        edge = {k:dependency[k] for k in ("id", "title", "department", "status")}
        if attempt:
            edge["run_id"] = attempt["run_id"]
        if accepted := dependency.get("accepted_artifact"):
            edge.update(accepted_version=accepted["version"], accepted_number=accepted["number"])
        if runs is not None and (linked := runs.get(edge.get("run_id"))):
            edge["worker_seat"] = linked["seat"]
            if artifact := profile_work.current(linked):
                edge.update(current_version=artifact["version"], current_number=artifact["number"])
        edges.append(edge)
    return edges


def _ready(edges):
    return all(edge["status"] == "Accepted" and edge.get("accepted_version") for edge in edges)


def _deadline(run, today):
    due = run["roadmap_link"].get("due_date")
    if not due or run["status"] in ("Stopped", "Closed"):
        return None
    return "Overdue" if due < today else "Due today" if due == today else "Scheduled"


def public(run):
    visible = work_execution.public(run)
    if visible.get("roadmap_link"):
        visible["deadline_status"] = _deadline(visible, date.today().isoformat())
    return visible


def owner_snapshot(runs):
    """Enrich held work from the same ledger snapshot without copying private facts."""
    snapshot = [public(run) for run in runs]
    by_id = {run["id"]:run for run in snapshot}
    for run in snapshot:
        if run["status"] != WAITING or not (link := run.get("roadmap_link")):
            continue
        parent = by_id[link["parent_id"]]
        run["roadmap_link"] = dict(link, dependencies=_dependencies(parent, _item(parent, link["id"]), by_id))
    return snapshot


def commission(conn, data, departments):
    """Persist the attempt and its parent roadmap entry in the caller's write transaction."""
    item_id = data.get("roadmap_id")
    match = re.fullmatch(r"([a-f0-9]{32}):[1-9][0-9]{0,2}:[1-5]", item_id) if isinstance(item_id, str) else None
    if match is None:
        raise ValueError("Choose an Owner-accepted roadmap item.")
    parent = _read(conn, match[1])
    item = _item(parent, item_id)
    if item["status"] not in COMMISSIONABLE:
        raise ValueError("This item already has an open or accepted work order. Refresh the roadmap.")
    attempts = item.setdefault("attempts", [])
    if type(data.get("expected_attempts")) is not int or data["expected_attempts"] != len(attempts):
        raise ValueError("This roadmap item changed. Refresh the Owner desk before commissioning.")
    if len(attempts) >= 20:
        raise ValueError("Work order attempt limit reached for this roadmap item.")
    section = item["department"]
    eligible = {key for key, spec in department_work.CONTRACTS.items() if spec["section"] == section}
    if section == "Design":
        eligible.add("coworker-profile")
    if not eligible:
        raise ValueError("This department has no published work template.")
    template = data.get("template")
    if not isinstance(template, str) or template not in eligible:
        raise ValueError("Choose a work template for the roadmap item's department.")

    due = _due(data.get("due_date"))
    new_id = uuid.uuid4().hex
    if template == "coworker-profile":
        run = profile_work.start(dict(data, design_seat=data.get("worker_seat")), new_id, departments)
    else:
        run = department_work.start(data, new_id, departments)
    run.pop("project", None)
    if parent.get("project"):
        run["project"] = parent["project"]
    run["execution_limits"] = work_execution.limits(data.get("execution_limits", {}))
    work_schedule.set_start(run,data.get("not_before"))
    requirements=task_routing.follow_up(parent.get("task_requirements"),task_routing.declaration(data))
    if requirements:
        run["task_requirements"]=requirements
    edges = _dependencies(parent, item)
    at = council.timestamp()
    run["roadmap_link"] = dict(id=item_id, parent_id=parent["id"], title=item["title"],
         source_round=item["source_round"], source_version=item["artifact_version"],
         roadmap_acceptance=item["acceptance"], acceptance=item.get("working_acceptance", item["acceptance"]),
         dependencies=edges, due_date=due)
    state = "Commissioned"
    if not _ready(edges):
        state = WAITING
        run.update(status=WAITING, role=WAITING)
        run["trail"].append("Waiting for the Owner to accept each prerequisite.")
    else:
        run["trail"].append("Commissioned from the accepted roadmap; queued for the designated worker.")
    item.update(status=state, current_run_id=new_id)
    work_timeline.stamp(run,"Amo","Worker",kind="dependency")
    attempts.append(dict(run_id=new_id, status=state, commissioned_at=at, due_date=due))
    _write(conn, parent)
    conn.execute("INSERT INTO runs(id,doc) VALUES(?,?)", (new_id,json.dumps(run)))
    return public(run)


def review_evidence(run, data, returning):
    if not (link := run.get("roadmap_link")) or run["status"] != "Owner review":
        return None
    if type(data.get("revision")) is not int or data["revision"] != run["revision"]:
        raise ValueError("Assignment changed; refresh the ledger and review the current artifact.")
    artifact = profile_work.current(run)
    evidence = dict(actor="Amo", at=council.timestamp(),
                    version=artifact["version"], number=artifact["number"],
                    reason=council.line(data.get("note"), 1500, "Owner decision note"))
    if returning:
        revision = council.line(data.get("revised_acceptance"), 240, "Revised acceptance check")
        if revision == link["acceptance"]:
            raise ValueError("Enter a revised acceptance check that explains what must change.")
        return dict(evidence, previous=link["acceptance"], acceptance=revision)
    if data.get("acceptance_verified") is not True:
        raise ValueError("Confirm the acceptance check before closing this roadmap order.")
    if data.get("artifact_version") != artifact["version"] or not any(
        review["passed"] and review["version"] == artifact["version"] for review in profile_work.reviews(run)
    ):
        raise ValueError("Accept the exact current artifact with a passing independent QA review.")
    return dict(evidence, acceptance=link["acceptance"])


def sync(conn, run, evidence=None):
    """Record Owner outcomes and release eligible waiters atomically."""
    if not (link := run.get("roadmap_link")) or (evidence is None and run["status"] not in ("Stopped","Quarantined")):
        return
    parent = _read(conn, link["parent_id"])
    item = _item(parent, link["id"])
    attempt = _last_attempt(item)
    if item.get("current_run_id") != run["id"] or attempt.get("run_id") != run["id"]:
        raise ValueError("This roadmap order is no longer the current attempt.")
    if run["status"] == "Quarantined":
        attempt.update(status="Quarantined", quarantined_at=council.timestamp())
        item["status"] = "Quarantined"
    elif run["status"] == "Stopped":
        attempt.update(status="Stopped", stopped_at=council.timestamp(), stop_reason=run["stop_reason"])
        item["status"] = "Needs recommission"
    elif "previous" in evidence:
        link["acceptance"] = evidence["acceptance"]
        item["working_acceptance"] = evidence["acceptance"]
        run.setdefault("roadmap_acceptance_history", []).append(evidence)
    else:
        accepted = {k:evidence[k] for k in ("version", "number", "at")}
        run["roadmap_acceptance"] = evidence
        item.update(status="Accepted", accepted_artifact=accepted)
        attempt.update(status="Accepted", accepted_at=evidence["at"])
        for candidate in parent["accepted_roadmap"]:
            if candidate["status"] != WAITING or item["id"] not in candidate.get("prerequisite_ids", []):
                continue
            edges = _dependencies(parent, candidate)
            if not _ready(edges):
                continue
            waiting = _read(conn, candidate["current_run_id"])
            if not waiting or waiting["status"] != WAITING or waiting.get("roadmap_link", {}).get("id") != candidate["id"]:
                raise ValueError("A waiting order changed. Refresh before accepting this prerequisite.")
            waiting.update(status="Worker", role=f"{waiting['section']} worker {waiting['seat']}",
                           revision=waiting["revision"]+1)
            waiting["roadmap_link"].update(dependencies=edges, released_at=evidence["at"])
            waiting["trail"].append("Prerequisites accepted by Amo · queued for the assigned worker; model not started.")
            work_timeline.stamp(waiting,"Owner acceptance rule",WAITING,kind="dependency")
            candidate["status"] = "Commissioned"
            _last_attempt(candidate).update(status="Commissioned", released_at=evidence["at"])
            _write(conn, waiting)
    _write(conn, parent)
