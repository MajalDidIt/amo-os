"""Verify section and role visibility in the normal inbox without issuing keys."""
from contextlib import closing
import json
import sqlite3
import unittest

import agent_access
from office import DEPARTMENTS


class DepartmentScaleTests(unittest.TestCase):
    def test_every_registered_seat_gets_exactly_its_expected_inbox(self):
        labels = [*DEPARTMENTS, *(f"Scale Test {i:03d}" for i in range(19, 101))]
        self.assertEqual(len(labels), 100)
        directory = agent_access.directory(labels)
        existing = agent_access.directory(DEPARTMENTS)
        self.assertEqual({key: directory[key] for key in existing}, existing)
        self.assertEqual(len(directory), 1201)

        # Key the expectations by the directory's public role fields, independent
        # of its eligibility predicate or slug-making rules.
        expected = {(seat["section"], seat["role"], seat["number"]): []
                    for seat in directory.values()}
        self.assertEqual(len(expected), 1201)
        archive = []

        def place(label, stage, audience=(), **extra):
            run = {"id": f"case-{len(archive)}", "section": label, "status": stage,
                   "brief": "Synthetic role-scoping case", "seat": 10, "workflow": 2, **extra}
            archive.append((run["id"], json.dumps(run)))
            for principal in audience:
                expected[principal].append(run["id"])

        for index, label in enumerate(labels):
            neighbor = labels[(index + 1) % len(labels)]
            place(label, "Worker", [(label, "Worker", 10)])
            place(label, "Observer", [(label, "Observer", None)])
            place(label, "Section CEO", [(label, "Section CEO", None)])
            place(label, "Independent QA", [("QA", "Worker", 3)],
                  workflow=3, qa_seat=3, profile_facts={}, profile_versions=[], profile_reviews=[])
            place(label, "Consultant Room", [(label, "Section CEO", None),
                                             (neighbor, "Section CEO", None)],
                  council_plan={"departments": [label, neighbor]})
            place(label, "Head-Chef Engine", [(None, "Head-Chef Engine", None)])
            for hidden in ("Waiting for prerequisites", "Owner review", "Stopped", "Closed"):
                place(label, hidden)

        with closing(sqlite3.connect(":memory:")) as conn:
            conn.execute("CREATE TABLE runs(id TEXT PRIMARY KEY, doc TEXT NOT NULL)")
            conn.executemany("INSERT INTO runs(id,doc) VALUES (?,?)", archive)
            for identity, seat in directory.items():
                with self.subTest(identity=identity):
                    principal = seat["section"], seat["role"], seat["number"]
                    result = agent_access.inbox(conn, seat)
                    self.assertEqual(result["seat"]["id"], identity)
                    self.assertEqual([row["id"] for row in result["assignments"]], expected[principal])
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM runs").fetchone()[0], 1000)
            self.assertEqual(conn.execute("SELECT name FROM sqlite_master WHERE name='agent_keys'").fetchall(), [])
