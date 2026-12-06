"""Versioned coworker profiles, with independent review before a decision."""
import hashlib
import json
import unicodedata
import council
import department_work
import assignment_notes
import work_timeline

STAGES = ("Worker", "Observer", "Independent QA", "Section CEO",
          "Consultant Room", "Head-Chef Engine", "Owner review", "Closed")
FIELDS = {"name": 80, "role": 100, "summary": 320, "next_step": 240}
SCHEMA = {"type": "object", "properties": {key: {"type": "string", "maxLength": limit}
                                           for key, limit in FIELDS.items()},
          "required": list(FIELDS), "additionalProperties": False}


text = council.line
timestamp = council.timestamp

LENSES = {
    "first-visit": "Can a first-time visitor take the next step without internal office knowledge?",
    "persian-reader": "Can a Persian reader understand the next step without an English translation?",
}


def tester_result(lab, artifact, supplied, returning):
    if not isinstance(supplied, dict) or set(supplied) != {"outcome", "quote", "observation"}:
        raise ValueError("Record a Tester Lab outcome, exact next-step excerpt and observation.")
    quote = text(supplied["quote"], 240, "Tester excerpt")
    observation = text(supplied["observation"], 400, "Tester observation")
    outcome = supplied["outcome"]
    if quote not in artifact["content"]["next_step"] or not any(c.isalnum() for c in quote):
        raise ValueError("Quote evidence from this version’s next step.")
    if outcome not in ("clear", "friction", "inconclusive") or (not returning and outcome != "clear"):
        raise ValueError("Return the profile if the synthetic test is inconclusive or finds friction.")
    if lab["lens"] == "persian-reader" and outcome == "clear" and not any(
        c.isalpha() and "ARABIC" in unicodedata.name(c, "") for c in quote
    ):
        raise ValueError("A clear Persian reading needs a next-step excerpt in Persian script.")
    return dict(lens=lab["lens"], outcome=outcome, quote=quote, observation=observation,
                evidence_type="synthetic-review", rubric_version=lab["rubric_version"])


def start(data, run_id, departments):
    design, qa = data.get("design_seat"), data.get("qa_seat")
    if any(type(n) is not int or not 1 <= n <= 10 for n in (design, qa)):
        raise ValueError("Choose one Design worker and one independent QA worker.")
    facts = dict(name=text(data.get("name"), FIELDS["name"], "Name"),
                 role=text(data.get("profile_role"), FIELDS["role"], "Role"))
    run = dict(id=run_id, workflow=3, job="Coworker profile", section="Design",
                seat=design, qa_seat=qa, status="Worker", role=f"Design worker {design}",
                risk="review only", revision=0, brief=text(data.get("brief"), 1500, "Brief"),
                profile_facts=facts, profile_versions=[], profile_reviews=[],
                trail=[f"Owner commissioned a profile · Design {design} → QA {qa}"])
    if project := department_work.project_label(data.get("project")):
        run["project"] = project
    if "council" in data:
        run.update(council_plan=council.settings(data["council"], departments), council_rounds=[])
    assignment_notes.attach(run,data)
    lens = data.get("tester_lens", "")
    if lens != "":
        if not isinstance(lens, str) or lens not in LENSES:
            raise ValueError("Choose a supported Tester Lab lens.")
        run["tester_lab"] = dict(lens=lens, question=LENSES[lens], rubric_version=1)
    work_timeline.stamp(run,"Amo",kind="commission")
    return run


def current(run):
    return next(reversed(versions(run)), None)


def versions(run):
    return run["artifact_versions" if run["workflow"] == 4 else "profile_versions"]


def reviews(run):
    return run["artifact_reviews" if run["workflow"] == 4 else "profile_reviews"]


def reviewed_bundle(run, version):
    artifact = next((v for v in versions(run) if v["version"] == version), None)
    review = next((r for r in reversed(reviews(run)) if r["version"] == version and r["passed"]), None)
    if not artifact or not review:
        raise ValueError("This exact version needs passing independent QA before export.")
    return dict(format="amo-reviewed-artifact/v1", id=run["id"], department=run["section"],
                contract_version=run.get("contract_version"), job=run["job"],
                artifact=artifact, qa_receipt=review)


