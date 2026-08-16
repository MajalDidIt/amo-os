"""Beginner-readable CLI for the minimum local Amo OS runtime."""

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Sequence

from .foundation import Foundation, FoundationError
from .registry import RegistryError, RegistryReader
from .runtime import IMPLEMENTATIONS, Runtime, SkillRunFailed


@dataclass(frozen=True)
class DoctorResult:
    """Structured result for CLI output and deterministic tests."""

    lines: List[str]
    errors: List[str]

    @property
    def ok(self) -> bool:
        return not self.errors


def doctor(foundation: Foundation) -> DoctorResult:
    """Run a real lightweight health check; never hardcode success."""

    errors: List[str] = []
    checks = {
        "Foundation": "FAIL",
        "Current State": "FAIL",
        "Active Projects": "FAIL",
        "Agent Registry": "FAIL",
        "Skill Registry": "FAIL",
        "Implemented Skill Specifications": "FAIL",
        "Canonical Path Boundary": "FAIL",
    }

    try:
        validation = foundation.validate()
        if validation.ok:
            checks["Foundation"] = (
                f"OK ({validation.required_count} required; "
                f"{validation.deferred_count} deferred)"
            )
        else:
            errors.extend(validation.errors)
    except FoundationError as exc:
        errors.append(str(exc))
        validation = None

    for label, alias in (
        ("Current State", "current-state"),
        ("Active Projects", "active-projects"),
        ("Agent Registry", "agent-registry"),
        ("Skill Registry", "skill-registry"),
    ):
        try:
            foundation.read_markdown(alias)
            checks[label] = "OK"
        except FoundationError as exc:
            errors.append(str(exc))

    try:
        registries = RegistryReader(foundation)
        for skill_name in IMPLEMENTATIONS:
            implemented = registries.skill(skill_name)
            if implemented.status != "Implemented":
                errors.append(
                    f"Mapped Skill is not Implemented in the Registry: {skill_name}"
                )
            registries.validate_specification(implemented)
        if not errors:
            checks["Implemented Skill Specifications"] = (
                f"OK ({len(IMPLEMENTATIONS)})"
            )
    except (FoundationError, RegistryError) as exc:
        errors.append(str(exc))

    try:
        foundation.resolve_canonical_path("CURRENT_STATE.md")
        try:
            foundation.resolve_canonical_path("archive/CURRENT_STATE.md")
        except FoundationError:
            checks["Canonical Path Boundary"] = "OK"
        else:
            errors.append("Archive path was accepted as canonical.")
    except FoundationError as exc:
        errors.append(str(exc))

    lines = ["Amo OS Doctor", ""]
    lines.extend(f"{label}: {value}" for label, value in checks.items())
    lines.extend(
        [
            f"Implemented Skills: {len(IMPLEMENTATIONS)}",
            "Runtime Mode: Local / Manual / Restricted",
            "External Connections: None",
            "Automation: None",
            "Persistent Memory: None",
            "",
            f"Result: {'PASS' if not errors else 'FAIL'}",
        ]
    )
    return DoctorResult(lines=lines, errors=errors)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python3 -m amo_os",
        description="Minimum local Amo OS runtime",
    )
    parser.add_argument(
        "--root",
        type=Path,
        help="Explicit canonical Foundation repository root",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("doctor", help="Validate local Foundation health")
    skill = subparsers.add_parser("skill", help="Invoke one mapped Skill manually")
    skill.add_argument("skill_name", help="Registered Skill name")
    skill.add_argument(
        "--context-file",
        type=Path,
        help=(
            "Optional explicit JSON work context for session-end-handoff; "
            "copied into ignored generated session evidence"
        ),
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the local CLI and return an honest process status."""

    args = _parser().parse_args(argv)
    try:
        foundation = Foundation(args.root)
        if args.command == "doctor":
            result = doctor(foundation)
            print("\n".join(result.lines))
            if result.errors:
                print("\nProblems:")
                for error in result.errors:
                    print(f"- {error}")
            return 0 if result.ok else 1

        runtime = Runtime(foundation)
        try:
            result = runtime.run_skill(
                args.skill_name,
                context_file=args.context_file,
            )
        except SkillRunFailed as exc:
            print(f"Skill: {args.skill_name}")
            print("Result: FAIL")
            print(f"Error: {exc}")
            if exc.record_path is None:
                print("Run record: Not written because the evidence directory is unavailable")
            else:
                print(f"Run record: {exc.record_path}")
            return 1

        print(result.output, end="")
        print(f"\nRun ID: {result.run_id}")
        if result.session_id:
            print(f"Session ID: {result.session_id}")
        if result.related_start_brief_run_id:
            print(
                "Related start-brief run: "
                f"{result.related_start_brief_run_id}"
            )
        print(f"Run record: {result.record_path}")
        print(f"Output SHA-256: {result.output_sha256}")
        print("Result: PASS")
        return 0
    except (FoundationError, RegistryError) as exc:
        print("Amo OS runtime could not start.")
        print(f"Error: {exc}")
        print("Result: FAIL")
        return 1
