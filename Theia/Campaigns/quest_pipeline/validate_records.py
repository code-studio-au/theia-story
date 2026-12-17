#!/usr/bin/env python3
"""Offline approval-record validator. No game runtime or simulated playthrough."""
import argparse
import json
import pathlib
import sys

STATES = {"draft", "validated", "approved"}
RESULTS = {"pass", "fail", "blocked"}

def validate(record):
    errors = []
    for field in ("schema_version", "story_ref", "source_commit", "mmo_runtime_id", "status", "checks", "approval"):
        if field not in record:
            errors.append("missing " + field)
    if errors:
        return errors
    if record["schema_version"] != 1:
        errors.append("unsupported schema_version")
    if record["status"] not in STATES:
        errors.append("unknown status")
    if not isinstance(record["story_ref"], str) or not record["story_ref"]:
        errors.append("invalid story_ref")
    if not isinstance(record["source_commit"], str) or len(record["source_commit"]) != 40 or any(c not in "0123456789abcdef" for c in record["source_commit"]):
        errors.append("invalid source_commit")
    checks = record["checks"]
    if not isinstance(checks, list):
        errors.append("checks must be an array")
        checks = []
    for check in checks:
        if not isinstance(check, dict) or check.get("result") not in RESULTS or not check.get("id") or not check.get("evidence"):
            errors.append("invalid check")
    approval = record["approval"]
    if not isinstance(approval, dict):
        errors.append("invalid approval")
        approval = {}
    if record["status"] in ("validated", "approved") and (not checks or any(c.get("result") != "pass" for c in checks if isinstance(c, dict))):
        errors.append("validated/approved requires all checks pass")
    if record["status"] == "approved":
        if not record["mmo_runtime_id"] or not approval.get("reviewer") or not approval.get("approved_at"):
            errors.append("approved requires runtime ID and reviewer/date")
        errors.append("MMO import compatibility and migration checks not implemented; approval export blocked")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("records", nargs="+", type=pathlib.Path)
    args = parser.parse_args()
    report = []
    for path in args.records:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            errors = validate(data)
            report.append({"file": str(path), "valid_record": not errors, "status": data.get("status"), "errors": errors})
        except (OSError, ValueError) as exc:
            report.append({"file": str(path), "valid_record": False, "errors": [str(exc)]})
    print(json.dumps({"schema": 1, "scope": "approval-record static validation only", "simulation_executed": False, "mmo_import_ready": False, "records": report}, indent=2))
    return 0 if all(row["valid_record"] for row in report) else 1

if __name__ == "__main__":
    sys.exit(main())
