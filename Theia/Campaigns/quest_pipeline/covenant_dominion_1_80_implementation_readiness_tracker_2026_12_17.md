# Theia MMO — Covenant and Dominion 1–80 Implementation Readiness Tracker
**Date:** 17 December 2026
**Status:** Planning baseline only; no claim of engine verification.

## Authority and approval
- Theia-Story `feature/approved-quest-pipeline`: narrative canon and editorial acceptance.
- Theia-MMO: executable quests, runtime IDs, world content, server enforcement, persistence and tests.
- Covenant 1–80: narrative approved; engineering handover drafted.
- Dominion 1–80: narrative approved; engineering handover drafted.
- Neither faction is gameplay- or alpha-certified.

## Coverage schema
One row per canonical quest or distinct racial variant. Required columns:
Faction | Race/variant | Level band | Canonical ID | Story source path+revision | Engine ID | Engine path | Mapping confidence | Status | Dependencies | Optional | Dialogue | Journal | Persistence | World NPCs | Test ID | Evidence | Owner | Blocker.

Status vocabulary: **unmapped**, **implemented-unverified**, **partially-implemented**, **missing**, **tested-pass**, **tested-fail**, **blocked**. Never mark missing solely because an initial search did not find a quest. Treat overlapping generated content and fixtures as non-additive until deduplicated.

## Workstreams and exit tests
| Workstream | Covenant | Dominion | Required evidence |
|---|---|---|---|
| 1–20 racial starters | Audit pending | Audit pending | Four race paths per faction, stable IDs and objective checks |
| 20–40 capital journeys | Audit pending | Audit pending | Capital visit routes, race-specific dialogue and unlocks |
| 40–80 shared narrative | Audit pending | Audit pending | Reconciled executable IDs and faction variants |
| Optional branches | Audit pending | Audit pending | Skip paths never block required chain |
| Dialogue/journal | Audit pending | Audit pending | Conditional knowledge, retry, turn-in, persistence |
| Canon events | Audit pending | Audit pending | Q097, Q115, Q143, Q149, Q156, Q169, Q174, Q176–Q184 |
| Finale reports/homecomings | Audit pending | Audit pending | Independent reports and all race endings |
| Full alpha regression | Not certified | Not certified | Server traces, save/load, reconnect and evidence |

## Initial known observations (not current audit certification)
Earlier limited inspection found quest registry, lifecycle, dialogue and journal systems in theia-mmo; six Covenant zone quests were compared with Human Q001–Q014. The initial search did not establish full Q092–Q184 executable coverage. Do not extrapolate absence across all generated packages or branches.

## Safe implementation workflow
1. Inventory all branches/packages, generated playtest content, fixtures and runtime registries in theia-mmo.
2. Match canonical story IDs by semantics, not title alone; deduplicate existing definitions.
3. Record discrepancies with source references, preserve functioning mechanics and compatible side quests.
4. Implement gaps in small commits with regression tests; never overwrite working content on an unverified match.
5. Return only genuine canon conflicts to Theia-Story for editorial decision.
6. Publish per-quest coverage and alpha readiness evidence from the MMO repository.

## Initial blockers to track
- Full executable quest coverage unverified for both factions.
- Stable ID and migration equivalence unverified.
- Persistent death, evidence, irreversible Veilbreaker and finale flags unverified.
- Optionality, Kel'vari consent, level-80 gate and per-race homecoming tests outstanding.
- Exact identities/locations for some Dominion working assignments remain open.

## Handover instruction for MMO implementation agent
Read both faction engineering handovers and approved narrative summaries from Theia-Story. Treat story as canon and MMO as implementation authority. Audit before changing code, report equivalence and missing requirements, then implement and test incrementally. Do not claim alpha readiness without reproducible test evidence.
