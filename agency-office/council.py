"""Version-bound consultation. Decisions are records, never executable actions."""
from datetime import datetime, timezone
import work_timeline

STANCES = ("comment", "endorse", "dissent", "needs-evidence")


def line(value, limit, field):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= limit:
        raise ValueError(f"{field} must have between 1 and {limit} characters.")
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise ValueError(f"{field} must be a single line of plain text.")
    return value.strip()


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def settings(data, departments, *, origin="Design"):
    if not isinstance(data, dict):
        raise ValueError("Invalid council agenda.")
    invited = data.get("departments")
    if (not isinstance(invited, list) or not 2 <= len(invited) <= 6 or
            not all(isinstance(d, str) and d in departments for d in invited) or
            len(set(invited)) != len(invited) or not {origin, "QA"}.issubset(invited)):
        raise ValueError(f"Invite {origin} and QA, and up to four additional departments.")
    return dict(question=line(data.get("question"), 240, "Council question"), departments=invited)


def open_round(run, artifact, sponsor, note):
    run["council_rounds"].append(dict(
        **run["council_plan"], round=len(run["council_rounds"])+1,
        artifact_version=artifact["version"], artifact_number=artifact["number"], home_section=run["section"],
        sponsor=sponsor, proposal=note, opened_at=timestamp(), contributions=[], positions={},
    ))


def contribute(run, data, seat):
    room = run["council_rounds"][-1]
    decision = data.get("decision")
    if decision not in STANCES:
        raise ValueError("Choose a council comment or position. Only the owner can advance this stage.")
    if data.get("artifact_version") != room["artifact_version"]:
        raise ValueError("Council contribution must name the current artifact version.")
    if len(room["contributions"]) >= 60 and decision == "comment":
        raise ValueError("Discussion limit reached; record a position instead.")
    if len(room["contributions"]) >= 72:
        raise ValueError("Council round is full. Ask the owner to continue or return the work.")
    if decision != "comment" and seat["section"] in room["positions"]:
        raise ValueError("This department has already recorded a position for this round.")
    entry = dict(stance=decision, actor=seat["id"], department=seat["section"],
                 artifact_version=room["artifact_version"], created_at=timestamp(),
                 note=line(data.get("note"), 600, "Council contribution"))
    room["contributions"].append(entry)
    if decision != "comment":
        room["positions"][seat["section"]] = entry
    run["revision"] += 1
    run["trail"].append(f"Council round {room['round']} · {decision} [{seat['id']}]")
    work_timeline.stamp(run,seat['id'],"Consultant Room",kind="council")


def close_round(run, data, note):
    room = run["council_rounds"][-1]
    missing = [d for d in room["departments"] if d not in room["positions"]]
    if missing:
        raise ValueError("Waiting for council positions: " + ", ".join(missing) + ".")
    dissent = [p for p in room["positions"].values() if p["stance"] != "endorse"]
    if dissent and data.get("acknowledge_dissent") is not True:
        raise ValueError("Acknowledge dissent or evidence requests before forwarding these minutes.")
    room.update(minutes=note, acknowledged_dissent=bool(dissent), closed_at=timestamp())


def propose(run, data, note):
    room = run["council_rounds"][-1]
    items = data.get("roadmap")
    if not isinstance(items, list) or not 1 <= len(items) <= 5:
        raise ValueError("Include between one and five roadmap items.")
    proposals = []
    required = {"department", "title", "acceptance"}
    for number, item in enumerate(items, 1):
        if not isinstance(item, dict) or not required <= item.keys() <= required | {"depends_on"}:
            raise ValueError("Each item needs its department, title, and acceptance check.")
        if item["department"] not in room["departments"]:
            raise ValueError("Assign roadmap items only to departments invited to this council.")
        earlier = item.get("depends_on", [])
        if (not isinstance(earlier, list) or len(earlier) >= number or
                not all(type(n) is int and 1 <= n < number for n in earlier) or len(set(earlier)) != len(earlier)):
            raise ValueError("Choose distinct earlier roadmap items as prerequisites.")
        proposal = dict(department=item["department"], title=line(item["title"], 100, "Title"),
                        acceptance=line(item["acceptance"], 240, "Acceptance check"))
        if earlier:
            proposal["depends_on"] = sorted(earlier)
        proposals.append(proposal)
    room["recommendation"] = dict(actor="office/head-chef", note=note, roadmap=proposals,
                                  created_at=timestamp())


def accept(run, note):
    room = run["council_rounds"][-1]
    proposal = room.get("recommendation")
    if not proposal:
        raise ValueError("A Head-Chef recommendation is required.")
    room["owner_decision"] = dict(actor="Amo", note=note, created_at=timestamp())
    prefix = f"{run['id']}:{room['round']}:"
    run["accepted_roadmap"] = [
        dict(department=item["department"],title=item["title"],acceptance=item["acceptance"],
             id=prefix+str(number), status="Planned", artifact_version=room["artifact_version"],
             source_round=room["round"], prerequisite_ids=[prefix+str(n) for n in item.get("depends_on",[])])
        for number, item in enumerate(proposal["roadmap"], 1)]
