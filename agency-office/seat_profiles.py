"""Owner-authored seat setup. Catalog references do not grant runtime tools."""
import json
import re
from pathlib import Path

from council import line, timestamp


def _read(path):
    with path.open(encoding="utf-8", errors="replace") as stream:
        return stream.read(20_000)


def _display(value, limit):
    if not isinstance(value,str):
        return ""
    return " ".join(value.split())[:limit]


def _skill(path, identity):
    try:
        content=_read(path)
    except OSError:
        return None
    header=re.match(r"^---\s*\n(.*?)\n---\s*\n",content,re.S)
    if not header:
        return None
    text=header.group(1)
    name=re.search(r"^name:\s*(.*)$",text,re.M)
    desc=re.search(r"^description:[ \t]*(.*(?:\n[ \t]+.*)*)$",text,re.M)
    if not name or not desc:
        return None
    return dict(id=identity,label=_display(name.group(1).strip("\x22\x27"),90),
                summary=_display(desc.group(1).lstrip(">|").strip().strip("\x22\x27"),280))


def _version_key(path):
    return tuple(int(part) for part in re.findall(r"\d+",path.name)[:5]),path.name


def inventory():
    home=Path.home()
    skills={}
    plugins={}
    for label,root in (("local",home/".codex/skills"),("agents",home/".agents/skills")):
        for path in sorted(root.glob("*/SKILL.md"))[:300]:
            identity=f"{label}/{path.parent.name}"
            if entry:=_skill(path,identity):
                skills[identity]=entry
    cache=home/".codex/plugins/cache"
    latest={}
    for manifest in sorted(cache.glob("*/*/*/.codex-plugin/plugin.json"))[:600]:
        directory=manifest.parents[1]
        identity=f"{directory.parent.parent.name}/{directory.parent.name}"
        if identity not in latest or _version_key(directory)>_version_key(latest[identity].parents[1]):
            latest[identity]=manifest
    for identity,manifest in latest.items():
        try:
            data=json.loads(_read(manifest))
        except (OSError,ValueError):
            continue
        if not isinstance(data,dict):
            continue
        interface=data.get("interface")
        title=interface.get("displayName") if isinstance(interface,dict) else None
        plugins[identity]=dict(id=identity,label=_display(title,90) or _display(data.get("name"),90) or identity.split("/")[-1],
                               summary=_display(data.get("description"),180),status="Catalog only")
        for path in sorted((manifest.parents[1]/"skills").glob("*/SKILL.md"))[:60]:
            skill_id=f"plugin/{identity}/{path.parent.name}"
            if entry:=_skill(path,skill_id):
                skills[skill_id]=entry
    return {"skills":skills,"plugins":plugins}


def load(conn, seat):
    _setup(conn)
    row=conn.execute("SELECT doc FROM seat_profiles WHERE seat=?",(seat,)).fetchone()
    profile=json.loads(row[0]) if row else dict(seat_id=seat,revision=0,name="",instructions="",skills=[],plugins=[])
    profile.setdefault("playbooks",{})
    return profile


def _setup(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS seat_profiles (seat TEXT PRIMARY KEY, doc TEXT NOT NULL)")


def display_names(conn):
    _setup(conn)
    return {seat:profile["name"] for seat,doc in conn.execute("SELECT seat, doc FROM seat_profiles")
            if (profile:=json.loads(doc)).get("name")}


def guidance(conn, seat):
    profile=load(conn,seat)
    return {k:profile[k] for k in ("revision","name","instructions","skills","playbooks")}


def _text(value,limit):
    if not isinstance(value,str) or len(value.strip())>limit or any(ord(c)<32 and c!="\n" for c in value):
        raise ValueError(f"Enter plain text, at most {limit} characters.")
    return value.strip()


def _pick(values,scope,limit):
    if (not isinstance(values,list) or len(values)>limit or
        not all(isinstance(v,str) and v in scope for v in values) or len(set(values))!=len(values)):
        raise ValueError(f"Select up to {limit} unique references from the local catalog.")
    return [scope[i] for i in values]


def _playbooks(values, skills):
    allowed={item["id"] for item in skills}
    if not isinstance(values,dict) or not values.keys() <= allowed:
        raise ValueError("A playbook must belong to a selected skill.")
    notes={key:_text(value,1500) for key,value in values.items()}
    if sum(map(len,notes.values()))>3500:
        raise ValueError("Keep the combined skill playbooks within 3,500 characters.")
    return {key:value for key,value in notes.items() if value}


def owner_access(conn,data,seats):
    action=data["action"]
    if action=="seat-catalog":
        return {key:sorted(items.values(),key=lambda x:x["label"].casefold()) for key,items in inventory().items()}
    seat=data.get("seat_id")
    if not isinstance(seat,str) or seat not in seats:
        raise ValueError("Choose an existing seat.")
    profile=load(conn,seat)
    if action=="seat-profile-get":
        return profile
    if type(data.get("revision")) is not int or data["revision"]!=profile["revision"]:
        raise ValueError("Seat setup changed. Reload before saving.")
    catalog=inventory()
    raw_name=_text(data.get("name"),60)
    skills=_pick(data.get("skills"),catalog["skills"],5)
    retained={item["id"]:profile["playbooks"][item["id"]] for item in skills if item["id"] in profile["playbooks"]}
    saved=dict(seat_id=seat,revision=profile["revision"]+1,name=line(raw_name,60,"Name") if raw_name else "",
               instructions=_text(data.get("instructions"),2200),
               skills=skills,playbooks=_playbooks(data.get("playbooks",retained),skills),
               plugins=_pick(data.get("plugins"),catalog["plugins"],12),updated_at=timestamp())
    conn.execute("INSERT OR REPLACE INTO seat_profiles(seat,doc) VALUES(?,?)",(seat,json.dumps(saved)))
    return saved
