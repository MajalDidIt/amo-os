import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from office import desk


GRAPH = {"nodes":[
    {"id":"a","label":"TaskLifecycle","source_file":"amo_os/skills/manage_task_lifecycle.py"},
    {"id":"b","label":"Registry","source_file":"amo_os/registry.py"},
    {"id":"p","label":"Unapproved","source_file":"private/notes.md"},
],"links":[
    {"source":"a","target":"b","relation":"uses","confidence":"EXTRACTED","source_location":"L12"},
    {"source":"a","target":"p","relation":"references","confidence":"INFERRED","source_location":"L19"},
]}


class ConnectorTests(unittest.TestCase):
    def setUp(self):
        state=self.enterContext(tempfile.TemporaryDirectory())
        root=Path(state).resolve()
        self.path=root/"ledger"
        self.graph=root/"graph.json"
        self.graph.write_text(json.dumps(GRAPH))
        self.enterContext(patch("seat_connectors.GRAPH_FILE",self.graph))
        self.seat="research/worker-1"
        self.key=self.owner("agent-issue",seat_id=self.seat)["token"]
        self.job=self.owner("work-start",template="research-source",worker_seat=1,qa_seat=3,
                  brief="Look up the approved project map.",source={"subject":"Task evidence",
                  "source_title":"Office note","source_date":"2026-03-01","source_text":"Use metadata only."})

    def owner(self,action,**kw):
        return desk(dict(action=action,**kw),self.path)

    def agent(self,action,**kw):
        return desk(dict(action=action,**kw),self.path,agent_token=self.key)

    def probe(self):
        return self.owner("connector-probe",seat_id=self.seat,tool="graphify.relationships")

    def grant(self,enabled=True):
        return self.owner("connector-grant",seat_id=self.seat,tool="graphify.relationships",enabled=enabled)

    def claim(self,revision=0):
        return self.agent("agent-execution",id=self.job["id"],revision=revision,operation="claim")

    def query(self,lease,**kw):
        return self.agent("agent-tool",id=self.job["id"],revision=lease["revision"],claim=lease["claim"],
                          tool="graphify.relationships",**({"topic":"task-lifecycle"}|kw))

    def test_owner_probe_does_not_grant_and_filtered_worker_read_is_audited(self):
        before=self.graph.read_bytes()
        with self.assertRaises(ValueError):
            self.grant()
        self.assertEqual(self.probe()["status"],"verified")
        lease=self.claim()
        with self.assertRaises(PermissionError):
            self.query(lease)
        self.grant()
        result=self.query(lease)
        self.assertEqual(result["snapshot"],hashlib.sha256(before).hexdigest())
        self.assertEqual(result["links"],[{"from_module":"amo_os/skills/manage_task_lifecycle.py",
            "to_module":"amo_os/registry.py","relation":"uses","confidence":"EXTRACTED","location":"L12"}])
        self.assertNotIn("private",json.dumps(result))
        self.assertEqual(self.graph.read_bytes(),before)
        stored=self.owner("list")["runs"][0]
        self.assertEqual(stored["execution"]["tool_receipts"][0]["snapshot"],result["snapshot"])
        self.assertNotIn(lease["claim"],json.dumps(stored))

    def test_revocation_invalidates_reads_and_submission_using_the_revoked_grant(self):
        self.probe()
        self.grant()
        lease=self.claim()
        self.query(lease)
        self.grant(False)
        with self.assertRaises(PermissionError):
            self.query(lease)
        self.grant()
        with self.assertRaises(PermissionError):
            self.agent("agent-decision",id=self.job["id"],revision=lease["revision"],claim=lease["claim"],
                 decision="advance",note="Draft includes graph evidence.",artifact=dict(source_title="Office note",
                 source_date="2026-03-01",excerpt="Use metadata only.",claim="Metadata only.",limitation="No content."))

    def test_changes_require_reverification_and_explicit_regrant(self):
        before=self.probe()["snapshot"]
        self.grant()
        lease=self.claim()
        self.graph.write_text(json.dumps(GRAPH,indent=2))
        with self.assertRaisesRegex(ValueError,"snapshot changed"):
            self.query(lease)
        self.assertNotEqual(self.probe()["snapshot"],before)
        with self.assertRaises(PermissionError):
            self.query(lease)
        self.grant()
        self.assertEqual(self.query(lease)["topic"],"task-lifecycle")

    def test_fixed_topic_rejects_paths_and_lease_has_a_call_ceiling(self):
        self.probe()
        self.grant()
        lease=self.claim()
        with self.assertRaises(ValueError):
            self.query(lease,topic="User-controlled path")
        with self.assertRaises(ValueError):
            self.query(lease,path="/not/a/graph")
        for _ in range(3):
            self.query(lease)
        with self.assertRaisesRegex(ValueError,"Tool call limit"):
            self.query(lease)
        self.owner("stop",id=self.job["id"])
        with self.assertRaises(PermissionError):
            self.query(lease)

    def run_with_choice(self, model):
        from seat_runner import run_claimed
        def route(action, data=None):
            return self.agent("agent-"+action, **(data or {}))
        return run_claimed(route,model,self.job["id"],choose_context=True)

    def test_local_selector_has_one_bounded_read_and_does_not_increase_budget(self):
        self.probe()
        self.grant()
        limits = []
        def model(messages,schema,budget,probe):
            self.assertTrue(probe())
            limits.append(budget["output_tokens"])
            packet=json.loads(messages[-1]["content"])
            if len(limits)==1:
                self.assertNotIn("source",packet)
                self.assertIn("task-lifecycle",schema["properties"]["selection"]["enum"])
                return '{"selection":"task-lifecycle"}',9,123
            self.assertEqual(len(packet["verified_snapshot_relationships"]["links"]),1)
            return '{"excerpt":"Use metadata only.","claim":"The note calls for metadata.","limitation":"No broad graph access."}',42,312

        _,receipt=self.run_with_choice(model)
        self.assertEqual(receipt["status"],"Observer")
        self.assertEqual(limits,[64,1984])
        report=self.owner("list")["runs"][0]["execution"]
        self.assertEqual(report["reported_output_tokens"],51)
        self.assertEqual(report["reported_input_tokens"],435)
        self.assertEqual(report["context_choice"],{"selection":"task-lifecycle","output_tokens":9})
        self.assertEqual([x["topic"] for x in report["tool_receipts"]],["task-lifecycle"])

    def test_opt_in_without_an_owner_grant_uses_one_draft_call_only(self):
        self.probe()
        seen=[]
        def model(messages,schema,limits,probe):
            seen.append(limits["output_tokens"])
            self.assertNotIn("verified_snapshot_relationships",json.loads(messages[-1]["content"]))
            return '{"excerpt":"Use metadata only.","claim":"Use metadata.","limitation":"No graph used."}',25
        _,receipt=self.run_with_choice(model)
        self.assertEqual(receipt["status"],"Observer")
        self.assertEqual(seen,[2048])
        self.assertEqual(receipt["execution"]["context_choice"]["selection"],"not-available")
        self.assertNotIn("tool_receipts",receipt["execution"])

    def test_proposed_route_not_in_claim_menu_is_not_run(self):
        self.probe()
        self.grant()
        calls=[]
        def model(*args):
            calls.append(1)
            return '{"selection":"another-service"}',6
        with self.assertRaises(ValueError):
            self.run_with_choice(model)
        run=self.owner("list")["runs"][0]
        self.assertEqual(calls,[1])
        self.assertEqual(run["status"],"Worker")
        self.assertEqual(run["execution"]["failure"],"malformed")
        self.assertNotIn("tool_receipts",run["execution"])

    def test_context_claim_cannot_acquire_new_tool_scope_mid_run(self):
        self.probe()
        lease=self.agent("agent-execution",id=self.job["id"],revision=0,operation="claim",choose_context=True)
        self.assertEqual(lease["context_topics"],[])
        self.grant()
        with self.assertRaises(PermissionError):
            self.query(lease)

    def test_context_claim_allows_at_most_one_scoped_graph_read(self):
        self.probe()
        self.grant()
        lease=self.agent("agent-execution",id=self.job["id"],revision=0,operation="claim",choose_context=True)
        self.assertEqual(self.query(lease)["topic"],"task-lifecycle")
        with self.assertRaisesRegex(ValueError,"limit"):
            self.query(lease,topic="foundation")

    def test_selector_can_decline_the_tool(self):
        self.probe()
        self.grant()
        def model(messages,schema,limits,probe):
            if limits["output_tokens"]==64:
                return '{"selection":"none"}',5
            packet=json.loads(messages[-1]["content"])
            self.assertNotIn("verified_snapshot_relationships",packet)
            return '{"excerpt":"Use metadata only.","claim":"Use metadata.","limitation":"No graph used."}',25,300
        _,receipt=self.run_with_choice(model)
        self.assertEqual(receipt["execution"]["context_choice"]["selection"],"none")
        self.assertEqual(receipt["execution"]["reported_output_tokens"],30)
        self.assertIsNone(receipt["execution"]["reported_input_tokens"])
        self.assertNotIn("tool_receipts",receipt["execution"])
