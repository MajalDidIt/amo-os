"""Local, inert department deliverables and deterministic source checks."""
import hashlib
import json
import math
import re
from datetime import date
from pathlib import Path

import council

CONTRACTS = json.loads(Path(__file__).with_name("work-contracts.json").read_text())
HEX_COLOR = re.compile(r"#[0-9A-Fa-f]{6}\Z")


def contrast_ratio(foreground, background):
    """WCAG sRGB relative-luminance ratio for two opaque specified hex colors."""
    def luminance(color):
        channels = [int(color[index:index+2],16)/255 for index in (1,3,5)]
        linear = [value/12.92 if value <= 0.04045 else ((value+0.055)/1.055)**2.4
                  for value in channels]
        return sum(weight*value for weight,value in zip((0.2126,0.7152,0.0722),linear))
    bright,dim=sorted((luminance(foreground),luminance(background)),reverse=True)
    return (bright+0.05)/(dim+0.05)


def project_label(value):
    if value is None or value == "":
        return None
    if not isinstance(value, str) or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError("Project label must be plain text.")
    label = value.strip()
    if len(label) > 80:
        raise ValueError("Project label must be at most 80 characters.")
    return label or None


def _block(value, limit, label):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= limit:
        raise ValueError(f"{label} must have between 1 and {limit} characters.")
    if any((ord(c) < 32 and c != "\n") or ord(c) == 127 for c in value):
        raise ValueError(f"{label} must be plain text.")
    return value.strip()


def _int(value, label, ceiling=20_000_000):
    if type(value) is not int or abs(value) > ceiling:
        raise ValueError(f"{label} requires a whole number between {-ceiling} and {ceiling}.")
    return value


def _field(value, spec):
    label, kind, *params = spec
    if kind in ("line", "optional_line"):
        return council.line(value, params[0], label)
    if kind == "block":
        return _block(value, params[0], label)
    if kind == "integer":
        return _int(value,label)
    if kind == "date":
        clean = council.line(value, 10, label)
        try:
            if date.fromisoformat(clean).isoformat() == clean:
                return clean
        except ValueError:
            pass
        raise ValueError(f"{label} requires a real date in YYYY-MM-DD format.")
    minimum=params[1] if len(params)>1 else 1
    if not isinstance(value,list) or not minimum <= len(value) <= params[0]:
        raise ValueError(f"{label} requires between {minimum} and {params[0]} entries.")
    if kind == "numbers":
        return [_int(x,label,1_000_000) for x in value]
    if kind == "lines":
        return [council.line(x,230,label) for x in value]
    raise ValueError("Unknown contract field.")


def validate(value, fields):
    required = {key for key, spec in fields.items() if spec[1] != "optional_line"}
    if not isinstance(value, dict) or not required <= value.keys() <= fields.keys():
        raise ValueError("Provide the complete approved field set and no extra fields.")
    return {key: _field(value[key], spec) for key, spec in fields.items() if key in value}


def start(data, run_id, departments):
    from assignment_notes import attach
    template = data.get("template")
    if not isinstance(template,str) or template not in CONTRACTS:
        raise ValueError("Choose an approved department template.")
    contract = CONTRACTS[template]
    section = contract["section"]
    worker, qa = data.get("worker_seat"), data.get("qa_seat")
    if section not in departments or section=="QA" or any(type(n) is not int or not 1 <= n <= 10 for n in (worker,qa)):
        raise ValueError("Choose a department worker and a separate QA worker.")
    source = validate(data.get("source"),contract["source"])
    if template == "accessibility-audit":
        if not all(HEX_COLOR.fullmatch(source[key]) for key in ("foreground","background")):
            raise ValueError("Accessibility audit requires two opaque #RRGGBB colors.")
        if source["text_size"] not in ("normal","large"):
            raise ValueError("Accessibility audit text class must be normal or large.")
    contract_version=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    run = dict(id=run_id, workflow=4, template=template, contract=contract, contract_version=contract_version,
               job=contract["label"], section=section,
               seat=worker, qa_seat=qa, status="Worker", role=f"{section} worker {worker}",
               risk="review only", revision=0, brief=_block(data.get("brief"),1500,"Brief"),
               source=source, artifact_versions=[], artifact_reviews=[],
               trail=[f"Owner commissioned {contract['label']} · {section} {worker} → QA {qa}"])
    if project := project_label(data.get("project")):
        run["project"] = project
    if "council" in data:
        run.update(council_plan=council.settings(data["council"],departments,origin=section),council_rounds=[])
    attach(run,data)
    import work_timeline
    work_timeline.stamp(run,"Amo",kind="commission")
    return run


def schema(fields):
    def field(spec):
        _,kind,*params=spec
        if kind == "integer":
            return {"type":"integer","minimum":-20_000_000,"maximum":20_000_000}
        if kind == "lines":
            return {"type":"array","minItems":params[1] if len(params)>1 else 1,"maxItems":params[0],
                    "items":{"type":"string","maxLength":230}}
        return {"type":"string","maxLength":10 if kind=="date" else params[0]}
    return {"type":"object","properties":{key:field(spec) for key,spec in fields.items()},
            "required":list(fields),"additionalProperties":False}


def checks(run, content):
    sources = run["source"]
    rules = {
        "equal": lambda a,b: a==b,
        "different": lambda a,b: a!=b,
        "source_contains": lambda a,b: a in b,
        "contains_source": lambda a,b: b in a,
        "contains_optional_source": lambda a,b: b in a,
        "sum": lambda a,b: a==sum(b),
        "all_terms": lambda a,b: all(term in a for term in b),
    }
    results={label:rules[rule](content[field],sources[source]) for label,rule,field,source in
            run["contract"]["checks"] if rule!="contains_optional_source" or source in sources}
    if run["template"] == "accessibility-audit":
        ratio=contrast_ratio(sources["foreground"],sources["background"])
        threshold=4.5 if sources["text_size"] == "normal" else 3.0
        results["Measured ratio agrees with source colors"]=content["ratio_milli"]==math.floor(ratio*1000)
        results["Contrast conclusion uses unrounded ratio"]=content["contrast_outcome"]==(
            "pass" if ratio >= threshold else "fail")
        results["Keyboard result is explicit"]=content["keyboard_outcome"] in ("pass","fail")
    return results
