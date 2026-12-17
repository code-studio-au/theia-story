#!/usr/bin/env python3
"""Abstract editorial state simulations for Q002–Q004. Not a gameplay test."""
import itertools
import json

SPECS = {
 "Q002": (("sign_north","sign_south"),("worker_found","rescue_defended"),"report_darian"),
 "Q003": (("parcel_recovered","seal_inspected"),("parcel_delivered","treatment_observed"),"report_anwen"),
 "Q004": (("waymarker_inspected","wagon_inspected","cargo_frame_inspected"),("teamster_interviewed",),"report_brenna"),
}
def run(quest, actions):
    initial, middle, report = SPECS[quest]
    seen=set()
    completed=False
    for action in actions:
        if action == report:
            if set(initial+middle).issubset(seen):
                completed=True
        elif action in initial+middle:
            seen.add(action)
    return completed

def main():
    cases=[]
    for quest,(initial,middle,report) in SPECS.items():
        required=initial+middle
        for permutation in itertools.permutations(required):
            actions=list(permutation)+[report]
            cases.append((quest,"order",run(quest,actions)))
        for missing in required:
            actions=[x for x in required if x!=missing]+[report]
            cases.append((quest,"missing_"+missing,not run(quest,actions)))
        cases.append((quest,"early_report",not run(quest,[report,*required])))
        cases.append((quest,"retry_report",run(quest,[report,*required,report])))
    passed=sum(x[2] for x in cases)
    print(json.dumps({"scope":"abstract editorial state requirements only","runtime_tested":False,"quest_count":len(SPECS),"cases":len(cases),"passed":passed,"failed":[{"quest":q,"scenario":s} for q,s,ok in cases if not ok]},indent=2))
    return 0 if passed==len(cases) else 1
if __name__=="__main__":
    raise SystemExit(main())
