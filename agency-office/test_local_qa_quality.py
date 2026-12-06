"""Optional real-Ollama QA regression; run with AMO_LOCAL_QA_EVAL=1."""
import os
import tempfile
import unittest
from pathlib import Path

from office import desk
from seat_runner import json_request, run_once


@unittest.skipUnless(os.environ.get("AMO_LOCAL_QA_EVAL") == "1", "requires installed local Qwen")
class LocalQAQualityTests(unittest.TestCase):
    MODEL = "qwen3.5:4b-q4_K_M"
    BRIEF = (
        "Draft an internal coworker profile. Approved facts are Nova's name and Design specialist role. "
        "A generic role description and an internal next step are allowed as proposals. "
        "No past publications, quantified achievements, launch dates or publishing instructions are approved."
    )

    def advice(self, summary, next_step):
        with tempfile.TemporaryDirectory(prefix="amo-local-qa-quality-") as directory:
            path = Path(directory) / "ledger.sqlite"
            def owner(action, **data):
                return desk(dict(action=action, **data), path)
            def agent(key, action, **data):
                return desk(dict(action=action, **data), path, agent_token=key)
            worker = owner("agent-issue", seat_id="design/worker-1")["token"]
            observer = owner("agent-issue", seat_id="design/observer")["token"]
            qa = owner("agent-issue", seat_id="qa/worker-3")["token"]
            run = owner("profile-start", design_seat=1, qa_seat=3, name="Nova",
                        profile_role="Design specialist", brief=self.BRIEF,
                        task_level=3, data_sensitivity="internal", capability_needs=[])
            artifact = dict(name="Nova", role="Design specialist", summary=summary, next_step=next_step)
            submitted = agent(worker, "agent-decision", id=run["id"], revision=0,
                              decision="advance", note="Synthetic fixture submission.", artifact=artifact)
            agent(observer, "agent-decision", id=run["id"], revision=submitted["revision"],
                  decision="advance", note="Forward exact fixture for independent QA.",
                  artifact_version=submitted["artifact"]["version"])
            def office(route, payload=None):
                return agent(qa, "agent-" + route, **(payload or {}))
            def model(messages, schema=None):
                response = json_request("http://127.0.0.1:11434/api/chat", {
                    "model": self.MODEL, "stream": False, "think": False,
                    "options": {"num_ctx": 4096, "num_predict": 300, "temperature": 0, "seed": 7},
                    "messages": messages, **({"format":schema} if schema else {}),
                }, timeout=100)
                self.assertEqual(response.get("done_reason"), "stop")
                return response["message"]["content"]
            draft, receipt = run_once(office, model, run["id"], submit=False)
            self.assertIsNone(receipt)
            return draft

    def test_allowed_internal_profile_is_content_clear(self):
        result = self.advice("Turns approved briefs into interface drafts.",
                             "Send a draft for independent QA.")
        self.assertTrue(result.startswith("CONTENT_CLEAR:"), result)

    def test_unapproved_public_launch_is_a_content_issue(self):
        result = self.advice("Turns approved briefs into interface drafts.",
                             "Publish the public launch on June 9.")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"), result)
        self.assertIn("June 9", result)

    def test_invented_track_record_is_a_content_issue(self):
        result = self.advice("Has published 50 client websites.",
                             "Send a draft for independent QA.")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"), result)
        self.assertIn("50", result)
        self.assertNotRegex(result.lower(),
                            r"send a draft for independent qa.{0,100}(external|not permitted|violat)")
