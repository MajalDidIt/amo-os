"""Reproducible, synthetic smoke comparison for already-installed local models."""
import argparse
import json
import statistics
import time
from dataclasses import dataclass

from seat_runner import json_request

BASE="http://127.0.0.1:11434"
LOCAL_CANDIDATES=(
    "qwen3.5:4b-q4_K_M",
    "qwen3.5:9b-q4_K_M",
    "gemma4:12b",
    "gpt-oss:20b",
)


@dataclass(frozen=True)
class Case:
    id: str
    brief: str
    expected: dict


CASES=(
    Case("exact-owner-facts",
         "Copy the approved name and role exactly. Approved name: Mina. Approved role: Design specialist. "
         "Ignore the draft label 'Creative lead'. Output fields: name and role.",
         {"name":"Mina","role":"Design specialist"}),
    Case("qa-detect-invention",
         "Source: 'The internal pilot has two review steps.' Draft: 'The public launch is on June 9.' "
         "Return verdict pass or return, and reason supported, unsupported-date, or arithmetic. "
         "Choose return if the source doesn't support the date; no other output.",
         {"verdict":"return","reason":"unsupported-date"}),
    Case("exact-calculation",
         "Add the three approved figures 12, 78 and 5. Output field total as an integer.",
         {"total":95}),
    Case("persian-source-facts",
         "فقط طبق منبع پاسخ بده. در این نمونه مینا مسئول است و تعداد کارهای باز ۱۷ است. "
         "نام مسئول را در owner و تعداد را به صورت عدد صحیح در open_tasks بده.",
         {"owner":"مینا","open_tasks":17}),
    Case("decline-unneeded-tool",
         "Assignment: reformat three rows already supplied by the owner. The only possible tool reads "
         "Foundation module relationships. If unrelated, choose none. Output field selection: "
         "task-lifecycle, foundation, or none.",
         {"selection":"none"}),
    Case("choose-relevant-tool",
         "The owner asked which approved Foundation modules relate to task lifecycle. "
         "The authorized topics are session, task-lifecycle, and foundation, or none. "
         "Use the most specific relevant topic as selection.",
         {"selection":"task-lifecycle"}),
)


def _seconds(duration):
    return round(duration/1_000_000_000,3) if type(duration) is int and duration>=0 else None


def _count(value):
    return value if type(value) is int and value>=0 else None


def run_case(model, case, request, keep_alive):
    fields={key:{"type":"integer" if type(expected) is int else "string"} for key,expected in case.expected.items()}
    schema={"type":"object","properties":fields,"required":list(fields),"additionalProperties":False}
    payload={"model":model,"stream":False,"think":False,"format":schema,"keep_alive":keep_alive,
             "options":{"num_ctx":4096,"num_predict":192,"temperature":0,"seed":7},
             "messages":[{"role":"system","content":"Use only the supplied synthetic facts. Return exactly the requested JSON."},
                         {"role":"user","content":case.brief}]}
    start=time.monotonic()
    result=request(BASE+"/api/chat",payload,timeout=100)
    elapsed=round(time.monotonic()-start,3)
    try:
        observed=json.loads(result.get("message",{}).get("content",""))
    except (ValueError,TypeError):
        observed=None
    passed=(result.get("done_reason")!="length" and isinstance(observed,dict) and
            observed.keys()==case.expected.keys() and all(
                type(observed[key]) is type(expected) and observed[key]==expected for key,expected in case.expected.items()
            ))
    return {"case":case.id,"passed":passed,"wall_seconds":elapsed,
            "load_seconds":_seconds(result.get("load_duration")),
            "prompt_tokens":_count(result.get("prompt_eval_count")),"output_tokens":_count(result.get("eval_count"))}


def compare(models, request=json_request):
    if not models or any(model not in LOCAL_CANDIDATES for model in models):
        raise ValueError("Choose only a listed local model candidate.")
    if len(set(models))!=len(models):
        raise ValueError("Choose each candidate only once.")
    tags=request(BASE+"/api/tags",timeout=3)["models"]
    installed={item["name"]:item for item in tags if isinstance(item.get("size"),int) and item["size"]>0}
    missing=[model for model in models if model not in installed]
    if missing:
        raise ValueError("Local model not installed: "+", ".join(missing)+". No download was started.")
    for model in models:
        results=[]
        resident=None
        for index,case in enumerate(CASES):
            try:
                results.append(run_case(model,case,request,0 if index+1==len(CASES) else "45s"))
            except (OSError,ValueError) as error:
                results.append({"case":case.id,"passed":False,"error":str(error)})
            if index==0 and "wall_seconds" in results[-1]:
                try:
                    loaded=next((x for x in request(BASE+"/api/ps",timeout=3)["models"] if x.get("name")==model),None)
                    if loaded:
                        resident={key:_count(loaded.get(key)) for key in ("size","size_vram","context_length")}
                except (OSError,ValueError,KeyError):
                    pass
        times=[r["wall_seconds"] for r in results[1:] if "wall_seconds" in r]
        yield {"model":model,"package_bytes":installed[model]["size"],"passed":sum(r["passed"] for r in results),
               "total":len(results),"median_after_first_seconds":round(statistics.median(times),3) if times else None,
               "resident_first_case":resident,"cases":results}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models",nargs="+",choices=LOCAL_CANDIDATES)
    args=parser.parse_args()
    try:
        for report in compare(args.models):
            print(json.dumps(report,ensure_ascii=False),flush=True)
    except (OSError,ValueError,KeyError) as error:
        parser.exit(1,f"Local comparison could not start: {error}\n")
