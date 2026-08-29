"""Static and behavioral Phase 5A safety tests."""

import ast
from datetime import datetime, timezone
import hashlib
from pathlib import Path
import tempfile
import unittest

from amo_os.foundation import Foundation
from amo_os.runtime import AGENT_IMPLEMENTATIONS, IMPLEMENTATIONS, Runtime

from tests.support import build_foundation


BANNED_IMPORTS = {
    "http",
    "imaplib",
    "requests",
    "smtplib",
    "socket",
    "sqlite3",
    "subprocess",
    "urllib",
}
BANNED_CALLS = {"eval", "exec", "compile", "__import__"}
BANNED_ATTRIBUTES = {"popen", "system"}


class SafetyTests(unittest.TestCase):
    def test_runtime_has_no_network_database_shell_or_dynamic_execution(self) -> None:
        package_root = Path(__file__).resolve().parents[1] / "amo_os"
        for path in package_root.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        if alias.name.split(".")[0] == "urllib":
                            self.assertIn(path.name, {"local.py", "ollama.py"})
                        else:
                            self.assertNotIn(alias.name.split(".")[0], BANNED_IMPORTS)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    if node.module.split(".")[0] == "urllib":
                        self.assertIn(path.name, {"local.py", "ollama.py"})
                    else:
                        self.assertNotIn(node.module.split(".")[0], BANNED_IMPORTS)
                elif isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        self.assertNotIn(node.func.id, BANNED_CALLS)
                    elif isinstance(node.func, ast.Attribute):
                        self.assertNotIn(node.func.attr, BANNED_ATTRIBUTES)

    def test_only_five_skills_and_two_agents_are_executable(self) -> None:
        self.assertEqual(
            set(IMPLEMENTATIONS),
            {
                "prepare-session-start-brief",
                "session-end-handoff",
                "manage-task-lifecycle",
                "promote-chat-decisions-to-source-of-truth",
                "audit-completion-claim",
            },
        )
        self.assertEqual(
            set(AGENT_IMPLEMENTATIONS),
            {"Chief Executive Agent", "Internal Systems Auditor"},
        )

    def test_skill_run_does_not_modify_canonical_sources(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            root = build_foundation(temp)
            foundation = Foundation(root)
            paths = sorted(
                foundation.resolve_canonical_path(path)
                for path in foundation.manifest_entries()
            )
            before = {
                path: hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths
            }

            runtime = Runtime(
                foundation,
                clock=lambda: datetime(
                    2026,
                    8,
                    7,
                    12,
                    0,
                    tzinfo=timezone.utc,
                ),
                id_factory=lambda: "safety01",
            )
            runtime.run_skill("prepare-session-start-brief")

            after = {
                path: hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths
            }
            self.assertEqual(before, after)
            self.assertTrue((root / ".amo-os" / "runs").is_dir())

    def test_generated_runtime_data_is_gitignored(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        gitignore = (repository_root / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".amo-os/", gitignore)

    def test_agent_has_no_background_or_scheduler_mechanism(self) -> None:
        agent_root = Path(__file__).resolve().parents[1] / "amo_os" / "agents"
        source = "\n".join(path.read_text(encoding="utf-8") for path in agent_root.glob("*.py"))
        for forbidden in ("threading", "asyncio", "schedule", "multiprocessing", "subprocess"):
            self.assertNotIn(forbidden, source)

    def test_llm_network_boundary_is_single_local_loopback_provider(self) -> None:
        root = Path(__file__).resolve().parents[1] / "amo_os" / "llm"
        local = (root / "providers" / "local.py").read_text(encoding="utf-8")
        ollama = (root / "providers" / "ollama.py").read_text(encoding="utf-8")
        self.assertIn("127.0.0.1", local)
        self.assertIn("localhost", local)
        self.assertIn("127.0.0.1", ollama)
        self.assertIn("localhost", ollama)
        self.assertNotIn("https://", local)
        self.assertNotIn("https://", ollama)
        for path in root.rglob("*.py"):
            if path.name not in {"local.py", "ollama.py"}:
                self.assertNotIn("urllib", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
