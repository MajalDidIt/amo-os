"""Manual, local, explicitly mapped Skill execution."""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, Optional
import uuid

from .foundation import Foundation
from .registry import RegistryError, RegistryReader
from .skills import SkillOutput, prepare_session_start_brief


SkillImplementation = Callable[[Foundation, Optional[datetime]], SkillOutput]

IMPLEMENTATIONS: Dict[str, SkillImplementation] = {
    "prepare-session-start-brief": prepare_session_start_brief,
}


class SkillRunFailed(RuntimeError):
    """Raised after an honest failure record has been written."""

    def __init__(self, message: str, record_path: Optional[Path]) -> None:
        super().__init__(message)
        self.record_path = record_path


@dataclass(frozen=True)
class SkillRunResult:
    """Successful manual Skill invocation."""

    run_id: str
    output: str
    output_path: Path
    record_path: Path
    output_sha256: str


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Runtime:
    """Restricted local runtime with no autonomous trigger or dynamic loading."""

    def __init__(
        self,
        foundation: Foundation,
        implementations: Optional[Dict[str, SkillImplementation]] = None,
        runs_root: Optional[Path] = None,
        clock: Callable[[], datetime] = _utc_now,
        id_factory: Callable[[], str] = lambda: uuid.uuid4().hex[:8],
    ) -> None:
        self.foundation = foundation
        self.implementations = dict(
            IMPLEMENTATIONS if implementations is None else implementations
        )
        self.runs_root = Path(
            runs_root or (foundation.root / ".amo-os" / "runs")
        ).resolve()
        self.clock = clock
        self.id_factory = id_factory

    def run_skill(self, skill_name: str) -> SkillRunResult:
        """Run one explicitly mapped Skill and preserve a structured record."""

        timestamp = self.clock().astimezone(timezone.utc)
        timestamp_text = timestamp.isoformat().replace("+00:00", "Z")
        entry = None
        specification_path = "Unverified"
        input_sources = []
        error_summary = None

        try:
            registry = RegistryReader(self.foundation)
            entry = registry.skill(skill_name)
            specification_path = registry.validate_specification(entry)
            implementation = self.implementations.get(entry.name)
            if implementation is None:
                raise RegistryError(
                    f"Skill has no explicit implementation mapping: {entry.name}"
                )
        except Exception as exc:
            error_summary = str(exc)
            implementation = None

        skill_id = entry.identifier if entry else "UNVERIFIED"
        safe_id = skill_id.replace("/", "-")
        run_id = (
            f"RUN-{safe_id}-{timestamp.strftime('%Y%m%dT%H%M%SZ')}-"
            f"{self.id_factory()}"
        )
        run_directory = self.runs_root / run_id
        try:
            run_directory.mkdir(parents=True, exist_ok=False)
        except OSError as exc:
            reason = exc.strerror or str(exc)
            raise SkillRunFailed(
                f"Cannot create local run evidence under {self.runs_root}: {reason}",
                None,
            ) from exc
        output_path = run_directory / "output.md"
        record_path = run_directory / "run.json"

        record = {
            "run_id": run_id,
            "timestamp": timestamp_text,
            "skill_id": skill_id,
            "skill_name": skill_name,
            "skill_status_at_invocation": (
                entry.status if entry else "Unverified"
            ),
            "specification_path": specification_path,
            "input_source_paths": input_sources,
            "success": False,
            "output_location": None,
            "output_sha256": None,
            "error_summary": error_summary,
            "runtime_mode": "Local / Manual / Restricted",
            "external_connections": "None",
        }

        if implementation is None:
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            raise SkillRunFailed(error_summary or "Skill execution refused.", record_path)

        try:
            result = implementation(self.foundation, timestamp)
            input_sources = list(result.input_sources)
            output_path.write_text(result.text, encoding="utf-8")
            output_hash = hashlib.sha256(
                result.text.encode("utf-8")
            ).hexdigest()
            record.update(
                {
                    "input_source_paths": input_sources,
                    "success": True,
                    "output_location": str(
                        output_path.relative_to(self.foundation.root)
                        if self.foundation.root in output_path.parents
                        else output_path
                    ),
                    "output_sha256": output_hash,
                    "error_summary": None,
                }
            )
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            return SkillRunResult(
                run_id=run_id,
                output=result.text,
                output_path=output_path,
                record_path=record_path,
                output_sha256=output_hash,
            )
        except Exception as exc:
            record["input_source_paths"] = input_sources
            record["error_summary"] = str(exc)
            record_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            raise SkillRunFailed(str(exc), record_path) from exc