def validate_artifact(supplied):
    if not isinstance(supplied, dict) or set(supplied) != set(FIELDS):
        raise ValueError("Submit a profile with name, role, summary, and next_step only.")
    return {key: text(supplied[key], limit, key) for key, limit in FIELDS.items()}


def profile_checks(facts, content):
    return {key: content[key] == value for key, value in facts.items()}


def transition(run, data, actor, *, returning):
    stage = run["status"]
    generic=run["workflow"]==4
    if (actor == "Amo") != (stage in ("Consultant Room", "Owner review")):
        raise ValueError("This stage requires its assigned seat or owner.")
    note = text(data.get("note"), 1500, "Decision evidence")
    if returning and stage not in ("Observer", "Independent QA", "Section CEO",
                                  "Consultant Room", "Head-Chef Engine", "Owner review"):
        raise ValueError("Cannot return at this stage.")
    if stage == "Worker":
        content = (department_work.validate(data.get("artifact"), run["contract"]["fields"])
                   if generic else validate_artifact(data.get("artifact")))
        previous = current(run)
        if previous and previous["content"] == content:
            raise ValueError("Make a change to the artifact before resubmitting.")
        number = len(versions(run)) + 1
        if number > 20:
            raise ValueError("Version limit reached. Stop this run or commission a new work order.")
        canonical = json.dumps([run["id"], number, content], ensure_ascii=True, sort_keys=True)
        version = hashlib.sha256(canonical.encode()).hexdigest()
        versions(run).append(dict(number=number, version=version, content=content,
                                  actor=actor, created_at=timestamp()))
    artifact = current(run)
    if stage in ("Observer", "Independent QA"):
        if not artifact or data.get("artifact_version") != artifact["version"]:
            raise ValueError("Review must name the current artifact version.")
    if stage == "Independent QA":
        checks = (department_work.checks(run,artifact["content"]) if generic else
                  profile_checks(run["profile_facts"],artifact["content"]))
        if not returning and not all(checks.values()):
            if generic:
                raise ValueError("Required checks failed: " + ", ".join(k for k,v in checks.items() if not v) + ". Return the artifact.")
            raise ValueError("Required source facts do not match. Return the profile to Design.")
        review = dict(version=artifact["version"], number=artifact["number"],
            actor=actor, passed=not returning, checks=checks, finding=note, created_at=timestamp())
        if run.get("tester_lab"):
            review["tester_result"] = tester_result(run["tester_lab"], artifact, data.get("tester_result"), returning)
        reviews(run).append(review)
    if stage == "Section CEO" and not returning and not any(
        review["passed"] and review["version"] == artifact["version"] for review in reviews(run)
    ):
        raise ValueError("This artifact has no passing independent review.")
    if run.get("council_plan"):
        if returning and run["council_rounds"] and stage in STAGES[4:7]:
            run["council_rounds"][-1]["returned"] = dict(stage=stage, actor=actor, note=note,
                                                        at=timestamp())
        if not returning:
            if stage == "Section CEO":
                council.open_round(run, artifact, actor, note)
            elif stage == "Consultant Room":
                council.close_round(run, data, note)
            elif stage == "Head-Chef Engine":
                council.propose(run, data, note)
            elif stage == "Owner review":
                council.accept(run, note)
    target = "Worker" if returning else STAGES[STAGES.index(stage)+1]
    if (not returning and stage=='Section CEO' and
            run.get('coordination_policy')=='portfolio-v1' and not run.get('council_plan')):
        target='Owner review'
    role = {"Worker": f"{run['section']} worker {run['seat']}",
            "Independent QA": f"QA worker {run['qa_seat']}",
            "Owner review": "Amo", "Closed": "Amo"}.get(target, target)
    run.update(status=target, role=role, revision=run["revision"]+1,
               handoff=dict(stage=stage, actor=actor, note=note))
    return f"{stage} → {target} [{actor}] · v{artifact['number']}: {note}"
