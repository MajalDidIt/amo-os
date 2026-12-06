"""Local assignment ledger; briefs are inert text, never executable commands."""
import sqlite3, json, uuid
from contextlib import closing
from pathlib import Path
import agent_access
import profile_work
import council
import department_work
import work_execution
import seat_profiles
import seat_connectors
import roadmap_work
import context_choice
import matched_trials
import assignment_notes
import work_timeline
import task_routing
import request_replay
import department_control
import seat_retirement
import work_schedule
import coordination

DB = Path.home() / "Library/Application Support/Amo Office/ledger.sqlite"
DEPARTMENTS=json.loads(Path(__file__).with_name("departments.json").read_text())
SEATS = agent_access.directory(DEPARTMENTS) | coordination.managers()
SECTION_SEATS={section:[s for s in SEATS.values() if s["section"]==section] for section in DEPARTMENTS}
COUNCIL_SEATS=[s for s in SEATS.values() if s["role"]=="Section CEO"]


def heartbeat(path=None):
    """Check an existing ledger without creating a file, table or write transaction."""
    path=path or DB
    if not path.is_file():
        return False
    try:
        with closing(sqlite3.connect(path.as_uri()+"?mode=ro",uri=True,timeout=1)) as conn:
            conn.execute("PRAGMA query_only=ON")
            conn.execute("SELECT 1 FROM runs LIMIT 1").fetchone()
        return True
    except (OSError,sqlite3.Error):
        return False


def assigned_seats(run):
    candidates=(COUNCIL_SEATS if run["status"]=="Consultant Room" else
                [SEATS["office/head-chef"]] if run["status"]=="Head-Chef Engine" else
                SECTION_SEATS["QA"] if run["status"]=="Independent QA" else SECTION_SEATS.get(run.get("section"),()))
    return [s["id"] for s in candidates if agent_access.eligible(s,run)]

ROLES = {"CEO":"Route local work and escalate exceptions", "Research":"Gather evidence", "Design":"Draft interfaces", "Marketing":"Draft campaigns", "Web Dev":"Plan implementation", "QA":"Review acceptance criteria", "Auditor":"Report independently to Amo"}
JOBS = {"Research brief":"Research","Interface draft":"Design","Campaign draft":"Marketing","Build plan":"Web Dev","Quality review":"QA","Independent audit":"Auditor","Access change":"Amo","Spending":"Amo","Publish":"Amo","Other or uncertain":"Amo"}
REPLAYABLE_OWNER=frozenset({"profile-start","work-start","tower-start","assign","trial-start",
    "trial-record","trial-exclude","roadmap-commission","stop","tower-next","tower-return",
    "build-profile","test-profile","handoff","close","mentor","reassign-work","cancel-execution",
    "department-pause","department-resume","agent-retire","schedule-work",
    "coordination-open","coordination-resolve","coordination-stop"})


def coordination_source(conn, case):
    row=conn.execute('SELECT doc FROM runs WHERE id=?',(case['source_id'],)).fetchone()
    if not row:
        raise ValueError('Coordination source unavailable.')
    source=json.loads(row[0])
    paused=any(department_control.status(conn,d)['paused'] for d in case['departments'])
    return source,paused


def coordination_inbox(conn, identity):
    available=[]
    for case in coordination.cases(conn):
        if not coordination.assigned(case,identity):
            continue
        try:
            source,paused=coordination_source(conn,case)
            coordination.source_ready(case,source,paused)
        except ValueError:
            continue
        available.append(case)
    return available

def tower_transition(run, stage, note, returning, actor):
    if stage != run["status"] or not isinstance(note, str) or not 0 < len(note.strip()) <= 1500:
        raise ValueError("Current stage and evidence or decision required.")
    stages=["Worker","Observer","Manager","Section CEO","Consultant Room","Head-Chef Engine","Owner review","Closed"]
    if run.get("workflow")==2: stages.remove("Manager")
    if returning and stage not in stages[1:6]: raise ValueError("Cannot return at this stage.")
    target="Worker" if returning else stages[stages.index(stage)+1]
    note = note.strip()
    run.update(status=target, role=f"{run['section']} worker {run['seat']}" if target=="Worker" else target,
               revision=run.get("revision", 0)+1, handoff=dict(stage=stage, actor=actor, note=note))
    return f"{stage} → {target} [{actor}]: {note}"


