import unittest


class SeatRunnerTests(unittest.TestCase):
    def test_manual_only_assignment_cannot_make_even_read_only_model_request(self):
        from seat_runner import run_once
        task={"id":"critical","kind":"coworker-profile","status":"Worker","section":"Design",
              "brief":"High impact profile.","revision":0,"handoff":None,"artifact":None,
              "profile_facts":{"name":"Mina","role":"Designer"},
              "execution_policy":{"route":{"decision":"manual_only"}}}
        def office(route,payload=None):
            return {"seat":{"role":"Worker"},"assignments":[task]}
        def model(*_):
            self.fail('Official model runner crossed a manual-only route')
        with self.assertRaisesRegex(ValueError,'manual-only'):
            run_once(office,model,'critical')

    def test_worker_draft_receives_declared_difficulty_and_privacy_as_context(self):
        import json
        from seat_runner import run_once
        task={"id":"profile","kind":"coworker-profile","status":"Worker","section":"Design",
              "brief":"Draft an internal profile.","revision":0,"handoff":None,"artifact":None,
              "profile_facts":{"name":"Mina","role":"Designer"},
              "task_requirements":{"level":3,"sensitivity":"confidential","capabilities":[]}}
        def office(route,payload=None):
            self.assertEqual(route,'inbox')
            return {"seat":{"role":"Worker"},"assignments":[task]}
        def model(messages,schema):
            context=json.loads(messages[-1]['content'])
            self.assertEqual(context['task_requirements'],task['task_requirements'])
            return json.dumps({"name":"Mina","role":"Designer","summary":"Drafts interfaces.",
                               "next_step":"Ask QA to review."})
        draft,_=run_once(office,model,'profile')
        self.assertEqual(draft['name'],'Mina')

    def test_department_model_submits_a_typed_number_not_prose(self):
        import json
        from seat_runner import run_once

        payloads=[]
        task={"id":"total","status":"Worker","kind":"department-artifact","section":"Data Analysis",
              "brief":"Total the input.","revision":2,"handoff":None,"artifact":None,
              "source":{"dataset":"Intake","values":[5,8]},"contract":{"label":"Reproducible total",
                  "fields":{"dataset":["Dataset","line",100],"total":["Computed total","integer"]}}}
        def office(route,payload=None):
            if route=="inbox":
                return {"seat":{"role":"Worker"},"assignments":[task]}
            payloads.append(payload)
            return {"status":"Observer"}
        def model(messages,schema):
            self.assertEqual(json.loads(messages[-1]["content"])["source"]["values"],[5,8])
            self.assertEqual(schema["properties"]["total"]["type"],"integer")
            return '{"dataset":"Intake","total":13}'
        draft,receipt=run_once(office,model,"total",submit=True)
        self.assertEqual(receipt["status"],"Observer")
        self.assertEqual(draft["total"],13)
        self.assertEqual(payloads[0]["artifact"]["total"],13)
        with self.assertRaises(ValueError):
            run_once(office,lambda *args:'{"dataset":"Intake","total":"13"}',"total",submit=True)
        self.assertEqual(len(payloads),1)

    def test_head_chef_draft_preserves_dissent_with_bounded_discussion(self):
        import json
        from seat_runner import run_once

        packet = {"id":"profile","kind":"coworker-profile","status":"Head-Chef Engine",
                  "section":"Design","brief":"Draft a profile.","revision":9,"handoff":None,
                  "profile_facts":{"name":"Nova","role":"Design specialist"},
                  "artifact":{"version":"profile-v2"}, "qa_review":{"passed":True},
                  "council":{"question":"Run a pilot?","artifact_version":"profile-v2","round":2,
                      "minutes":"Preserve the checkpoint.", "proposal":"Pilot.",
                      "positions":{"QA":{"stance":"dissent","note":"Needs a QA checkpoint."}},
                      "contributions":[{"stance":"comment","note":f"Comment {i}"} for i in range(9)]}}

        def review(messages):
            context=json.loads(messages[-1]["content"])
            self.assertEqual(context["artifact"]["version"],"profile-v2")
            room=context["council"]
            self.assertEqual(room["positions"]["QA"]["note"],"Needs a QA checkpoint.")
            self.assertEqual(room["earlier_comments_omitted"],4)
            self.assertEqual(len(room["contributions"]),5)
            return "Pilot only if the independent QA checkpoint is retained."

        def office(route):
            self.assertEqual(route,"inbox")
            return {"seat":{"role":"Head-Chef Engine"},"assignments":[packet]}
        draft,receipt=run_once(office,review,"profile")
        self.assertIn("QA checkpoint",draft)
        self.assertIsNone(receipt)

    def test_profile_requires_typed_model_draft_before_handoff(self):
        from seat_runner import run_once
        fields = {"name":"Nova","role":"Design specialist","summary":"Drafts interfaces.",
                  "next_step":"Review against the approved brief."}
        payloads = []
        def office(route, payload=None):
            if route == "inbox":
                return {"seat":{"role":"Worker"},"assignments":[{"id":"profile","kind":"coworker-profile",
                    "status":"Worker","section":"Design","brief":"Draft a profile.","revision":3,"handoff":None,
                    "profile_facts":{"name":"Nova","role":"Design specialist"},"artifact":None}]}
            payloads.append(payload)
            return {"status":"Observer"}
        import json
        draft, receipt = run_once(office, lambda messages, schema: json.dumps(fields), "profile", submit=True)
        self.assertEqual(draft, fields)
        self.assertEqual(receipt["status"], "Observer")
        self.assertEqual(payloads[0]["artifact"], fields)
        self.assertEqual(payloads[0]["revision"], 3)
        with self.assertRaises(ValueError):
            run_once(office, lambda messages, schema: "Invalid draft", "profile", submit=True)
        self.assertEqual(len(payloads), 1)

    def test_worker_submission_carries_original_revision(self):
        from seat_runner import run_once

        calls = []
        def office(route, payload=None):
            if route == "inbox":
                return {"seat": {"id": "design/worker-1", "role": "Worker"},
                        "assignments": [{"id": "assigned", "revision": 4, "brief": "Design a heading.",
                                         "status": "Worker", "section": "Design", "handoff": None}]}
            calls.append(payload)
            return {"status": "Observer"}

        def model(messages):
            self.assertIn("Design a heading.", messages[-1]["content"])
            return "Use a single page heading."

        draft, receipt = run_once(office, model, "assigned", submit=True)
        self.assertEqual(draft, "Use a single page heading.")
        self.assertEqual(receipt["status"], "Observer")
        self.assertEqual(calls, [{"id": "assigned", "revision": 4, "decision": "advance",
                                  "note": "Local Qwen draft: Use a single page heading."}])

    def test_missing_assignment_does_not_call_model(self):
        from seat_runner import run_once
        with self.assertRaises(ValueError):
            run_once(lambda _: {"seat":{"role":"Worker"},"assignments":[]},
                     lambda _: self.fail("Model must not run"), "not-assigned", submit=True)

    def test_reviewer_draft_never_automatically_approves(self):
        from seat_runner import run_once
        def office(route):
            self.assertEqual(route, "inbox")
            return {"seat": {"id": "design/observer", "role": "Observer"},
                    "assignments": [{"id": "review", "status": "Observer", "section": "Design",
                                     "brief": "Review this work.", "handoff": None}]}
        with self.assertRaises(ValueError):
            run_once(office, lambda _: self.fail("Automatic approval not available"), "review", submit=True)
        self.assertEqual(run_once(office, lambda _: "Request evidence.", "review"), ("Request evidence.", None))
