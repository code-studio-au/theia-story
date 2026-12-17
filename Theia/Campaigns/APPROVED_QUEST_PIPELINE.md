# Approved quest pipeline — initial contract (working)

Status: **PROPOSED / NOT YET IMPLEMENTED**. This document is a review contract, not approval of any quest or a claim of working import.

## Authority and boundaries
- Theia-Story owns approved narrative and exportable quest content; Theia-MMO owns executable runtime, stable actor/action registry, migrations, and integration tests.
- Seed reconciliation from committed MMO baseline `1550d75d` (Seven Roads R9); never infer correspondence from title or quest number alone.
- Preserve creator-locked canon. Record conflicts for explicit decisions. Do not silently rename quest IDs or change existing game data.
- Editorial references such as Q001 are **not** runtime identifiers. An approved export requires an explicit reviewed crosswalk to the target MMO ID.
- Local/unpushed MMO changes are not part of this baseline.

## Quest lifecycle
- `draft`: narrative or runtime fields unresolved.
- `validated`: schema and deterministic story-state scenarios pass, with evidence and reviewer notes; not necessarily canon approved.
- `approved`: narrative review and decision authority recorded, and import compatibility checks passed. Only this status is export-eligible.
- MMO acceptance is a **separate** gate: importing, building, save migration and native integration tests must pass after export.

## Required record per quest
`story_ref`, `mmo_runtime_id` (explicit, not inferred), `source_commit`, `revision`, `status`, `giver`, `turn_in`, `prerequisites`, `ordered_stages`, `objective_evidence`, `dialogue_states`, `failure_recovery`, `review_evidence`, `approved_by`, `approved_at`, `export_schema_version`. Unknown fields stay null and block export when required.

## Simulation matrix
- Main-path completion and out-of-order objectives.
- Optional quest skipped, completed, abandoned and resumed.
- Missing prerequisite, repeat interaction, duplicate reward and wrong NPC.
- Branch selection, NPC knowledge/spoiler boundaries, race/faction variants.
- Death/retry, disconnect/reconnect, persisted quest evidence.
- Finale and handoff eligibility.
Results must be recorded as `pass`, `fail` or `blocked`, with fixture inputs and expected/observed outputs. Narrative simulation does not substitute for actual Rust tests.

## Export and safety
- Export only `approved` entries with resolved stable IDs, supported objective types and migration/version compatibility.
- Produce a deterministic manifest with content hashes and source commit, and reject missing references, duplicate IDs, unknown actions or unsupported objectives.
- No production import or modification to MMO from this Story-only branch.
- Existing test evidence may be reused only when matched to the exact quest definition and scenario; otherwise mark unverified.

## Initial review queue
1. Human Q001–Q004: unordered opening conversations, rescue evidence/retry, parcel inspection and recovery, wagon investigation.
2. Human Q022/Q025: distinguish mandatory and optional witness evidence; creator decision if narrative changes.
3. Human Q031–Q035: Elara turn-in, optional aftermath and race-specific handoff.
4. Remaining Human 1–20, then Covenant and Dominion, then shared campaign.

## Next implementation tasks
1. Inspect current MMO quest data format, importer, runtime IDs and migration rules.
2. Define machine-readable schema and crosswalk, plus schema validator and simulator fixtures.
3. Run fixtures against Story records; publish evidence and approval register.
4. Export a non-production sample and test import on a disposable MMO branch.
5. Seek creator approval where canon or dialogue outcomes change; never self-certify unresolved decisions.
