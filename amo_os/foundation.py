"""Safe, read-only access to the canonical Amo OS Foundation."""

from dataclasses import dataclass
from pathlib import Path
import re
from typing import Dict, Iterable, List, Optional


class FoundationError(RuntimeError):
    """Raised when canonical Foundation data cannot be used safely."""


class MissingRequiredDocument(FoundationError):
    """Raised when a required canonical document is missing or empty."""


class UnsafeFoundationPath(FoundationError):
    """Raised when a path could escape or bypass canonical authority."""


@dataclass(frozen=True)
class ManifestEntry:
    """One live canonical Markdown entry from the Foundation Manifest."""

    relative_path: str
    package_state: str

    @property
    def deferred(self) -> bool:
        return self.package_state == "Deferred"


@dataclass(frozen=True)
class FoundationDocument:
    """A resolved canonical Foundation document."""

    relative_path: str
    package_state: str
    content: str

    @property
    def deferred(self) -> bool:
        return self.package_state == "Deferred"


@dataclass(frozen=True)
class FoundationValidation:
    """Summary returned by a complete local Foundation validation."""

    required_count: int
    deferred_count: int
    errors: List[str]

    @property
    def ok(self) -> bool:
        return not self.errors


CANONICAL_ALIASES: Dict[str, str] = {
    "current-state": "CURRENT_STATE.md",
    "active-projects": "ACTIVE_PROJECTS.md",
    "task-register": "07-registers/TASK_REGISTER.md",
    "risk-register": "07-registers/RISK_REGISTER.md",
    "incident-register": "07-registers/INCIDENT_REGISTER.md",
    "change-register": "07-registers/CHANGE_REGISTER.md",
    "agent-registry": "07-registers/AGENT_REGISTRY.md",
    "skill-registry": "07-registers/SKILL_REGISTRY.md",
}

CRITICAL_PATHS = (
    "AGENTS.md",
    "CURRENT_STATE.md",
    "ACTIVE_PROJECTS.md",
    "FOUNDATION_MANIFEST.md",
    "07-registers/AGENT_REGISTRY.md",
    "07-registers/SKILL_REGISTRY.md",
    "10-skills/prepare-session-start-brief/SKILL_SPEC.md",
)

_MANIFEST_ROW = re.compile(
    r"^\| `(?P<path>[^`]+\.md)` \| [^|]+ \| "
    r"(?P<state>Required Canonical|Deferred) \|",
    re.MULTILINE,
)


def _is_forbidden_root(path: Path) -> bool:
    lowered = path.name.lower()
    return (
        "snapshot-" in lowered
        or "pre-canonicalization-" in lowered
        or "archive" in {part.lower() for part in path.parts}
    )


def _is_foundation_root(path: Path) -> bool:
    return (
        not _is_forbidden_root(path)
        and (path / ".git").exists()
        and all((path / marker).is_file() for marker in CRITICAL_PATHS[:4])
    )


def locate_foundation_root(start: Optional[Path] = None) -> Path:
    """Locate the live Git-controlled Foundation without sibling fallbacks."""

    candidates = [Path(start or Path.cwd()).expanduser().resolve()]
    package_location = Path(__file__).resolve()
    if package_location not in candidates:
        candidates.append(package_location)

    visited = set()
    for candidate in candidates:
        for path in (candidate, *candidate.parents):
            if path in visited:
                continue
            visited.add(path)
            if _is_foundation_root(path):
                return path

    raise FoundationError(
        "Canonical Amo OS Foundation not found. Run from the Git repository "
        "or pass its root explicitly."
    )