def desk(data, path=None, *, agent_token=None):
    path=path or DB
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    conn=sqlite3.connect(path)
    try:
        with conn:
            conn.execute("CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, doc TEXT)")
            conn.execute("BEGIN IMMEDIATE")
            action=data.get("action","list")
            if agent_token is not None:
                seat = agent_access.authenticate(conn, agent_token, SEATS)
                replay=request_replay.Replay(conn,seat["id"],data,{"agent-decision"})
                if replay.cached is not None:
                    return replay.cached
                if action == "agent-inbox":
                    result=dict(agent_access.inbox(conn, seat),configuration=seat_profiles.guidance(conn,seat["id"]))
                    result['coordination_cases']=coordination_inbox(conn,seat['id'])
                    if seat["section"]:
                        result["department_control"]=department_control.status(conn,seat["section"])
                        if result["department_control"]["paused"]:
                            for item in result["assignments"]:
                                if item["status"]=="Worker" and "start_schedule" in item:
                                    item["start_schedule"]["state"]="paused"
                    return result
                if action not in ("agent-decision","agent-execution","agent-tool","agent-notebook"):
                    raise PermissionError("Operation not available to seats.")
                if action=='agent-decision' and data.get('coordination_id'):
                    case=next((c for c in coordination.cases(conn) if c['id']==data['coordination_id']),None)
                    if case is None:
                        raise ValueError('Unknown coordination case.')
                    source,paused=coordination_source(conn,case)
                    result=coordination.recommend(conn,case['id'],seat['id'],data.get('revision'),data.get('note'),source,paused=paused)
                    return replay.save(result)
                run_id = data.get("id")
                if not isinstance(run_id, str):
                    raise ValueError("Assignment ID required.")
                row = conn.execute("SELECT doc FROM runs WHERE id=?", (run_id,)).fetchone()
                if not row or not agent_access.eligible(seat, run := json.loads(row[0])):
                    raise PermissionError("Assignment is not available to this seat.")
                revision, decision = data.get("revision"), data.get("decision")
                if type(revision) != int or revision != run.get("revision", 0):
                    raise ValueError("Assignment changed; reload your inbox.")
                if (run["status"]=="Worker" and run.get("not_before") and
                    (action in ("agent-decision","agent-tool") or
                     action=="agent-execution" and data.get("operation")=="claim" or
                     action=="agent-notebook" and data.get("operation")=="report")):
                    work_schedule.require_ready(run,paused=department_control.status(conn,run["section"])["paused"])
                if action=="agent-notebook":
                    reply=assignment_notes.handle(run,seat,data)
                    if data.get("operation")=="report":
                        conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run_id))
                    return reply
                if action=="agent-tool":
                    reply=seat_connectors.invoke(conn,run,seat,data)
                    conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run_id))
                    return reply
                if action=="agent-execution":
                    if data.get("operation")=="claim" and department_control.status(conn,run["section"])["paused"]:
                        raise ValueError("Department paused; no new model claim may start.")
                    extra=work_execution.lease(run,data,seat)
                    if data.get("operation")=="claim":
                        extra["configuration"]=seat_profiles.guidance(conn,seat["id"])
                        run["execution"]["seat_setup_revision"]=extra["configuration"]["revision"]
                        if data.get("choose_context") is True:
                            extra["context_topics"]=seat_connectors.context_topics(conn,run,seat)
                            run["execution"]["context_topics"]=extra["context_topics"]
                    if data.get("operation")!="check":
                        conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run_id))
                    return dict(agent_access.assignment(run),**extra)
                managed=work_execution.check_submission(run,data)
                previous_stage=run["status"]
                if managed:
                    seat_connectors.verify_submission(conn,run,seat)
                    context_choice.record(run,data)
                if run.get("council_plan") and run["status"] == "Consultant Room":
                    council.contribute(run, data, seat)
                else:
                    if decision not in ("advance", "return"):
                        raise ValueError("Choose advance or return.")
                    if run.get("workflow") in (3,4):
                        event = profile_work.transition(run, data, seat["id"], returning=decision == "return")
                    else:
                        event = tower_transition(run, run["status"], data.get("note"), decision == "return", seat["id"])
                    run["trail"].append(event)
                    work_timeline.stamp(run,seat["id"],previous_stage)
                if managed:
                    work_execution.finish(run,"Completed",output_version=profile_work.current(run)["version"],
                                          reported_output_tokens=data.get("output_tokens"),
                                          reported_input_tokens=data.get("input_tokens"))
                conn.execute("UPDATE runs SET doc=? WHERE id=?", (json.dumps(run), run_id))
                return replay.save(agent_access.assignment(run))
            replay=request_replay.Replay(conn,"owner",data,REPLAYABLE_OWNER)
            if replay.cached is not None:
                return replay.cached
            if action=='coordination-open':
                row=conn.execute('SELECT doc FROM runs WHERE id=?',(data.get('source_id'),)).fetchone()
                if not row:
                    raise ValueError('Unknown coordination source.')
                departments=data.get('departments')
                if not isinstance(departments,list) or any(d not in DEPARTMENTS for d in departments):
                    raise ValueError('Known departments required.')
                paused=any(department_control.status(conn,d)['paused'] for d in departments)
                return replay.save(coordination.open_case(conn,json.loads(row[0]),data,paused=paused))
            if action in ('coordination-resolve','coordination-stop'):
                if action=='coordination-stop':
                    return replay.save(coordination.stop(conn,data.get('id'),data.get('revision'),data.get('note')))
                case=next((c for c in coordination.cases(conn) if c['id']==data.get('id')),None)
                if case is None:
                    raise ValueError('Unknown coordination case.')
                source,paused=coordination_source(conn,case)
                coordination.source_ready(case,source,paused)
                return replay.save(coordination.resolve(conn,case['id'],data.get('revision'),data.get('note')))
            if action=="agent-retirement-preview":
                return seat_retirement.preview(conn,data.get("seat_id"),SEATS,DEPARTMENTS)
            if action=="agent-retire":
                return replay.save(seat_retirement.retire(conn,data,SEATS,DEPARTMENTS))
            if action in ("agent-directory", "agent-issue", "agent-revoke", "agent-history"):
                result=agent_access.owner_access(conn, data, SEATS)
                if action=="agent-directory":
                    result["names"]=seat_profiles.display_names(conn)
                return result
            if action in ("department-pause","department-resume"):
                return replay.save(department_control.change(conn,data,DEPARTMENTS))
            if action in ("seat-catalog","seat-profile-get","seat-profile-save"):
                return seat_profiles.owner_access(conn,data,SEATS)
            if action in ("connector-status","connector-probe","connector-grant"):
                return seat_connectors.owner_access(conn,data,SEATS)
            if action=="list":
                docs=(json.loads(doc) for (doc,) in conn.execute("SELECT doc FROM runs ORDER BY rowid DESC"))
                runs=(dict(r,assigned_seats=assigned_seats(r),execution_policy=work_execution.policy(r))
                      if r.get("workflow") in (3,4) else dict(r,assigned_seats=assigned_seats(r)) for r in docs)
                controls=department_control.all_status(conn,DEPARTMENTS)
                snapshot=roadmap_work.owner_snapshot(runs)
                scheduled=[]
                for entry in snapshot:
                    if start:=work_schedule.visible(entry,paused=controls.get(entry.get("section"),{}).get("paused",False)):
                        entry["start_schedule"]=start
                        if start["state"]!="not_pending":
                            scheduled.append(dict(id=entry["id"],section=entry["section"],**start))
                scheduled.sort(key=lambda entry:(entry["not_before"],entry["id"]))
                return dict(roles=ROLES,jobs=list(JOBS),runs=snapshot,scheduled_queue=scheduled,
                            tester_lenses=profile_work.LENSES,matched_trials=True,ready_trials=matched_trials.ready(conn),
                            department_controls=controls,coordination_cases=coordination.cases(conn),
                            portfolios=coordination.PORTFOLIOS)
            if action=="list-executions":
                return {"runs":[dict(id=run["id"],revision=run["revision"],status=run["status"],assigned_seats=assigned_seats(run),
                    execution=work_execution.visible(run),execution_policy=work_execution.policy(run))
                    for (doc,) in conn.execute("SELECT doc FROM runs ORDER BY rowid DESC")
                    if (run:=json.loads(doc)).get("workflow") in (3,4)]}
            if action=="trial-start":
                if data.get("not_before") is not None:
                    raise ValueError("Paired trials do not accept a scheduled start.")
                result=matched_trials.start(conn,data,DEPARTMENTS)
                for identity in result["runs"]:
                    row=conn.execute("SELECT doc FROM runs WHERE id=?",(identity,)).fetchone()
                    seat_retirement.require_available(conn,json.loads(row[0]),SEATS)
                return replay.save(result)
            if action=="trial-board": return matched_trials.board(conn)
            if action=="trial-record": return replay.save(matched_trials.record(conn,data))
            if action=="trial-exclude": return replay.save(matched_trials.exclude(conn,data))
            if action=="roadmap-commission":
                result=roadmap_work.commission(conn,data,DEPARTMENTS)
                seat_retirement.require_available(conn,result,SEATS)
                return replay.save(result)
            if action=="profile-start":
                run=profile_work.start(data, uuid.uuid4().hex, DEPARTMENTS)
            elif action=="work-start":
                run=department_work.start(data, uuid.uuid4().hex, DEPARTMENTS)
            elif action=="tower-start":
                section=data.get("section")
                brief=str(data.get("brief","")).strip()
                seat=data.get("seat",1)
                if section not in DEPARTMENTS or type(seat)!=int or not 1<=seat<=10 or not 0<len(brief)<=1500: raise ValueError("Choose a department worker and provide a brief.")
                run=dict(id=uuid.uuid4().hex,job="Section review",brief=brief,section=section,seat=seat,role=f"{section} worker {seat}",risk="review only",status="Worker",trail=["Owner opened a section review"])
                run.update(workflow=2, revision=0)
            elif action=="assign":
                job=data.get("job")
                brief=str(data.get("brief","")).strip()
                if job not in JOBS or not 0<len(brief)<=1500: raise ValueError("Choose a job and enter a short brief.")
                role=JOBS[job]
                risk="high" if role=="Amo" else "low" if role in ("Research","QA","Auditor") else "medium"
                run=dict(id=uuid.uuid4().hex,job=job,brief=brief,role=role,risk=risk,status="Owner review" if risk=="high" else "Assigned",trail=["CEO reported to Amo" if risk=="high" else "CEO assigned to "+role])
            else:
                row=conn.execute("SELECT doc FROM runs WHERE id=?",(data.get("id"),)).fetchone()
                if not row: raise ValueError("Unknown run.")
                run=json.loads(row[0])
                previous_stage=run["status"]
                if action=="artifact-export" and run.get("workflow") in (3,4):
                    return profile_work.reviewed_bundle(run,data.get("artifact_version"))
                if run["status"] in ("Stopped","Closed"): raise ValueError("Run is closed.")
                if run["status"]=="Quarantined" and action!="stop":
                    raise ValueError("Work is quarantined. Review the evidence, then stop it before recommissioning.")
                if action=="schedule-work":
                    work_schedule.change(run,data)
                    conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run["id"]))
                    return replay.save(roadmap_work.public(run))
                if action in ("reassign-work","cancel-execution"):
                    work_execution.owner_control(run,data,action)
                    if action=="reassign-work":
                        seat_retirement.require_available(conn,run,SEATS)
                    conn.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(run),run["id"]))
                    return replay.save(work_execution.public(run))
                if action=="stop":
                    reason=data.get("note") or "Owner stopped the run."
                    reason=council.line(reason,400,"Stop reason")
                    work_execution.finish(run,"Stopped",owner_reason=reason)
                    run.update(status="Stopped",stop_reason=reason,revision=run.get("revision",0)+1)
                    event="Amo stopped the run: "+reason
                    roadmap_work.sync(conn,run)
                elif run.get("section"):
                    if action not in ("tower-next","tower-return"): raise ValueError("Action not permitted in this state.")
                    if "revision" in data and data["revision"] != run.get("revision", 0):
                        raise ValueError("Assignment changed; reload the ledger.")
                    if run.get("workflow") in (3,4):
                        if data.get("stage") != run["status"]:
                            raise ValueError("Assignment changed; reload the ledger.")
                        returning=action=="tower-return"
                        evidence=roadmap_work.review_evidence(run,data,returning)
                        event=profile_work.transition(run,data,"Amo",returning=returning)
                        roadmap_work.sync(conn,run,evidence)
                    else:
                        event=tower_transition(run, data.get("stage"), data.get("note"), action=="tower-return", "Amo")
                elif action=="build-profile" and run["job"]=="Interface draft" and not run.get("profile") and run["role"] in ("Design","QA") and "coworker profile" in run["brief"].lower():
                    run["profile"]={"name":"Design","assignment":run["brief"],"source":run["id"],"evidence":run["trail"][0]}
                    run.update(role="QA",status="Review"); event="Design built coworker profile and handed it to QA"
                elif action=="test-profile" and run["role"]=="QA" and run.get("profile"):
                    p=run["profile"]
                    checks={"Original assignment":p["assignment"]==run["brief"],"Source run":p["source"]==run["id"],"CEO assignment evidence":p["evidence"]=="CEO assigned to Design"}
                    run["qa"]=checks
                    if all(checks.values()): run.update(role="Amo",status="Review")
                    event="QA checked profile: "+("passed" if all(checks.values()) else "needs changes")
                elif action=="handoff" and run["status"]=="Assigned":
                    run.update(status="Review",role="Amo" if run["role"] in ("QA","Auditor") else "QA"); event="CEO handed off to "+run["role"]
                elif action=="close" and run["status"]=="Review": run.update(status="Closed"); event="Amo closed review"
                elif action=="mentor" and 0<len(str(data.get("note","")).strip())<=800: event="Amo: "+data["note"].strip()
                else: raise ValueError("Action not permitted in this state.")
                run["trail"].append(event)
                work_timeline.stamp(run,"Amo",previous_stage,
                                    kind="stop" if action=="stop" else "feedback" if action=="mentor" else "handoff")
            if action in ("profile-start","work-start"):
                if data.get('coordination_policy') is not None:
                    if data['coordination_policy']!='portfolio-v1':
                        raise ValueError('Unknown coordination policy version.')
                    run['coordination_policy']='portfolio-v1'
                run["execution_limits"]=work_execution.limits(data.get("execution_limits",{}))
                work_schedule.set_start(run,data.get("not_before"))
                if requirements:=task_routing.declaration(data):
                    run["task_requirements"]=requirements
            if action in ("tower-start","assign"):
                if project := department_work.project_label(data.get("project")):
                    run["project"] = project
            if action in ("tower-start","assign"):
                work_timeline.stamp(run,"Amo",kind="commission")
            if action in ("profile-start","work-start","tower-start"):
                seat_retirement.require_available(conn,run,SEATS)
            conn.execute("INSERT OR REPLACE INTO runs VALUES(?,?)",(run["id"],json.dumps(run)))
            return replay.save(roadmap_work.public(run))
    finally: conn.close()
