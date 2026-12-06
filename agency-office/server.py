#!/usr/bin/env python3
"""Local-only Amo Command Center prototype.

It provides a visible, voice-first advisory surface. Voice output uses the
locally installed OmniVoice model; speech recognition uses a local
faster-whisper model downloaded once to this Mac on first use. It never
performs desktop, financial, or online actions—those are proposed as
confirmation-required actions only.
"""

from __future__ import annotations

import json
import hashlib
import io
import office
import startup_diagnostics
import importlib.util
import secrets
OFFICE_KEY = secrets.token_urlsafe(32)
import os
import re
import selectors
import shutil
import subprocess
import tempfile
import threading
import time
import uuid
import wave
import urllib.request
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import MappingProxyType
from urllib.parse import urlparse
from local_answers import answer as local_answer, grounded_answer, VoiceConfirmations
from model_runtime import LocalRuntime, MODEL
from work_model_probe import LOCAL_PROBE

local_runtime = LocalRuntime()
voice_confirmations = VoiceConfirmations(local_runtime.answer, local_runtime.remember)

ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "runtime"
AUDIO = RUNTIME / "audio"
ACTIVITY = RUNTIME / "activity.jsonl"
INCIDENTS = RUNTIME / "incidents.json"
CONNECTION_REQUESTS = RUNTIME / "connection_requests.json"
INTEGRATION_STATE = RUNTIME / "integration_state.json"
OMNIVOICE_REPO = Path("/Users/amomajal/open source codex/ai-machines/OmniVoice")
OMNIVOICE_BIN = Path(
    "/Users/amomajal/open source codex/ai-machines/venvs/omnivoice/bin/omnivoice-infer"
)
WHISPER_MODEL = os.environ.get("AMO_STT_MODEL", "small")
MAX_AUDIO_BYTES = 20 * 1024 * 1024
PROJECTS = {
    "Amo OS": Path("/Users/amomajal/amo os documents"),
    "Command Center": ROOT,
    "OmniVoice": OMNIVOICE_REPO,
}
DESKTOP_TARGETS = {
    "amo-os": Path("/Users/amomajal/amo os documents"),
    "command-center": ROOT,
    "omnivoice": OMNIVOICE_REPO,
}
ONLINE_SERVICES = {
    "gmail": {"name": "Gmail", "read": "Read mail metadata and selected messages", "draft": "Prepare reply drafts", "execute": "Send only after explicit confirmation"},
    "calendar": {"name": "Google Calendar", "read": "Read events and availability", "draft": "Prepare event proposals", "execute": "Create, update, or cancel only after explicit confirmation"},
    "github": {"name": "GitHub", "read": "Read repositories, issues, and pull requests", "draft": "Prepare issue or pull-request drafts", "execute": "Create, merge, or push only after explicit confirmation"},
    "drive": {"name": "Google Drive", "read": "Read file metadata and approved documents", "draft": "Prepare organization recommendations", "execute": "Move, share, or delete only after explicit confirmation"},
}

_whisper_model = None
_whisper_lock = threading.Lock()
_speech_lock = threading.Lock()
_speech_process = None


def now() -> str:
    return time.strftime("%H:%M")


def ensure_runtime() -> None:
    AUDIO.mkdir(parents=True, exist_ok=True)


def record_event(kind: str, detail: str, status: str = "recorded") -> None:
    """Persist a privacy-conscious audit event. Never store recordings or raw requests."""
    ensure_runtime()
    event = {"id": uuid.uuid4().hex[:10], "time": time.strftime("%Y-%m-%d %H:%M:%S"), "kind": kind, "detail": detail, "status": status}
    with ACTIVITY.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event) + "\n")


def recent_activity(limit: int = 12) -> list[dict]:
    if not ACTIVITY.exists():
        return []
    lines = ACTIVITY.read_text(encoding="utf-8").splitlines()[-limit:]
    events = []
    for line in reversed(lines):
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


