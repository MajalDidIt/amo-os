import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from office import desk


FIXTURE={"skills":{"local/briefing":{"id":"local/briefing","label":"Briefing","summary":"Extract requirements before drafting."}},
         "plugins":{"codex/calendar":{"id":"codex/calendar","label":"Calendar","summary":"Calendar connector metadata"}}}


class SeatSetupTests(unittest.TestCase):
    def setUp(self):
        state=self.enterContext(tempfile.TemporaryDirectory())
        self.path=Path(state)/"ledger"
        self.enterContext(patch("seat_profiles.inventory",return_value=FIXTURE))

    def owner(self,action,**kw):
        return desk(dict(action=action,**kw),self.path)

    def test_owner_setup_persists_but_does_not_broaden_seat_permissions(self):
        seat="design/worker-1"
        key=self.owner("agent-issue",seat_id=seat)["token"]
        row=self.owner("seat-profile-save",seat_id=seat,revision=0,name="Nima",
                       instructions="Write the acceptance conditions first.",
                       skills=["local/briefing"],plugins=["codex/calendar"])
        self.assertEqual(self.owner("seat-profile-get",seat_id=seat),row)
        task=desk(dict(action="agent-inbox"),self.path,agent_token=key)["configuration"]
        self.assertEqual(task["skills"][0]["summary"],"Extract requirements before drafting.")
        self.assertNotIn("plugins",task)
        self.assertEqual(self.owner("seat-profile-get",seat_id="design/worker-2")["name"],"")
        with self.assertRaises(PermissionError):
            desk(dict(action="seat-profile-save",seat_id=seat,revision=1),self.path,agent_token=key)

    def test_revision_and_unregistered_catalog_ids_are_rejected(self):
        args=dict(seat_id="qa/worker-2",revision=0,name="QA Two",instructions="Verify exact versions.",
                  skills=[],plugins=[])
        self.owner("seat-profile-save",**args)
        with self.assertRaises(ValueError):self.owner("seat-profile-save",**args)
        with self.assertRaises(ValueError):
            self.owner("seat-profile-save",**dict(args,revision=1,skills=["../../private"]))

    def test_selected_skill_playbook_reaches_only_that_seat(self):
        seat="design/worker-1"
        token=self.owner("agent-issue",seat_id=seat)["token"]
        other=self.owner("agent-issue",seat_id="design/worker-2")["token"]
        playbooks={"local/briefing":"1. Extract the approved facts.\n2. Cite the source."}
        saved=self.owner("seat-profile-save",seat_id=seat,revision=0,name="Nima",
                         instructions="Check the work order first.",skills=["local/briefing"],
                         plugins=["codex/calendar"],playbooks=playbooks)
        self.assertEqual(self.owner("seat-profile-get",seat_id=seat)["playbooks"],playbooks)
        cfg=desk(dict(action="agent-inbox"),self.path,agent_token=token)["configuration"]
        self.assertEqual(cfg["playbooks"],playbooks)
        self.assertNotIn("plugins",cfg)
        self.assertEqual(desk(dict(action="agent-inbox"),self.path,agent_token=other)["configuration"]["playbooks"],{})
        self.owner("seat-profile-save",seat_id=seat,revision=saved["revision"],name="Nima",
                   instructions="",skills=[],plugins=[],playbooks={})
        self.assertEqual(desk(dict(action="agent-inbox"),self.path,agent_token=token)["configuration"]["playbooks"],{})

    def test_playbook_requires_selected_skill_and_bounded_text(self):
        fields=dict(seat_id="design/worker-1",revision=0,name="",instructions="",skills=["local/briefing"],plugins=[])
        for bad in [{"unselected":"Instructions"}, {"local/briefing":"x"*1501},
                    {"local/briefing":{"command":"not a string"}}, ["not a mapping"]]:
            with self.subTest(bad=str(bad)[:45]), self.assertRaises(ValueError):
                self.owner("seat-profile-save",**fields,playbooks=bad)
        self.assertEqual(self.owner("seat-profile-get",seat_id="design/worker-1")["revision"],0)


class SeatCatalogTests(unittest.TestCase):
    def test_manifest_uses_user_visible_plugin_name_not_opaque_id(self):
        import json
        from seat_profiles import inventory

        with tempfile.TemporaryDirectory() as state:
            root=Path(state)
            path=root/".codex/plugins/cache/vendor/app-123/1.0.0/.codex-plugin/plugin.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({"name":"app-123","interface":{"displayName":"Mail Studio"}}))
            with patch("seat_profiles.Path.home",return_value=root):
                result=inventory()["plugins"]["vendor/app-123"]
        self.assertEqual(result["label"],"Mail Studio")
        self.assertEqual(result["status"],"Catalog only")