class Foundation:
    """Read canonical Markdown without archive or recovery-tree fallback."""

    def __init__(self, root: Optional[Path] = None) -> None:
        candidate = locate_foundation_root(root) if root is None else Path(root).expanduser().resolve()
        if not _is_foundation_root(candidate):
            raise FoundationError(
                f"Not a safe live Git-controlled Foundation root: {candidate}"
            )
        self.root = candidate
        self._manifest_entries: Optional[Dict[str, ManifestEntry]] = None

    def resolve_canonical_path(self, relative_path: str) -> Path:
        """Resolve one live relative path and reject historical authority."""

        requested = Path(relative_path)
        if requested.is_absolute() or ".." in requested.parts:
            raise UnsafeFoundationPath(f"Unsafe Foundation path: {relative_path}")
        if not requested.parts or requested.parts[0].lower() == "archive":
            raise UnsafeFoundationPath(
                f"Archive/history is not canonical authority: {relative_path}"
            )

        resolved = (self.root / requested).resolve()
        try:
            resolved.relative_to(self.root)
        except ValueError as exc:
            raise UnsafeFoundationPath(
                f"Path escapes canonical Foundation: {relative_path}"
            ) from exc
        return resolved

    def read_markdown(self, name_or_path: str) -> FoundationDocument:
        """Read one manifest-controlled Markdown document as UTF-8."""

        relative_path = CANONICAL_ALIASES.get(name_or_path, name_or_path)
        entries = self.manifest_entries()
        entry = entries.get(relative_path)
        if entry is None:
            raise FoundationError(
                f"Path is not a live canonical Manifest entry: {relative_path}"
            )

        path = self.resolve_canonical_path(relative_path)
        if not path.is_file():
            if entry.deferred:
                raise FoundationError(
                    f"Deferred placeholder is missing: {relative_path}"
                )
            raise MissingRequiredDocument(
                f"Required canonical document is missing: {relative_path}"
            )

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeError as exc:
            raise FoundationError(
                f"Canonical document is not valid UTF-8: {relative_path}"
            ) from exc

        if not entry.deferred and not content:
            raise MissingRequiredDocument(
                f"Required canonical document is empty: {relative_path}"
            )
        if entry.deferred and content:
            raise FoundationError(
                f"Deferred placeholder is unexpectedly populated: {relative_path}"
            )
        return FoundationDocument(relative_path, entry.package_state, content)

    def manifest_entries(self) -> Dict[str, ManifestEntry]:
        """Return live canonical entries, excluding archive evidence rows."""

        if self._manifest_entries is None:
            path = self.root / "FOUNDATION_MANIFEST.md"
            try:
                manifest = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                raise FoundationError(
                    "FOUNDATION_MANIFEST.md cannot be read as UTF-8."
                ) from exc

            entries: Dict[str, ManifestEntry] = {}
            for match in _MANIFEST_ROW.finditer(manifest):
                relative_path = match.group("path")
                if relative_path.startswith("archive/"):
                    continue
                entries[relative_path] = ManifestEntry(
                    relative_path=relative_path,
                    package_state=match.group("state"),
                )
            if not entries:
                raise FoundationError(
                    "No live canonical entries found in FOUNDATION_MANIFEST.md."
                )
            self._manifest_entries = entries
        return dict(self._manifest_entries)

    def validate(self) -> FoundationValidation:
        """Validate every live canonical path while accepting deferred empties."""

        errors: List[str] = []
        entries = self.manifest_entries()
        required_count = sum(not entry.deferred for entry in entries.values())
        deferred_count = sum(entry.deferred for entry in entries.values())

        for critical in CRITICAL_PATHS:
            if critical not in entries:
                errors.append(f"Critical path missing from Manifest: {critical}")

        for relative_path in sorted(entries):
            try:
                self.read_markdown(relative_path)
            except FoundationError as exc:
                errors.append(str(exc))

        return FoundationValidation(
            required_count=required_count,
            deferred_count=deferred_count,
            errors=errors,
        )

    def read_many(self, names: Iterable[str]) -> Dict[str, FoundationDocument]:
        """Read several canonical sources without changing authority rules."""

        return {name: self.read_markdown(name) for name in names}
