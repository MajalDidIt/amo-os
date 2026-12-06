"""Read-only local dependency readiness checks."""
import os
import re
import sqlite3


def _row(identity, name, state, detail):
    return dict(id=identity, name=name, state=state, detail=detail)


def _ledger(path):
    if not path.is_file():
        return _row("ledger", "Office ledger", "not-initialized",
                    "No ledger exists yet. The local office can create one when you first use it; this is not a backup.")
    try:
        with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True, timeout=1) as conn:
            conn.execute("PRAGMA query_only=ON")
            conn.execute("SELECT name FROM sqlite_master LIMIT 1").fetchone()
    except (OSError, sqlite3.Error):
        return _row("ledger", "Office ledger", "attention",
                    "The existing ledger could not be read. Preserve it; do not overwrite or restore over it.")
    return _row("ledger", "Office ledger", "readable",
                "The local ledger can be read. This is not an integrity audit or a restore test.")


def _weight(path):
    try:
        return path.is_file() and path.stat().st_size > 0
    except OSError:
        return False


def _voice_packages(python):
    if not python.is_file() or not os.access(python, os.X_OK):
        return False
    for site in (python.parent.parent / "lib").glob("python*/site-packages"):
        if all((site / module).is_dir() or (site / (module + ".py")).is_file()
               for module in ("torch", "soundfile", "omnivoice")):
            return True
    return False


def inspect(*, ledger, model, list_models, whisper_package, whisper_cache,
            whisper_name, voice_python, voice_dir):
    ledger_status = _ledger(ledger)
    try:
        available = list_models()
        if not isinstance(available, list) or not all(isinstance(item, str) for item in available):
            raise ValueError("Invalid local model list")
        model_status = _row("local-model", "Local model", "listed" if model in available else "missing",
                            (model + " is listed by local Ollama; this is not a generation test.") if model in available else
                            (model + " is not listed by local Ollama. Manual work remains available."))
    except (OSError, ValueError, TypeError):
        model_status = _row("local-model", "Local model", "unavailable",
                            "Local Ollama did not provide a usable model list. Manual work remains available.")
    cached = (_weight(whisper_cache / "model.bin") and _weight(whisper_cache / "config.json")) or any(
        _weight(snapshot / "model.bin") and _weight(snapshot / "config.json")
        for snapshot in (whisper_cache / "snapshots").glob("*") if snapshot.is_dir())
    display_name = whisper_name if re.fullmatch(r"[A-Za-z0-9._-]{1,30}", whisper_name) else "selected model"
    input_status = _row("speech-input", "Speech input", "files-present" if whisper_package and cached else "missing",
                        ("faster-whisper " + display_name + " files are present; this is not a microphone test.")
                        if whisper_package and cached else "The selected local speech package or weights are missing; typed work remains available.")
    voice = _voice_packages(voice_python) and all(_weight(voice_dir / part)
                for part in ("model.safetensors", "audio_tokenizer/model.safetensors"))
    output_status = _row("speech-output", "Speech output", "files-present" if voice else "missing",
                         "OmniVoice Python, package entrypoints and weights are present; this is not a generation or playback test." if voice else
                         "The local speech Python, package entrypoints or weights are missing; text responses remain available.")
    return dict(manual_office_available=ledger_status["state"] != "attention", read_only=True,
                checks=[ledger_status, model_status, input_status, output_status])
