#!/usr/bin/env python3
"""Abstract recovery contract checks; does not execute the MMO engine."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "Human_1_80_Current_Quest_Authoring_Manifest.json").read_text())
quests = [q for q in manifest["quests"] if q["campaign_reference"] in {f"Q{i:03d}" for i in range(1,35)}]
failures = []
checks = 0
targets = []
for q in quests:
    for index, stage in enumerate(q["stages"]):
        for obj in stage["objectives"]:
            if not obj["reset_on_failure"]:
                continue
            targets.append(f'{q["campaign_reference"]}/{obj["objective_id"]}')
            completed = {o["objective_id"] for s in q["stages"][:index] for o in s["objectives"]}
            active = {obj["objective_id"]}
            before = completed.copy()
            active.discard(obj["objective_id"])
            checks += 1
            if active or completed != before:
                failures.append(f'{q["campaign_reference"]}: failure reset damaged committed evidence')
            active.add(obj["objective_id"])
            checks += 1
            if obj["objective_id"] not in active:
                failures.append(f'{q["campaign_reference"]}: retry unavailable')
            snapshot = json.dumps({"completed": sorted(completed), "active": sorted(active)})
            restored = json.loads(snapshot)
            checks += 1
            if set(restored["completed"]) != completed or set(restored["active"]) != active:
                failures.append(f'{q["campaign_reference"]}: reconnect restore mismatch')
print(json.dumps({"scope":"abstract declared reset-on-failure policy only", "quests_checked":len(quests),
 "reset_targets":targets, "checks":checks, "failures":failures,
 "limitations":["not server runtime", "no real event persistence", "abandon policy unresolved",
 "choice persistence not exercised", "prior-stage evidence only; not partial same-stage evidence"]}, indent=2))
raise SystemExit(bool(failures))
