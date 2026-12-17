#!/usr/bin/env python3
"""Fail-closed Human homeland static narrative contract checks."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/"Human_1_80_Current_Quest_Authoring_Manifest.json").read_text())
quests=[q for q in manifest["quests"] if q["campaign_reference"] in {f"Q{i:03d}" for i in range(1,35)}]
issues=[]
if len(quests)!=34: issues.append("Expected 34 Human homeland quests")
ids={q["campaign_reference"] for q in quests}
for q in quests:
    ref=q["campaign_reference"]
    stages=q["stages"]
    stage_ids={s["stage_id"] for s in stages}
    for p in q["eligibility"]["prerequisite_quest_refs"]:
        if p not in ids: issues.append(f"{ref}: unknown homeland prerequisite {p}")
    for s in stages:
        if s["next_stage"] is not None and s["next_stage"] not in stage_ids:
            issues.append(f"{ref}: invalid stage link")
        if not s["objectives"]: issues.append(f"{ref}: empty stage")
    seen=set()
    current=stages[0]["stage_id"]
    while current is not None and current not in seen:
        seen.add(current)
        current=next(s for s in stages if s["stage_id"]==current)["next_stage"]
    if len(seen)!=len(stages): issues.append(f"{ref}: unreachable stage or cycle")
q1=next(q for q in quests if q["campaign_reference"]=="Q001")
if len(q1["stages"])!=2 or {o["target_editorial_alias"] for o in q1["stages"][0]["objectives"]}!={"darian","anwen","brenna"}:
    issues.append("Q001 contacts must be parallel")
for ref,aliases in {"Q012":{"stock_book","courier_docket","warehouse_tally"},"Q015":{"miller","merchant"}}.items():
    q=next(q for q in quests if q["campaign_reference"]==ref)
    if not any({o["target_editorial_alias"] for o in s["objectives"]}==aliases for s in q["stages"]):
        issues.append(f"{ref}: parallel evidence/interviews not represented")
for ref in ["Q012","Q015","Q034"]:
    q=next(q for q in quests if q["campaign_reference"]==ref)
    if len(q["choices"])!=1 or not q["choices"][0].get("approval_status","").startswith("creator_approved"):
        issues.append(f"{ref}: creator-approved narrative choice missing")
for ref in ["Q032","Q033","Q034"]:
    q=next(q for q in quests if q["campaign_reference"]==ref)
    if q["eligibility"]["prerequisite_quest_refs"]!=["Q031"]:
        issues.append(f"{ref}: epilogue dependency changed")
q35=next(q for q in manifest["quests"] if q["campaign_reference"]=="Q035")
if any(p in {"Q032","Q033","Q034"} for p in q35["eligibility"]["prerequisite_quest_refs"]):
    issues.append("Q035 must not depend on optional epilogues")
print(json.dumps({"scope":"Static narrative authoring contracts, not dialogue correctness or gameplay","quests_checked":len(quests),"checks":"stage graph, Q001/Q012/Q015 parallelism, Q012/Q015/Q034 approvals, optional epilogue handoff","failures":issues},indent=2))
raise SystemExit(bool(issues))
