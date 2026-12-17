#!/usr/bin/env python3
"""Deterministic Q001 story-state simulation, not a Rust gameplay test."""
import itertools
import json

REQUIRED = ("darian", "anwen", "brenna")
def simulate(actions):
    heard = set()
    completed = False
    for action in actions:
        if action in REQUIRED:
            heard.add(action)
        elif action == "elara" and len(heard) == len(REQUIRED):
            completed = True
    return completed

def main():
    cases = []
    for order in itertools.permutations(REQUIRED):
        actions = list(order) + ["elara"]
        cases.append({"scenario": "order_" + "_".join(order), "passed": simulate(actions)})
    for missing in REQUIRED:
        actions = [x for x in REQUIRED if x != missing] + ["elara"]
        cases.append({"scenario": "missing_" + missing, "passed": not simulate(actions)})
    cases.append({"scenario": "premature_elara", "passed": simulate(["elara", *REQUIRED]) is False})
    cases.append({"scenario": "duplicate_contact", "passed": not simulate(["darian", "darian", "anwen", "elara"])})
    cases.append({"scenario": "early_elara_then_final", "passed": simulate(["elara", *REQUIRED, "elara"])})
    report = {"schema": 1, "quest": "Q001", "scope": "abstract editorial state-machine model", "mmo_runtime_tested": False, "source_dialogue_executed": False, "cases": cases, "passed": sum(c["passed"] for c in cases), "total": len(cases)}
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] == report["total"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
