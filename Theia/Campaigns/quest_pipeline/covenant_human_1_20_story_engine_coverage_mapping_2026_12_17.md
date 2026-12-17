# Covenant Human 1–20 — Story-to-Engine Quest Coverage Mapping (Initial)
**Date:** 17 December 2026  
**Story source:** `code-studio-au/theia-story`, branch `feature/approved-quest-pipeline`, `Theia/Campaigns/Human_1_80_Canonical_Campaign.md`  
**Engine source:** `code-studio-au/theia-mmo`, `main`, `content/zones/covenant/quests.json`  
**Scope:** Source-level comparison only; not runtime certification.

## Mapping of all six authored Covenant zone quests
| Engine quest ID | Engine title | Canonical Human quest | Classification | Reason and next action |
|---|---|---|---|---|
| `first-load` | The First Load | Q001/Q004 (context only) | Local supporting quest; no exact match | Brenna's grain and supply route overlaps Millhaven context, but Q001 is Elara's service assignment and Q004 investigates the missing wagon. Retain as local content unless canon author explicitly maps it. |
| `farm-lanes` | Around the Farm Lanes | Q006 (thematic only) | Local supporting quest; no exact match | Checks well and grain yards; Q006 requires seed reserve accounting and duplicate requisition. |
| `at-the-crossing` | At the River Crossing | Q011 | Partial objective match | Matches Brenna, Stoneford caravan/warehouse journey; engine uses Evin and Stoneford yard, but escort/protected-route and campaign-specific stage/reward identity need verification. |
| `three-books` | Three Books | Q012 | Strong objective match; integration unverified | Matches three-record comparison and correspondent, Perrin/Evin/Nera. Need proof of discrepancy resolution and canonical quest ID mapping. |
| `work-yard` | Room for the Next Load | Q011/Q014 vicinity only | Local supporting quest; no exact match | Yard and smithy logistics bridge Stoneford to Greyfall, but not a canonical numbered quest. |
| `the-quarry-bell` | The Quarry Bell | Q014 | Partial objective match | Matches Joss, missing workers, predators and shift tally. Verify rescue/worker resolution, stage tracking and canonical ID. |

## Level-band coverage
- **1–5, Q001–Q008:** No exact numbered canonical quest definition confirmed in this zone quest file; two Millhaven local support quests are present.
- **5–10, Q009–Q017:** Q011 and Q014 have partial matches, Q012 has a strong objective match. One additional Stoneford local supporting quest is present.
- **10–15, Q018–Q026:** No corresponding canonical definitions in this zone quest file.
- **15–20, Q027 onward:** No corresponding canonical definitions in this zone quest file. Exact end-of-band inventory must be reconciled against the complete canonical register.

## Important limits
- The six quests use short local IDs, not the canonical Q### editorial references or confirmed stable runtime IDs.
- Development quest catalogues use `theia.dev.*` IDs and are test fixtures, not evidence of canonical campaign implementation.
- The Covenant README describes a playable local seven-region world with residents, journal and additional field-guide quests; these must be inventoried separately before asserting that the six-file count represents all playable quests.
- No source comparison here proves runtime availability, server-authoritative completion, persistence, save/load, or journal correctness.

## Engineering follow-up
- [ ] Locate all generated playtest quest packs and editor exports; inventory separately from checked-in source.
- [ ] Assign stable runtime quest IDs and link canonical Q### entries without overwriting existing local quests.
- [ ] Verify Q011, Q012 and Q014 against stage-level canonical acceptance criteria.
- [ ] Build missing canonical quest definitions for Q001–Q008 and other uncovered quests only after the full generated-content inventory.
- [ ] Test prerequisites, optionality, dialogue, journal updates, disconnect recovery and progression.
