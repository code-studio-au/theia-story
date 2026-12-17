#!/usr/bin/env python3
"""Fail-closed Story -> MMO export preflight. Never fabricates runtime content."""
import argparse
import json
from pathlib import Path

REQUIRED_QUEST = {"id","version","title","description","prerequisites","giver","turn_in","repeat_policy","credit_scope","experience","start_stage","stages"}
OBJECTIVE_KINDS = {"follow_npc","kill","npc_interaction","reach_area","read_document","possess_item"}

def preflight(record):
    errors = []
    if record.get("status") != "approved":
        errors.append("record is not approved")
    if not record.get("mmo_runtime_id"):
        errors.append("runtime ID missing")
    approval = record.get("approval") or {}
    if not approval.get("reviewer") or not approval.get("approved_at"):
        errors.append("reviewer sign-off missing")
    checks = record.get("checks", [])
    if not checks or any(c.get("result") != "pass" for c in checks):
        errors.append("review checks incomplete")
    quest = record.get("mmo_quest_definition")
    if not isinstance(quest, dict):
        errors.append("exact MMO quest definition missing")
        return errors
    if set(quest) - (REQUIRED_QUEST | {"ready_label"}):
        errors.append("unsupported quest fields")
    if REQUIRED_QUEST - set(quest):
        errors.append("missing MMO quest fields")
    if quest.get("id") != record.get("mmo_runtime_id"):
        errors.append("runtime ID mismatch")
    for stage in quest.get("stages", []):
        for objective in stage.get("objectives", []):
            if objective.get("kind") not in OBJECTIVE_KINDS:
                errors.append("unsupported objective kind")
    if not record.get("mmo_schema_reviewed") or not record.get("migration_reviewed"):
        errors.append("MMO schema and migration reviews required")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("record", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.loads(args.record.read_text(encoding="utf-8"))
    errors = preflight(record)
    if errors:
        print(json.dumps({"exported": False, "errors": errors}, indent=2))
        return 1
    quest = record["mmo_quest_definition"]
    package = {"schema": record["mmo_catalog_schema"], "id": record["mmo_catalog_id"], "revision": record["mmo_catalog_revision"], "quests": [quest]}
    if args.output is None:
        print(json.dumps({"exported": False, "errors": ["--output required"]}))
        return 1
    args.output.write_text(json.dumps(package, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"exported": True, "path": str(args.output), "rust_validated": False, "world_references_validated": False}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