def read_incidents() -> list[dict]:
    if not INCIDENTS.exists():
        return []
    try:
        return json.loads(INCIDENTS.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def create_incident(payload: dict) -> dict:
    summary = " ".join(str(payload.get("summary", "")).split())[:280]
    evidence = str(payload.get("evidence", "")).strip()[:4000]
    impact = str(payload.get("impact", "normal")).lower()
    if not summary:
        raise ValueError("An incident summary is required.")
    if impact not in {"low", "normal", "high", "critical"}:
        raise ValueError("Choose a valid impact level.")
    advice = legacy_advisory_for(f"error {summary}")
    incident = {
        "id": f"INC-{time.strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}",
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "summary": summary,
        "evidence": evidence,
        "impact": impact,
        "status": "open",
        "next_actions": advice["actions"],
    }
    incidents = read_incidents()
    incidents.insert(0, incident)
    ensure_runtime()
    INCIDENTS.write_text(json.dumps(incidents, indent=2), encoding="utf-8")
    record_event("incident", f"Recorded {incident['id']} ({impact} impact)", "open")
    return incident


def read_connection_requests() -> list[dict]:
    if not CONNECTION_REQUESTS.exists():
        return []
    try:
        return json.loads(CONNECTION_REQUESTS.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def request_connection(service_id: str) -> dict:
    service = ONLINE_SERVICES.get(service_id)
    if service is None:
        raise ValueError("That online service is not available.")
    request = {
        "id": f"CONN-{uuid.uuid4().hex[:8].upper()}",
        "service": service_id,
        "requested_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "status": "awaiting explicit authorization",
    }
    requests = read_connection_requests()
    if not any(item["service"] == service_id and item["status"] == request["status"] for item in requests):
        requests.insert(0, request)
        ensure_runtime()
        CONNECTION_REQUESTS.write_text(json.dumps(requests, indent=2), encoding="utf-8")
        record_event("online connector", f"Requested scoped {service['name']} connection", "awaiting authorization")
    return request


def read_integration_state() -> dict:
    """Read local connector state. This never attempts account authentication."""
    if not INTEGRATION_STATE.exists():
        return {}
    try:
        payload = json.loads(INTEGRATION_STATE.read_text(encoding="utf-8"))
        return payload if isinstance(payload, dict) else {}
    except json.JSONDecodeError:
        return {}


def integration_catalog() -> list[dict]:
    """Return app capability separately from unverified historical status notes."""
    state = read_integration_state()
    cards = []
    for key, service in ONLINE_SERVICES.items():
        record = state.get(key, {})
        if not isinstance(record, dict):
            record = {}
        cards.append({
            "id": key,
            **service,
            # This app defines request cards, but no account connector clients.
            # A legacy local note cannot establish present authentication or a working call.
            "status": "not connected in app",
            "app_configuration": "not configured",
            "account_authentication": "not verified",
            "functional_test": "not run",
            "recorded_status": record.get("status", "none") if isinstance(record.get("status", "none"), str) else "none",
            "note": record.get("note", "No account access has been granted to this local app."),
        })
    return cards


def advisory_for(text: str) -> dict:
    return local_answer(text)


def legacy_advisory_for(text: str) -> dict:
    """Return a deterministic, auditable recommendation—not an action."""
    prompt = " ".join(text.lower().split())
    if any(word in prompt for word in ("error", "failed", "broken", "issue", "problem")):
        return {
            "mode": "incident review",
            "summary": "I will preserve the evidence, classify the failure, and propose a reversible recovery path.",
            "actions": [
                "Capture the exact error, timestamp, and affected system.",
                "Check recent changes and available logs without changing state.",
                "Prepare a recovery recommendation with rollback options.",
            ],
            "requires_confirmation": True,
        }
    if any(word in prompt for word in ("email", "send", "post", "publish", "buy", "pay", "transfer")):
        return {
            "mode": "external action review",
            "summary": "This request could affect an external account or another person, so I can draft and verify it but will not send or spend without confirmation.",
            "actions": [
                "Prepare the requested draft or transaction details.",
                "Show destination, scope, cost, and irreversible effects.",
                "Wait for explicit confirmation before any external action.",
            ],
            "requires_confirmation": True,
        }
    return {
        "mode": "command planning",
        "summary": "I have converted your request into a safe local execution brief.",
        "actions": [
            "Clarify the desired outcome and completion evidence.",
            "Inspect relevant local information before changing anything.",
            "Present the smallest reversible next action for approval.",
        ],
        "requires_confirmation": False,
    }


def local_transcribe(audio_path: Path, language: str = 'auto') -> str:
    if language not in {'auto', 'fa', 'en'}:
        raise ValueError('Choose auto, fa or en for speech input.')
    global _whisper_model
    with _whisper_lock:
        if _whisper_model is None:
            from faster_whisper import WhisperModel

            # CPU keeps this compatible with Apple Silicon without cloud access.
            _whisper_model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8", local_files_only=True)
        import numpy as np

        # The browser sends PCM WAV. Decoding it ourselves keeps this local and
        # avoids shelling out to ffmpeg or relying on a platform-specific codec.
        with wave.open(str(audio_path), "rb") as source:
            if source.getcomptype() != "NONE" or source.getsampwidth() != 2:
                raise ValueError("Voice input must be uncompressed 16-bit WAV audio.")
            channels = source.getnchannels()
            sample_rate = source.getframerate()
            samples = np.frombuffer(source.readframes(source.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
        if channels > 1:
            samples = samples.reshape(-1, channels).mean(axis=1)
        if sample_rate != 16000:
            target_length = max(1, round(len(samples) * 16000 / sample_rate))
            samples = np.interp(
                np.linspace(0, len(samples) - 1, target_length),
                np.arange(len(samples)),
                samples,
            ).astype(np.float32)
        segments, _info = _whisper_model.transcribe(samples, beam_size=3, language=None if language == 'auto' else language)
        return " ".join(segment.text.strip() for segment in segments).strip()


def local_speak(text: str) -> str:
    global _speech_process
    ensure_runtime()
    output_name = f"response-{uuid.uuid4().hex}.wav"
    output_path = AUDIO / output_name
    with _speech_lock:
        if _speech_process is None or _speech_process.poll() is not None:
            with (RUNTIME / 'speech-worker.log').open('a') as log:
                _speech_process = subprocess.Popen(
                    [str(OMNIVOICE_BIN.parent / 'python'), str(ROOT / 'speech_worker.py'), str(OMNIVOICE_REPO / 'models/OmniVoice')],
                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log, text=True,
                    env={**os.environ, 'HF_HUB_OFFLINE':'1', 'TRANSFORMERS_OFFLINE':'1'})
        _speech_process.stdin.write(json.dumps({'text':text[:600], 'language':'fa' if re.search(r'[\u0600-\u06ff]', text) else 'en', 'output':str(output_path)})+'\n')
        _speech_process.stdin.flush()
        with selectors.DefaultSelector() as selector:
            selector.register(_speech_process.stdout, selectors.EVENT_READ)
            if not selector.select(120):
                _speech_process.kill(); _speech_process.wait()
                raise RuntimeError('Local speech generation timed out.')
            result = json.loads(_speech_process.stdout.readline())
        if not result.get('ok') or not output_path.exists():
            raise RuntimeError('Local speech worker failed: '+result.get('error', 'missing audio'))
    return f"/runtime/audio/{output_name}"


def git_state(project: Path) -> dict:
    """Read project state only; never stages, commits, or changes files."""
    if not (project / ".git").exists():
        return {"kind": "folder", "detail": "Not a Git repository"}
    result = subprocess.run(
        ["git", "--no-optional-locks", "status", "--short"], cwd=project, capture_output=True, text=True, timeout=8
    )
    if result.returncode:
        return {"kind": "warning", "detail": "Git status could not be read"}
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return {
        "kind": "attention" if lines else "healthy",
        "detail": "Clean working tree" if not lines else f"{len(lines)} uncommitted change(s) need review",
    }


def local_health() -> dict:
    disk = shutil.disk_usage("/")
    readiness = startup_readiness()
    projects = []
    for name, path in PROJECTS.items():
        if path.exists():
            projects.append({"name": name, "path": str(path), **git_state(path)})
        else:
            projects.append({"name": name, "path": str(path), "kind": "warning", "detail": "Folder is unavailable"})
    return {
        "checked_at": now(),
        "system": {
            "disk_free_gb": round(disk.free / 1024**3, 1),
            "disk_total_gb": round(disk.total / 1024**3, 1),
            "load_average": round(os.getloadavg()[0], 2),
        },
        "voice": {
            "output_ready": next(row["state"] == "files-present" for row in readiness["checks"] if row["id"] == "speech-output"),
            "input_ready": next(row["state"] == "files-present" for row in readiness["checks"] if row["id"] == "speech-input"),
            "privacy": "Audio stays on this Mac after the one-time local model downloads.",
        },
        "readiness": readiness,
        "projects": projects,
        "boundary": "Read-only signals only. No process, desktop, account, or financial action is performed.",
    }


def local_model_list() -> list[str]:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open("http://127.0.0.1:11434/api/tags", timeout=1.5) as response:
        payload = json.load(response)
    if not isinstance(payload, dict) or not isinstance(payload.get("models"), list):
        raise ValueError("Invalid local model list")
    return [item["name"] for item in payload["models"] if isinstance(item, dict) and isinstance(item.get("name"), str)]


def whisper_model_location(name: str) -> Path:
    local = Path(name)
    if local.is_dir() or local.is_absolute():
        return local
    from faster_whisper.utils import _MODELS
    repository = _MODELS.get(name, name)
    if "/" not in repository or repository.startswith("/"):
        return local
    cache = os.environ.get("HF_HUB_CACHE") or os.environ.get("HUGGINGFACE_HUB_CACHE")
    if not cache:
        home = os.environ.get("HF_HOME")
        if not home:
            home = os.path.join(os.environ.get("XDG_CACHE_HOME", str(Path.home() / ".cache")), "huggingface")
        cache = os.path.join(home, "hub")
    return Path(os.path.expandvars(os.path.expanduser(cache))) / ("models--" + repository.replace("/", "--"))


def startup_readiness() -> dict:
    package = importlib.util.find_spec("faster_whisper") is not None
    try:
        cache = whisper_model_location(WHISPER_MODEL) if package else Path(WHISPER_MODEL)
    except (ImportError, ValueError):
        cache = Path(WHISPER_MODEL)
        package = False
    return startup_diagnostics.inspect(
        ledger=office.DB, model=MODEL, list_models=local_model_list,
        whisper_package=package,
        whisper_cache=cache, whisper_name=WHISPER_MODEL,
        voice_python=OMNIVOICE_BIN.parent / "python", voice_dir=OMNIVOICE_REPO / "models/OmniVoice")


def decision_briefing() -> dict:
    """Create transparent local priorities from verified signals and incident records."""
    health = local_health()
    incidents = read_incidents()
    priorities = []
    severity_order = {"critical": 0, "high": 1, "normal": 2, "low": 3}
    for incident in sorted((item for item in incidents if item.get("status") == "open"), key=lambda item: severity_order.get(item.get("impact"), 9)):
        priorities.append({
            "level": incident["impact"],
            "title": f"Review {incident['id']}",
            "reason": incident["summary"],
            "action": incident["next_actions"][0],
            "requires_confirmation": True,
        })
    for project in health["projects"]:
        if project["kind"] == "attention":
            priorities.append({
                "level": "normal",
                "title": f"Review {project['name']} changes",
                "reason": project["detail"],
                "action": "Inspect the working tree and decide whether each change should be kept, committed, or reverted.",
                "requires_confirmation": True,
            })
    priorities.append({
        "level": "low",
        "title": "Choose the first online connector",
        "reason": "No online accounts are connected to the Command Center.",
        "action": "Select one service and define its read, draft, approve, and execute permissions before connecting it.",
        "requires_confirmation": True,
    })
    return {
        "generated_at": now(),
        "source": "Local health and incident records only; no cloud model used.",
        "priorities": priorities[:6],
    }


def visible_desktop_apps() -> dict:
    """Read visible app names via macOS only after a user-triggered request."""
    script = 'tell application "System Events" to get name of every application process whose visible is true'
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=10)
    if result.returncode:
        return {
            "available": False,
            "apps": [],
            "message": "macOS Accessibility permission is required before the Command Center can read visible apps.",
        }
    apps = [item.strip() for item in result.stdout.strip().split(",") if item.strip()]
    return {"available": True, "apps": apps, "message": f"Read {len(apps)} visible app(s) locally."}


class CommandCenterHandler(SimpleHTTPRequestHandler):
    STATIC_WEB = frozenset({
        "/", "/index.html", "/office.html", "/style.css", "/tower.css", "/atlas.css", "/lobby.css",
        "/app.js", "/owner.js", "/owner-runner-overview.js", "/lobby-elevator.js", "/seat-setup.css", "/seat-route.js", "/conversation.js", "/office.js", "/atlas.js", "/atlas-interiors.js",
        "/roadmap-view.js", "/roadmap-lobby.js", "/roadmap.css", "/trial-desk.js", "/notebook-view.js",
        "/desk-search.js", "/desk-search-data.js",
        "/handoff-timeline.js", "/handoff-timeline-data.js",
        "/office-request.js", "/office-state.js", "/office-state.css",
        "/coordination-view.js",
        "/omniroute-view.js", "/runner-view.js", "/recorded-results-data.js", "/recorded-results-view.js", "/recorded-results.css", "/owner-task-view.js",
        "/floor-workload.js",
        "/field-guide.html", "/field-guide.css",
        "/seat-console.js", "/seat-setup.js", "/seat-desk.html", "/seat-desk.js", "/profile-view.js", "/council-view.js", "/dossier.css",
        "/departments.json", "/work-contracts.json", "/department-view.js", "/execution-view.js", "/qa-comparison.js", "/qa-comparison.json", "/qa-calibration.js",
        "/vendor/three/three.module.min.js", "/vendor/three/LICENSE",
    })

    def send_head(self):
        path = urlparse(self.path).path
        if path in self.STATIC_WEB:
            name = "index.html" if path == "/" else path[1:]
            body = STARTUP_WEB[name]
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", self.guess_type(name))
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return io.BytesIO(body)
        if not re.fullmatch(r"/runtime/audio/response-[0-9a-f]{32}\.wav", path):
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        target = ROOT / path[1:]
        if not target.is_file() or target.resolve() != target:
            self.send_error(HTTPStatus.NOT_FOUND)
            return None
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Amo-Build', BUILD_ID)
        super().end_headers()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, format: str, *args) -> None:
        print(f"[{now()}] {format % args}")

    def send_json(self, payload: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self) -> dict:
        size = int(self.headers.get("Content-Length", "0"))
        if size > MAX_AUDIO_BYTES:
            raise ValueError("Request is too large.")
        return json.loads(self.rfile.read(size).decode("utf-8"))

    def agent_endpoint(self, action):
        from agent_access import AuthenticationError

        host = f"127.0.0.1:{self.server.server_port}"
        origin = self.headers.get("Origin")
        if self.headers.get("Host") != host or (origin is not None and origin != f"http://{host}"):
            self.send_json({"error": "Local API only."}, HTTPStatus.FORBIDDEN)
            return
        scheme, _, token = self.headers.get("Authorization", "").partition(" ")
        if scheme.lower() != "bearer" or not token.startswith("amo_agent_"):
            self.send_json({"error": "Seat key required."}, HTTPStatus.UNAUTHORIZED)
            return
        try:
            data = {}
            if action != "agent-inbox":
                size = int(self.headers.get("Content-Length", "0"))
                if self.headers.get_content_type() != "application/json" or not 1 <= size <= 32768:
                    raise ValueError("A JSON decision object of at most 32 KiB is required.")
                data = self.read_json()
                if not isinstance(data, dict):
                    raise ValueError("A JSON decision object is required.")
            result=office.desk(dict(data, action=action), agent_token=token)
            if action=="agent-inbox" and hasattr(self.server,"omniroute"):
                # Identity comes from authenticated Office token, never query/body.
                result["gateway"]=self.server.omniroute.seat_status(result["seat"]["id"])
            self.send_json(result)
        except AuthenticationError as error:
            self.send_json({"error": str(error)}, HTTPStatus.UNAUTHORIZED)
        except PermissionError as error:
            self.send_json({"error": str(error)}, HTTPStatus.FORBIDDEN)
        except (ValueError, UnicodeError) as error:
            self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/api/office/features":
            self.send_json({"project_labels": True, "accessibility_audit": True, "scheduled_starts": True})
            return
        if path == "/api/agents/v1/inbox":
            self.agent_endpoint("agent-inbox")
            return
        if path == "/api/status":
            self.send_json(
                {
                    "local": True,
                    "voice_output": "OmniVoice on Apple Silicon",
                    "voice_input": f"faster-whisper {WHISPER_MODEL} (local, loaded on first voice turn)",
                    "reasoning_model": MODEL,
                    "build": BUILD_ID,
                    "automation": "approved source inspection and new local project notes",
                }
            )
            return
        if path in ("/api/office","/api/office/executions"):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or not secrets.compare_digest(self.headers.get("X-Office-Owner",""), OFFICE_KEY):
                self.send_json({"error":"Owner key required"}, HTTPStatus.FORBIDDEN)
                return
            self.send_json(office.desk({"action":"list-executions"} if path.endswith("/executions") else {}))
            return
        if path == "/api/office/heartbeat":
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or not secrets.compare_digest(self.headers.get("X-Office-Owner",""), OFFICE_KEY):
                self.send_json({"error":"Owner key required"}, HTTPStatus.FORBIDDEN)
            elif office.heartbeat():
                self.send_json({"ledger":"readable"})
            else:
                self.send_json({"error":"Existing office ledger unavailable"}, HTTPStatus.SERVICE_UNAVAILABLE)
            return
        if path == "/api/health":
            self.send_json(local_health())
            return
        if path == "/api/activity":
            self.send_json({"events": recent_activity()})
            return
        if path == "/api/desktop/visible-apps":
            self.send_json(visible_desktop_apps())
            return
        if path == "/api/incidents":
            self.send_json({"incidents": read_incidents()[:20]})
            return
        if path == "/api/briefing":
            self.send_json(decision_briefing())
            return
        if path == "/api/integrations":
            self.send_json({"services": integration_catalog(), "requests": read_connection_requests()})
            return
        if path == "/api/office/availability":
            import urllib.request
            try:
                with urllib.request.urlopen("http://127.0.0.1:11434/api/tags",timeout=2) as reply:
                    ready=any(x.get("name")==MODEL for x in json.load(reply)["models"])
            except (OSError,ValueError,KeyError): ready=False
            self.send_json({"model":MODEL,"ready":ready,"generation":LOCAL_PROBE.last(),"services":[{"name":s["name"],"status":s["status"]} for s in integration_catalog()]})
            return
        return super().do_GET()

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        try:
            if path in ("/api/agents/v1/decision","/api/agents/v1/execution","/api/agents/v1/tool","/api/agents/v1/notebook"):
                self.agent_endpoint("agent-"+path.rsplit("/",1)[1])
                return
            if path == '/api/voice-session/stop':
                payload = self.read_json()
                voice_confirmations.cancel(str(payload.get('session', '')))
                local_runtime.forget(str(payload.get('session', '')))
                self.send_json({'stopped': True})
                return
            if path == "/api/office":
                if self.headers.get("Origin") != f"http://127.0.0.1:{self.server.server_port}" or not secrets.compare_digest(self.headers.get("X-Office-Owner",""), OFFICE_KEY):
                    self.send_json({"error":"Local owner key required"}, HTTPStatus.FORBIDDEN)
                    return
                payload=self.read_json()
                if payload.get("action") == "model-probe":
                    self.send_json(LOCAL_PROBE.run())
                elif payload.get("action") in ("ai-design","ai-qa"):
                    import office_ai
                    self.send_json(office_ai.start(payload))
                else: self.send_json(office.desk(payload))
                return
            if path == "/api/command":
                payload = self.read_json()
                text = str(payload.get("text", "")).strip()
                if not text:
                    raise ValueError("Enter a request first.")
                advice = local_runtime.answer(text, str(payload.get('session', '')))
                record_event("advisory", f"Created {advice['mode']} recommendation", "awaiting review" if advice["requires_confirmation"] else "ready")
                self.send_json({"heard": text, "advice": advice})
                return

            if path == "/api/speak":
                payload = self.read_json()
                text = str(payload.get("text", "")).strip()
                if not text:
                    raise ValueError("There is nothing to speak.")
                audio_url = local_speak(text)
                record_event("voice output", "Generated local OmniVoice response")
                self.send_json({"audio_url": audio_url})
                return

            if path == "/api/voice-turn":
                started = time.monotonic()
                size = int(self.headers.get("Content-Length", "0"))
                if not size or size > MAX_AUDIO_BYTES:
                    raise ValueError("Voice recording is missing or too large.")
                with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp:
                    temp.write(self.rfile.read(size))
                    audio_path = Path(temp.name)
                try:
                    heard = local_transcribe(audio_path, self.headers.get('X-Speech-Language', 'auto'))
                finally:
                    audio_path.unlink(missing_ok=True)
                if not heard:
                    raise ValueError("I could not transcribe that recording. Please try again.")
                transcribed = time.monotonic()
                advice = voice_confirmations.answer(heard, self.headers.get('X-Voice-Session', ''), self.headers.get('X-Pending-Confirmation', ''))
                reasoned = time.monotonic()
                spoken = advice["summary"]
                audio_url = local_speak(spoken)
                if advice.get('pending_confirmation'):
                    remaining = voice_confirmations.remaining(self.headers.get('X-Voice-Session',''), advice['pending_confirmation'])
                    advice['confirmation_expires_in_seconds'] = remaining
                    advice['actions'] = [f'Say yes or no on the next turn. {remaining} seconds remain at response creation. Manual correction remains available.']
                record_event("voice turn", f"Created {advice['mode']} recommendation", "awaiting review" if advice["requires_confirmation"] else "ready")
                finished = time.monotonic()
                self.send_json({"heard": heard, "advice": advice, "audio_url": audio_url, 'timings_seconds': {'transcription':transcribed-started, 'reasoning':reasoned-transcribed, 'speech':finished-reasoned, 'total':finished-started}})
                return

            if path == "/api/desktop/open":
                payload = self.read_json()
                target = str(payload.get("target", ""))
                folder = DESKTOP_TARGETS.get(target)
                if folder is None or not folder.is_dir():
                    raise ValueError("That desktop target is not available.")
                # This is allowlisted and only runs after a user clicked a visible UI control.
                subprocess.run(["open", str(folder)], check=True, timeout=10)
                record_event("desktop", f"Opened allowlisted folder: {folder.name}", "completed")
                self.send_json({"opened": str(folder), "message": f"Opened {folder.name} in Finder."})
                return

            if path == "/api/incidents":
                self.send_json({"incident": create_incident(self.read_json())}, HTTPStatus.CREATED)
                return

            if path == "/api/integrations/request":
                payload = self.read_json()
                self.send_json({"request": request_connection(str(payload.get("service", "")))}, HTTPStatus.CREATED)
                return

            self.send_error(HTTPStatus.NOT_FOUND)
        except (ValueError, json.JSONDecodeError) as error:
            self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)
        except subprocess.TimeoutExpired:
            self.send_json({"error": "OmniVoice timed out. The local model may still be loading."}, HTTPStatus.GATEWAY_TIMEOUT)
        except Exception as error:  # Keep local errors visible without a traceback in the UI.
            self.send_json({"error": str(error)}, HTTPStatus.INTERNAL_SERVER_ERROR)


# Identify the Office implementation at process start, including the browser
# assets. Enumerate shipped code, never runtime/knowledge or operational data.
WEB_FILES = frozenset(url[1:] for url in CommandCenterHandler.STATIC_WEB if url != "/")
BUILD_FILES = tuple(sorted(WEB_FILES | {
    "server.py","office.py","agent_access.py","seat_profiles.py","profile_work.py","department_work.py","department_control.py",
    "seat_retirement.py","seat_retirement_preview.py",
    "work_schedule.py",
    "seat_runner.py","work_execution.py","roadmap_work.py","council.py","seat_connectors.py",
    "context_choice.py","office_ai.py","model_runtime.py","work_model_probe.py","local_answers.py",
    "speech_worker.py","qa_comparison.py","offline.sb","matched_trials.py","assignment_notes.py","work_timeline.py",
    "task_routing.py","startup_diagnostics.py",
    "request_replay.py",
    "omniroute_bridge.py","omniroute_preview.py","omniroute_keychain.py",
    "runner_preview.py","omni_task_runner.py","subscription_transport.py","billing_proof.py","creator_studio.py","approve_runner_dispatch.py","owner_task.py",
}))


def build_identity(root, web=None):
    fingerprint = hashlib.sha256()
    for name in BUILD_FILES:
        fingerprint.update(name.encode()+b"\x00")
        body = web[name] if web is not None and name in web else (root/name).read_bytes()
        fingerprint.update(hashlib.sha256(body).digest())
    return fingerprint.hexdigest()[:12]


def capture_static_web(root):
    assets = {}
    for name in sorted(WEB_FILES):
        path = root / name
        if not path.is_file() or path.resolve() != path:
            raise RuntimeError(f"Missing or redirected Office web asset: {name}")
        assets[name] = path.read_bytes()
    return MappingProxyType(assets)


# Use the same byte strings for hashing and serving. Changes on disk apply
# only to a new process; generated audio keeps its existing runtime path.
STARTUP_WEB = capture_static_web(ROOT)
BUILD_ID = build_identity(ROOT, STARTUP_WEB)

if __name__ == "__main__":
    ensure_runtime()
    port = int(os.environ.get("PORT", "8766"))
    server = ThreadingHTTPServer(("127.0.0.1", port), CommandCenterHandler)
    if __import__("sys").stdout.isatty():
        print("Private office unlock key for this launch:", OFFICE_KEY, flush=True)
    print(f"Amo Command Center listening at http://127.0.0.1:{port}")
    server.serve_forever()
