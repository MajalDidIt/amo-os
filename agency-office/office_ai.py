"""Local-only model workers. Never run model text as code or hold the ledger lock during inference."""
import hashlib,json,sqlite3,threading,urllib.request,uuid
import office
import work_timeline
from model_runtime import MODEL

def model(prompt,fields):
    schema={"type":"object","properties":{k:{"type":"string"} for k in fields},"required":fields}
    body=json.dumps(dict(model=MODEL,prompt=prompt,stream=False,think=False,format=schema,options={"temperature":0.2,"num_predict":320})).encode()
    req=urllib.request.Request("http://127.0.0.1:11434/api/generate",data=body,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=150) as response:
        out=json.loads(json.load(response)["response"])
    if not all(isinstance(out.get(k),str) and out[k].strip() for k in fields): raise ValueError("Incomplete model response")
    return {k:out[k][:1200] for k in fields}

def edit(id,fn):
    with sqlite3.connect(office.DB) as db:
        db.execute("BEGIN IMMEDIATE")
        row=db.execute("SELECT doc FROM runs WHERE id=?",(id,)).fetchone()
        if not row: raise ValueError("Unknown run")
        r=json.loads(row[0])
        if r["status"] in ("Closed","Stopped"): raise ValueError("Run is closed")
        fn(r)
        db.execute("UPDATE runs SET doc=? WHERE id=?",(json.dumps(r),id))
        return r

def start(data):
    id=data.get("id"); design=data["action"]=="ai-design"; ticket=uuid.uuid4().hex
    def claim(r):
        previous_stage=r['status']
        if r["job"]!="Interface draft" or not r.get("profile"): raise ValueError("Existing interface profile required")
        expected=("Review","AI error","Owner review") if design else ("Browser QA",)
        if r["status"] not in expected: raise ValueError("Not ready for this step")
        if not design and data.get("version")!=r.get("version"): raise ValueError("Stale browser profile")
        r.update(ticket=ticket,status="Design working" if design else "QA working",role="Design" if design else "QA")
        r["trail"].append(r["role"]+" started · "+MODEL)
        work_timeline.stamp(r,"Amo",previous_stage,kind="execution-request")
    r=edit(id,claim)
    def worker():
        try:
            if design:
                artifact=model("Write three short UI labels for the real Amo Robot Office Design desk. Facts ONLY: CEO assigned Design to build a coworker profile. The profile displays the current assignment, the source run ID, and Amo's Stop run button. QA inspects this rendered profile in the browser. Headline: name the Design desk and coworker profile. Responsibility: describe this exact assignment. Handoff: tell QA to compare the rendered assignment and source and check Stop run. No fictional business, products, people, dates, git, or unrelated work. Source brief: "+r["brief"],["headline","responsibility","handoff"])
                version=hashlib.sha256(json.dumps(artifact,sort_keys=True).encode()).hexdigest()
                change=dict(artifact=artifact,version=version,role="QA",status="Browser QA",ai_review=None)
                event="Design delivered "+version[:10]+" → QA browser check"
            else:
                evidence=data.get("observed",{})
                wanted={**r["artifact"],"source":r["id"],"assignment":r["brief"],"stop":True}
                checks={k:evidence.get(k)==v for k,v in wanted.items()}
                checks["Profile describes the assignment"]="coworker profile" in (r["artifact"]["headline"]+" "+r["artifact"]["responsibility"]).lower()
                review=model("Independent QA: inspect browser-observed text for factual relevance to the CEO brief, not just field presence. FAIL if it invents other projects, tasks, roles, deadlines or permissions. Confirm the handoff is appropriate for this exact profile. Return verdict PASS or FAIL and a specific finding. Stop visibility is not proof of cancellation. "+json.dumps({"brief":r["brief"],"browser":evidence,"matches":checks})[:7000],["verdict","finding"])
                passed=all(checks.values()) and review["verdict"].strip().upper()=="PASS"
                change=dict(role="Amo",status="Review",ai_review=dict(**review,passed=passed,checks=checks,version=r["version"]))
                event="QA → Amo · "+("passed" if passed else "needs revision")
        except Exception as exc:
            change=dict(status="AI error",role="Amo");event="Worker failed: "+type(exc).__name__
        def finish(current):
            if current.get("ticket")!=ticket: raise ValueError("Superseded")
            previous_stage=current['status']
            current.update(change);current["trail"].append(event)
            work_timeline.stamp(current,("Design" if design else "QA")+" (legacy local worker)",previous_stage)
        try: edit(id,finish)
        except ValueError: pass
    threading.Thread(target=worker,daemon=True).start()
    return {"accepted":True}
