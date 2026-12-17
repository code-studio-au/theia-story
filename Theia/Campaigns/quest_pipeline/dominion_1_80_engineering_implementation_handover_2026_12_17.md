# Dominion 1–80 — Engineering Implementation Handover (Draft)
**Date:** 17 December 2026
**Status:** Narrative editorial baseline approved; executable implementation and alpha readiness NOT certified.
**Authority:** Theia-Story for canon; theia-mmo for gameplay implementation.

## Scope
- Orc, Vaelari, Vorrath and Halfling racial campaigns (1–20).
- Dominion capital and investigation routes (20–40), including High City and other racial capitals.
- Shared Dominion Q066–Q184 narrative adaptations, preserving one shared world-event timeline.
- Approval source: `dominion_1_80_editorial_acceptance_summary_2026_12_17.md`, Creator decision (17 December 2026).

## Engineering contract
For every authored quest, map narrative file/revision, canonical reference, runtime quest ID, level band, giver/turn-in NPC IDs, prerequisite graph, optionality, objectives, dialogue conditions, journal transitions, persistent flags, world entities, tests, owner and evidence. Establish semantic equivalence with existing MMO content before adding or replacing definitions. Preserve compatible side quests and generated playtest content.

## Canon and faction invariants
- Q066 Guardians introduction does not force membership; Q075–Q079 Oma'vira and Passage are shared events.
- Q080–Q084 Thalira cannot grant Kel'vari permission; Q083 optional; Q084 independent custodian authorization mandatory.
- Q097 Father explicitly reveals he is Oth'varen. Q106/Q108 use Dominion-safe evidence routes; no friendly Covenant political access.
- Q111 Commander Bram Oakfoot leads witness escort and protects the witness even without testimony. Kharvak remains free.
- Q115 Su'vareth dies permanently; witnesses, death and contingency orders persist independently.
- Q118 does not reveal full Veilbreaker mechanism; Q143 authenticates Nhal; Q149 establishes Keeper's deception (not Q145).
- Q156 irreversibly destroys Veil, dissolves Binding, releases Seven and starts Shroud fading.
- Q169 optional conversation expires at Oth'varen's death; previously earned evidence remains.
- Q174 requires level 80, server-enforced.
- Q176–Q181 Thes'var dies before sabotage discovered; Oth'varen learns fatal correction cost later, volunteers, observes alignment hold, dies before inversion; Nhal's identity shatters, essence survives fragmented.
- Q171 may use an authorized delegate. Q183 Draven Korr personally receives Dominion report; Scout Brugha investigates; Kel'vari report independently acknowledged. Q184 has four distinct homecomings. War remains unresolved.

## Priority QA matrix
| Area | Required evidence |
|---|---|
| 1–20 and 20–40 | Per-race progression and capital visits, gating, home-race variants |
| Q082–Q084 | Optional Q083 skip; Kel'vari consent enforced |
| Q092–Q115 | Reveal timing, evidence custody, Bram escort, independently durable Q115 states |
| Q119–Q156 | Correct Keeper reveal and irreversible server world transition |
| Q169/Q174 | Death-expiry and level 79 denied / 80 accepted |
| Q176–Q181 | Ordered event trace, disconnect/reconnect, durable outcomes |
| Q183–Q184 | Two independent acknowledgments, Draven receipt, four homecomings |

## Open authoring details (not blockers to baseline approval)
Q082 archive contact, Q084 custodian identity, VA-M09 recipient, Q111 staging, Q171 delegate identity, geography and some conditional dialogue remain working assignments. Do not invent definitive NPCs or locations. Track canon changes for explicit editorial review.

## Alpha exit checklist
- [ ] Every canonical quest reconciled to executable IDs and current source revision.
- [ ] Required and optional paths pass server-side prerequisite checks.
- [ ] Dialogue, journal and NPC states survive retries, interruptions and reloads.
- [ ] All canon-critical state transitions persist and are idempotent.
- [ ] Per-race 1–80 walkthroughs and faction variants verified.
- [ ] Defects, owners, test evidence and unresolved decisions documented.
- [ ] Engineering/QA approval recorded separately from narrative approval.
