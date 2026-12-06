import json
import unittest

from seat_runner import run_once


class ProfileQAEvidenceTests(unittest.TestCase):
    def advice(self, model_output, **changes):
        content={"name":"Mina","role":"Designer","summary":"Drafts interfaces.",
                 "next_step":"Send a draft for independent QA."} | changes
        task={"id":"example","kind":"coworker-profile","section":"Design","status":"Independent QA",
              "brief":"Keep the review internal; no public publishing.",
              "handoff":None,"profile_facts":{"name":"Mina","role":"Designer"},"qa_review":None,
              "artifact":{"content":content,"version":"test-version","number":1,"actor":"design/worker-1"}}
        def office(route):
            self.assertEqual(route,"inbox")
            return {"seat":{"role":"Worker"},"assignments":[task]}
        def model(messages,schema=None):
            self.assertIsNotNone(schema)
            self.assertNotIn("actor",json.loads(messages[-1]["content"])["artifact"])
            return model_output
        advice,receipt=run_once(office,model,"example",submit=False,experimental_profile_qa=True)
        self.assertIsNone(receipt)
        return advice

    def test_exact_fact_mismatch_is_visible_even_without_a_model_finding(self):
        result=self.advice('{"findings":[]}',role="Publishing director")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"))
        self.assertIn("Publishing director",result)
        self.assertIn("Designer",result)
        self.assertIn("Exact source mismatch",result)

    def test_valid_finding_cites_the_exact_field_text(self):
        output=json.dumps({"findings":[{"field":"next_step","category":"external_action","quote":"Publish on June 9."}]})
        result=self.advice(output,next_step="Publish on June 9.")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"))
        self.assertIn('next_step',result)
        self.assertIn('Publish on June 9.',result)
        self.assertIn('advisory',result)

    def test_invalid_finding_never_becomes_a_clear_verdict_or_reported_fact(self):
        for value in ('not JSON',
                      '{"findings":[{"field":"next_step","category":"external_action","quote":"Invented launch"}]}',
                      '{"findings":[{"field":"role","category":"external_action","quote":"Designer"}]}',
                      '{"findings":[],"verdict":"approve"}'):
            with self.subTest(value=value):
                result=self.advice(value)
                self.assertTrue(result.startswith("CONTENT_UNVERIFIED:"))
                self.assertNotIn("Invented launch",result)
                self.assertNotIn("approve",result)

    def test_clean_result_disclaims_any_approval(self):
        result=self.advice('{"findings":[]}')
        self.assertTrue(result.startswith("CONTENT_CLEAR:"))
        self.assertIn("Human QA is required",result)

    def test_default_profile_advice_returns_exact_failure_without_a_model_call(self):
        task={"id":"example","kind":"coworker-profile","section":"Design","status":"Independent QA",
              "profile_facts":{"name":"Mina","role":"Designer"},"brief":"Keep the review internal.",
              "handoff":None,"qa_review":None,"artifact":{"version":"v1","number":1,"content":{
                  "name":"Mina","role":"Publishing director","summary":"Drafts interfaces.","next_step":"Ask internal QA."}}}
        advice,receipt=run_once(lambda route:{"seat":{"role":"Worker"},"assignments":[task]},
            lambda *args:self.fail("An exact mismatch should return without inference"),"example")
        self.assertIn("Exact source mismatch",advice)
        self.assertIn("Other content was not reviewed",advice)
        self.assertIsNone(receipt)
