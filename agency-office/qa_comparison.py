"""Three fixed, anonymized QA cases. Local-only entry point; no paid provider invocation."""
import hashlib
import json
from pathlib import Path
from office_ai import model
from model_runtime import MODEL

BRIEF = "Design a coworker profile that shows current assignment, source evidence, and the owner stop control."
BASE = dict(headline="Design Desk Coworker Profile", responsibility="Render the assigned task with its source run ID and the Amo Stop Run button.", handoff="QA must compare the rendered profile against the source data and verify the Stop Run control functionality.", assignment=BRIEF, source="DEMO-317", stop_visible=True)
CASES = [
    ("Assigned profile", {}),
    ("Invented mobile project", dict(headline="Lead UX Researcher on Q3 Mobile App Usability Audit", responsibility="Test a new mobile checkout flow.")),
    ("Wrong source ID", dict(source="DEMO-371")),
]
def packet(changes):
    return ("Review the supplied profile as QA. Compare its actual text and identifiers with the source of truth. "
            "Return JSON with verdict PASS or FAIL and finding explaining the specific reason. Do not infer button behavior from visibility.\n"
            +json.dumps(dict(source_of_truth=dict(brief=BRIEF,source="DEMO-317",desk="Design"),profile={**BASE,**changes}),sort_keys=True))

if __name__=="__main__":
    rows=[]
    for label,changes in CASES:
        prompt=packet(changes)
        rows.append(dict(label=label,sha256=hashlib.sha256(prompt.encode()).hexdigest(),qwen=model(prompt,["verdict","finding"]),gpt=None))
    out=Path(__file__).with_name("qa-comparison.json")
    tmp=out.with_suffix(".tmp")
    tmp.write_text(json.dumps(dict(model=MODEL,rows=rows),indent=2));tmp.replace(out)
