#!/usr/bin/env python3
"""Abstract Human homeland progression simulator; no MMO runtime claims."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "Human_1_80_Current_Quest_Authoring_Manifest.json").read_text())
quests = {q["campaign_reference"]: q for q in data["quests"]}
refs = [f"Q{i:03d}" for i in range(1, 35)]
failures = []
cases = 0

def check(ok, label):
    global cases
    cases += 1
    if not ok:
        failures.append(label)

def play(q, omit=None, reverse=False):
    """Walk each stage, enforcing all_required objectives and required counts."""
    stages = {s["stage_id"]: s for s in q["stages"]}
    current = q["stages"][0]["stage_id"]
    visited = set()
    while current is not None:
        if current in visited or current not in stages:
            return False
        visited.add(current)
        stage = stages[current]
        objectives = list(stage["objectives"])
        if reverse:
            objectives.reverse()
        counts = {o["objective_id"]: 0 for o in objectives}
        for o in objectives:
            if o["objective_id"] != omit:
                counts[o["objective_id"]] = o["required_count"]
        if not all(counts[o["objective_id"]] >= o["required_count"] for o in objectives):
            return False
        current = stage["next_stage"]
    return len(visited) == len(stages)

for ref in refs:
    q = quests[ref]
    check(play(q), f"{ref}: normal path")
    check(play(q, reverse=True), f"{ref}: reverse intra-stage order")
    for stage in q["stages"]:
        for obj in stage["objectives"]:
            check(not play(q, omit=obj["objective_id"]), f"{ref}: skipped {obj['objective_id']}")

# Campaign prerequisites: mandatory homeland path through Q031, optional Q032-034.
completed = set()
for i in range(1, 32):
    ref = f"Q{i:03d}"
    q = quests[ref]
    check(set(q["eligibility"]["prerequisite_quest_refs"]).issubset(completed), f"{ref}: prerequisite chain")
    completed.add(ref)
check(set(quests["Q035"]["eligibility"]["prerequisite_quest_refs"]).issubset(completed),
      "Q035: accessible without optional Q032-Q034")
for ref in ("Q032", "Q033", "Q034"):
    check(ref not in completed, f"{ref}: optional epilogue omitted")

print(json.dumps({"scope":"abstract stage/objective and campaign prerequisite simulation",
                  "quests":len(refs),"cases":cases,"failures":failures,
                  "not_tested":["dialogue state","incorrect choice retries","inventory semantics",
                                "disconnect/death persistence","engine integration"]}, indent=2))
raise SystemExit(bool(failures))
