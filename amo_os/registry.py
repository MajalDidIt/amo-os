"""Minimal structured readers for the Agent and Skill Registries."""

from dataclasses import dataclass
from typing import Dict, Iterable, List

from .foundation import Foundation, FoundationError


class RegistryError(RuntimeError):
    """Base error for invalid or unknown Registry records."""


class UnknownSkill(RegistryError):
    """Raised when a requested Skill is not registered."""


class UnknownAgent(RegistryError):
    """Raised when a requested Agent is not registered."""


class InvalidSpecification(RegistryError):
    """Raised when a detailed specification does not resolve safely."""


@dataclass(frozen=True)
class RegistryEntry:
    """The Registry fields needed by the minimum runtime."""

    identifier: str
    name: str
    status: str
    specification_condition: str
    specification_path: str


def _clean_cell(value: str) -> str:
    return value.strip().strip("`").strip()


def _table_rows(markdown: str, prefix: str) -> Iterable[List[str]]:
    for line in markdown.splitlines():
        if not line.startswith("|"):
            continue
        cells = [_clean_cell(cell) for cell in line.strip().strip("|").split("|")]
        if cells and cells[0].startswith(prefix):
            yield cells


class RegistryReader:
    """Read the two canonical registries with no dynamic code loading."""

    def __init__(self, foundation: Foundation) -> None:
        self.foundation = foundation
        self._skills = self._parse_skills()
        self._agents = self._parse_agents()

    def _parse_skills(self) -> Dict[str, RegistryEntry]:
        document = self.foundation.read_markdown("skill-registry")
        entries: Dict[str, RegistryEntry] = {}
        for cells in _table_rows(document.content, "SKL-"):
            if len(cells) < 5:
                continue
            entry = RegistryEntry(
                identifier=cells[0],
                name=cells[1],
                status=cells[2],
                specification_condition=cells[3],
                specification_path=cells[4],
            )
            if entry.name in entries:
                raise RegistryError(f"Duplicate Skill name: {entry.name}")
            entries[entry.name] = entry
        if not entries:
            raise RegistryError("No Skill Registry entries found.")
        return entries

    def _parse_agents(self) -> Dict[str, RegistryEntry]:
        document = self.foundation.read_markdown("agent-registry")
        entries: Dict[str, RegistryEntry] = {}
        for cells in _table_rows(document.content, "AGT-"):
            if len(cells) >= 7:
                status, condition, spec_path = cells[4], cells[5], cells[6]
            elif len(cells) >= 5:
                status, condition, spec_path = cells[2], cells[3], cells[4]
            else:
                continue
            entry = RegistryEntry(
                identifier=cells[0],
                name=cells[1],
                status=status,
                specification_condition=condition,
                specification_path=spec_path,
            )
            if entry.name in entries:
                raise RegistryError(f"Duplicate Agent name: {entry.name}")
            entries[entry.name] = entry
        if not entries:
            raise RegistryError("No Agent Registry entries found.")
        return entries

    @property
    def skills(self) -> Dict[str, RegistryEntry]:
        return dict(self._skills)

    @property
    def agents(self) -> Dict[str, RegistryEntry]:
        return dict(self._agents)

    def skill(self, name: str) -> RegistryEntry:
        try:
            return self._skills[name]
        except KeyError as exc:
            raise UnknownSkill(f"Unknown Skill: {name}") from exc

    def agent(self, name: str) -> RegistryEntry:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise UnknownAgent(f"Unknown Agent: {name}") from exc

    def validate_specification(self, entry: RegistryEntry) -> str:
        """Verify a detailed specification path and identity."""

        if entry.specification_condition != "Detailed":
            raise InvalidSpecification(
                f"Skill has no detailed specification: {entry.name}"
            )
        if not entry.specification_path.endswith(".md"):
            raise InvalidSpecification(
                f"Skill specification path is invalid: {entry.name}"
            )
        try:
            document = self.foundation.read_markdown(entry.specification_path)
        except FoundationError as exc:
            raise InvalidSpecification(str(exc)) from exc
        if entry.identifier not in document.content:
            raise InvalidSpecification(
                f"Skill ID is missing from specification: {entry.name}"
            )
        return document.relative_path

    def validate_agent_specification(self, entry: RegistryEntry) -> str:
        """Verify an Agent's detailed canonical specification and identity."""

        if entry.specification_condition != "Detailed":
            raise InvalidSpecification(
                f"Agent has no detailed specification: {entry.name}"
            )
        if not entry.specification_path.endswith(".md"):
            raise InvalidSpecification(
                f"Agent specification path is invalid: {entry.name}"
            )
        try:
            document = self.foundation.read_markdown(entry.specification_path)
        except FoundationError as exc:
            raise InvalidSpecification(str(exc)) from exc
        if entry.identifier not in document.content:
            raise InvalidSpecification(
                f"Agent ID is missing from specification: {entry.name}"
            )
        return document.relative_path
