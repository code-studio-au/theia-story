# Covenant 1–80 — Engineering Implementation Handover (Draft)
**Date:** 17 December 2026  
**Source repository:** code-studio-au/theia-story  
**Status:** Engineering handover draft; narrative baseline approved, implementation NOT certified.

## 1. Scope and approval boundary
- Covenant racial 1–20, cross-racial/capital 20–40, and shared Q092–Q184 (40–80).
- Covenant 1–40 and Q092–Q184 narrative editorial baselines are approved. Preserve approved dialogue, racial homecomings, revelation timing, and finale outcomes.
- This approval is **not** acceptance of executable quest data, journal logic, server-side enforcement, persistence, localization, or QA. Implementation must be validated against the current engine and quest registry.
- Source of 40–80 decision: `Theia/Campaigns/quest_pipeline/covenant_40_80_editorial_signoff_plan_2026_12_17.md`, creator decision section.

## 2. Source-of-truth and traceability
For each quest, record: narrative source path and revision, stable quest ID, giver and turn-in NPC IDs, required level, prerequisites, optionality, objectives and event types, journal state changes, dialogue conditions, world flags, persistence requirements, runtime implementation location, automated test ID, QA evidence, and owner. Do not assume working manifests or dependency references are executable definitions. Reconcile implementation against approved canon before marking complete.

## 3. Canon-critical invariants
- Q092 archive access and missing sixth-scholar investigation must not identify Oth'varen. Q094–Q096 accumulate evidence; Q097 authenticates his identity.
- Q118 introduces the modern Veilbreaker operation, not its full mechanism. Nhal's name is first authenticated at Q143; Keeper concealment is evidenced at Q149.
- Q115: Su'vareth dies permanently; witness protection and recovered contingency orders remain separately recorded.
- Q156: Veilbreaker destroys the Veil irreversibly; Binding breaks and Seven are released immediately. The Shroud starts fading then, rather than waiting for Q157.
- Q176–Q181: Thes'var dies before sabotage discovery; Oth'varen voluntarily accepts fatal correction, alignment succeeds, he dies before the inversion; Nhal's coherent identity shatters, while fragmented essence survives.
- Q183: Kel'vari and Covenant reports are independently acknowledged. Q184: race-specific homecomings; optional activities remain optional. The faction war is not automatically resolved.

## 4. Dependency and availability gates
- Q093 requires Q092 and stays optional; Q094 depends on Q092, never Q093.
- Q100 and Q101 require Q092 archive access, remain optional, and cannot block the main chain. Restricted routes in Q100 require their own permission check.
- Optional Q159, Q168, Q169 must not inadvertently gate mandatory progression.
- Q169 conversation availability ends when Oth'varen dies; no posthumous substitute dialogue.
- Q174 final authorization requires level 80, enforced server-side.
- All unlock and completion checks must be server-authoritative and idempotent.

## 5. Dialogue, journal and conditional state contract
Implement per-stage journal transitions and condition checks for offered, accepted, active, completed, failed, expired, and replay/retry states as applicable. Define explicit behavior for skipped optional quests, interrupted NPC dialogue, logout/reconnect, repeated turn-in, and missing NPC availability. Persist already-earned archive permissions, evidence, rescued witnesses, named deaths, reports, and world-state changes. Dialogue should not imply knowledge before the quest flag that authenticates it.

## 6. Priority engineering and QA matrix
| Quest(s) | Required verification | Acceptance evidence |
|---|---|---|
| Q092–Q097 | Archive gate and staged identity revelation | Dependency test + dialogue/journal trace |
| Q093, Q100–Q101 | Optional skip and archive permissions | Skip-path tests; unauthorized route denied |
| Q115 | Independent witness, defeat and orders flags | Reconnect/retry persistence tests |
| Q118, Q143, Q145, Q149 | Reveal timing and conditional wording | Branch dialogue trace |
| Q156–Q157 | Atomic irreversible Veil/Binding transition | Server-state transition and reload test |
| Q169 | Death-based conversation expiry | Before/after death test |
| Q174 | Level-80 final authorization | Level 79 denied / level 80 eligible test |
| Q176–Q181 | Finale ordering and durable world state | Ordered event trace + interruption recovery |
| Q183 | Independent two-report acknowledgment | Both completion orders and retry tests |
| Q184 | Distinct racial homecomings and optional activities | Per-race branch tests; idempotent turn-in |

## 7. Alpha handover exit criteria
- [ ] Every approved quest mapped to a stable runtime ID and source revision.
- [ ] Dependency, optionality and level gates tested server-side.
- [ ] Dialogue and journal branches covered, including disconnect and retry.
- [ ] Critical flags persisted across save/load and re-entry.
- [ ] NPC identity, location, giver/turn-in and world phasing verified.
- [ ] Finale invariants and racial variants verified with reproducible evidence.
- [ ] Remaining defects logged with owner, severity and reproduction steps.
- [ ] Engineering and QA explicitly sign off; editorial approval alone does not close these items.

## 8. Implementation sequencing
1. Reconcile quest registry and canonical source references.
2. Implement/test prerequisites and optional paths.
3. Implement/test journal and persistent flags.
4. Implement/test world-state transitions and finale.
5. Run full racial 1–80 progression, regression and interruption matrix.
6. Produce alpha readiness report, separating passed tests from open blockers.

**Change control:** Any narrative revision after approval must be explicitly tracked and re-reviewed; do not silently alter approved canon.
