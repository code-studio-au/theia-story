"""Check the editorial handoff against the four Covenant homeland finales."""

import json
import unittest
from pathlib import Path


class SharedSummonsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        campaigns = Path(__file__).resolve().parents[1]
        manifest = campaigns / "Human_1_80_Current_Quest_Authoring_Manifest.json"
        entries = json.loads(manifest.read_text(encoding="utf-8"))["quests"]
        cls.quests = {q["campaign_reference"]: q for q in entries}

    def test_only_own_finale_is_required_for_the_summons(self):
        summons = self.quests["Q035"]
        gate = summons["eligibility"]
        self.assertEqual(summons["runtime_id"], "theia.quest.human.launch.0035")
        self.assertEqual(gate["prerequisite_quest_refs"], [])
        self.assertEqual(gate["prerequisite_runtime_ids"], [])
        self.assertIsNone(gate["minimum_level"])
        self.assertEqual(gate["race_finales"], {
            "human": "theia.quest.human.launch.0031",
            "dwarf": "theia.quest.dwarven.launch.dw-m24",
            "aelari": "theia.quest.aelari.launch.ae1-18",
            "korrath": "theia.quest.korrath.launch.k3-08",
        })
        self.assertEqual(gate["race_finales"]["human"], self.quests["Q031"]["runtime_id"])

    def test_human_aftermath_branches_from_the_finale(self):
        for ref in ("Q032", "Q033", "Q034"):
            with self.subTest(quest=ref):
                gate = self.quests[ref]["eligibility"]
                self.assertEqual(gate["prerequisite_quest_refs"], ["Q031"])

    def test_briefing_requires_only_the_shared_summons(self):
        briefing = self.quests["Q036"]
        gate = briefing["eligibility"]
        self.assertEqual(briefing["runtime_id"], "theia.quest.human.launch.0036")
        self.assertEqual(gate["prerequisite_quest_refs"], ["Q035"])
        self.assertEqual(gate["prerequisite_runtime_ids"], [self.quests["Q035"]["runtime_id"]])
        self.assertIsNone(gate["minimum_level"])
        self.assertNotIn("race_finales", gate)
        self.assertNotIn("race_completion_gate", gate)
