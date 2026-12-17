# Aelari 1–20 conditional NPC dialogue audit — 2026-12-17

Status: source-level conditional-state review; runtime conditions unverified. No canon changes or editorial sign-off.

Source: Theia/Campaigns/Aelari_1_20_NPC_Dialogue_Scripts.md

## Main quest state matrix

| Quest | Required prior state | Dialogue / transition guard |
|---|---|---|
| AE1-01 | Campaign start | Talan must not imply the bear or cubs are already found. |
| AE1-02 | AE1-01 complete | Bear tracks are discovered at completion, not earlier. |
| AE1-03 | AE1-02 complete | First cub enters Nivelle's care only after storehouse rescue. |
| AE1-04 | AE1-03 complete | Faerun's bear account follows first rescue; no claim of further cub rescue. |
| AE1-05 | AE1-04 complete | Path detour must precede family relocation. |
| AE1-06 | AE1-05 complete | Faerun's family reaches Ridgewatch; unlocks AE1-R01. |
| AE1-07 | AE1-06 complete | Second cub reaches Thaelis only on successful rescue. |
| AE1-08 | AE1-07 complete | Thaelis's “found a cub” and Saela's account require second rescue. |
| AE1-09 | AE1-08 complete | Saela's route known before Rhael investigates it. |
| AE1-10 | AE1-09 complete | Rhael's “Two cubs in care” requires both AE1-03 and AE1-07. Cage evidence precedes third-cub pursuit. |
| AE1-11 | AE1-10 complete | Wagon trail and gate information only available after camp evidence. |
| AE1-12 | AE1-11 complete | Enclosed yard identified before Edrin authorizes entry. |
| AE1-13 | AE1-12 complete | Third cub enters Lethiel's care only after rescue; trappers taken into custody. |
| AE1-14 | AE1-13 complete | Saela and Maerin discuss revised crossing with third cub already safe. |
| AE1-15 | AE1-14 complete | Household route inspected before Neris endorses revision. |
| AE1-16 | AE1-15 complete | Ward revision completed; Edrin's all-three-cleared line requires three shelter records. |
| AE1-17 | AE1-16 complete plus three cub rescues | Reunion scene only once all three cubs and revised ward are ready. Failure/retry must not replay rescues. |
| AE1-18 | AE1-17 complete | First Hunt meal acknowledges reunion and the revised ward; Q035 handoff follows main story. |

## Optional quest guards

- AE1-B01 through B05: independent Boughstead activities; no requirement to complete for the main story.
- AE1-R01: requires AE1-06 arrival of Faerun's family in Ridgewatch. Other Ridgewatch side quests remain optional.
- AE1-S02: requires AE1-S01. AE1-S04: requires AE1-S03.
- AE1-S01–S05: Sylvaren side quests remain available independently of the reunion; their paired chains preserve their local prerequisites.
- AE1-18 to Q035: optional quests must not be prerequisites.

## Source-level findings

1. Main quest dialogue appears sequenced consistently with the three rescue milestones and ward revision. No confirmed premature revelation was identified in the reviewed main-quest lines.
2. Specific state-sensitive lines: Rhael AE1-10 “Two cubs in care”; Edrin AE1-16 “All three healers have cleared their cubs”; Talan AE1-17 reunion completion; Talan AE1-18 meal.
3. The authored document says choices change tone only, and contains an encounter handoff note for failed/interrupted reunion. These are design statements, not evidence of executable dialogue predicates.
4. Need to verify pre-accept, in-progress, completed, repeat-interaction and interrupted/reconnected NPC states against an executable quest manifest and runtime dialogue implementation. No executable Aelari manifest was verified in this audit.

## Disposition

Source-level conditional knowledge ordering: PASS WITH LIMITATIONS.
Executable conditional dialogue gating: NOT VERIFIED.
Aelari editorial sign-off: PENDING.
No canon changes required by this review.
