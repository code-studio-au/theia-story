# Aelari 1–20 — dependency and narrative continuity batch review

Date: 2026-12-17. Scope: source-level review, not executable simulation or final editorial approval.

## Confirmed
- 34 distinct quest headings: 18 numbered main quests (AE1-01 to AE1-18), 16 optional (5 Boughstead, 6 Ridgewatch, 5 Sylvaren).
- Main numbered order leads from Boughstead through Ridgewatch to Sylvaren; AE1-18 is the homeland completion before Q035.
- AE1-03, AE1-07, AE1-13 rescue cubs one, two, and three respectively. The reunion requires all three rescues and AE1-16's boundary survey; AE1-17 stages the reunion and AE1-18 closes at the meal.
- Failure or interruption of reunion may replay the encounter without resetting earlier rescues (documented design rule, not tested).
- Optional work remains independent of reunion and main-story handoff, with documented exceptions: Ridgewatch game-hall housing opens on arrival, and two Sylvaren optional pairs have local sequence dependencies.
- NPC knowledge progression: tracks and ward concerns precede evidence of a cage and wagon; the third cub and trappers are confirmed later. This is a documented sequence, not a complete conditional dialogue-state audit.

## Issues and next checks
- The dialogue file's campaign summary says 16 optional quests; confirmed from heading counts.
- Main chain and side-quest dependency rules are documented in prose; there is no equivalent executable Aelari authoring manifest verified in this pass. Do not claim 34 runtime graph checks passed.
- Confirm the exact Sylvaren optional pair IDs and any inter-zone gating against the authoring source before approval.
- Review whether any NPC dialogue references rescued cubs before the corresponding completion and whether the AE1-17 encounter is available only after all three rescues and survey.
- Check Q035 handoff in the shared Covenant source, including race-specific acknowledgement.
- Production-only work (stable IDs, rewards, engine recovery and localization) remains deferred.

Disposition: initial dependency and knowledge review completed; Aelari narrative sign-off remains pending.
