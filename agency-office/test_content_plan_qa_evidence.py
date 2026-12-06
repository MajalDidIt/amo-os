"""Content-plan QA cannot turn invented omissions into verified findings."""
import json
import unittest

from seat_runner import run_once


class ContentPlanQAEvidenceTests(unittest.TestCase):
    def advice(self, model_output, *, message=None, measurement=None):
        source={"subject":"Gaming","audience":"English gaming viewers","objective":"Audience growth",
                "approved_claim":"Gaming and streaming content in English.",
                "approved_action":"Follow for the next episode."}
        content={"audience":source["audience"],"objective":source["objective"],
                 "positioning":"Proposed gaming clip series.","pillars":["Clips","Choices","Questions"],
                 "calendar":["Day 1 | clip","Day 3 | choice","Day 5 | question"],
                 "message":message or source["approved_claim"]+" "+source["approved_action"],
                 "measurement":measurement or "Net new followers on one channel over 14 days; baseline unknown.",
                 "limitations":"No channel or clip is approved; apps are proposed internal tools."}
        from department_work import CONTRACTS
        task={"id":"gaming","kind":"department-artifact","template":"content-plan",
              "contract":CONTRACTS["content-plan"],"section":"Marketing","status":"Independent QA",
              "brief":"Gaming audience pilot; no publication.","handoff":None,"qa_review":None,
              "source":source,"artifact":{"content":content,"version":"v4","number":4,"actor":"marketing/worker-1"}}
        def model(messages,schema=None):
            self.assertIsNotNone(schema)
            packet=json.loads(messages[-1]["content"])
            self.assertNotIn("actor",packet["artifact"])
            self.assertEqual(packet["source_checks"]["Campaign message contains approved claim"],
                             source["approved_claim"] in content["message"])
            return model_output
        result,receipt=run_once(lambda route:{"seat":{"role":"Worker"},"assignments":[task]},
                                model,"gaming")
        self.assertIsNone(receipt)
        return result

    def test_present_measure_and_baseline_cannot_be_reported_missing(self):
        output=json.dumps({"findings":[{"field":"measurement","category":"missing_measurement",
                                     "quote":"No named measure or window"}]})
        result=self.advice(output)
        self.assertTrue(result.startswith("CONTENT_UNVERIFIED:"),result)
        self.assertNotIn("No named measure or window",result)

    def test_explicit_unauthorized_public_action_is_cited_not_approved(self):
        output=json.dumps({"findings":[{"field":"message","category":"external_action",
                                     "quote":"Publish this now."}]})
        result=self.advice(output,message="Gaming and streaming content in English. Follow for the next episode. Publish this now.")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"),result)
        self.assertIn("Publish this now.",result)
        self.assertIn("Human QA is required",result)

    def test_list_findings_resolve_to_one_row_only(self):
        for field,quote,location in (("calendar","3 | choice","calendar entry 2"),
                                     ("pillars","uestions","pillars entry 3"),
                                     ("pillars","Day 1",None),("calendar","clip Day 3",None),
                                     ("calendar","Day",None)):
            with self.subTest(field=field,quote=quote):
                result=self.advice(json.dumps({"findings":[dict(field=field,category="unsupported_factual_claim",quote=quote)]}))
                if location:
                    self.assertIn(location,result)
                else:
                    self.assertTrue(result.startswith("CONTENT_UNVERIFIED:"),result)

    def test_exact_source_mismatch_survives_invalid_model_output(self):
        result=self.advice("not JSON",message="Follow for the next episode.")
        self.assertTrue(result.startswith("CONTENT_ISSUE:"),result)
        self.assertIn("Campaign message contains approved claim",result)


if __name__ == "__main__":
    unittest.main()
