# Covenant Q100/Q101/Q115 conditional-state requirements — 17 December 2026

**Status:** Editorial/authoring requirements documented; runtime behaviour NOT verified or approved. Scope: Covenant shared campaign, no gameplay changes.

## Q100 — The Cost of Keeping Quiet (optional)
- Availability: Q092 completion establishes supervised archive access. The endangered-custodian route also requires its own authorized route disclosure before route/location details become player-visible.
- Persist independently: request accepted, route authorization disclosed, custodians protected, restricted report delivered, and quest completion.
- If skipped: Q102 and the main campaign remain accessible through their existing mandatory prerequisites. Do not disclose restricted enclave locations through journal hints before authorization.
- If defense fails or session disconnects: reset only the active defense/escort encounter; preserve prior access authorization and verified progress. Avoid duplicate rewards or duplicated completion.

## Q101 — Two Histories (optional)
- Availability: Q092 completion; no requirement for Q100.
- Persist independently: first account read, second account read, differences recorded, completion. Allow accounts in either order.
- If skipped: Q102 remains accessible; the optional comparison is not required evidence for the mandatory Delegation case.
- If interrupted: retain verified account receipts; journal must not assert a resolved historical verdict.

## Q115 — The Witness Vault (mandatory)
- Prerequisite: Q114 completion; solo-accessible encounter.
- Persist separately: instance entry/checkpoint, protected witness/captive outcomes, permanent Su'vareth defeat, recovered contingency orders, and completion.
- Recovery: failed combat/re-entry cannot undo previously saved witness protection or authenticated evidence. Do not mark Su'vareth dead until the authoritative boss outcome; after death do not respawn her as a living canonical actor for retry. Orders may be recovered after the encounter without rewriting its outcome.
- Q116 unlock requires Q115 completion, including the required evidence receipt; contingency orders continue after Su'vareth's death, not because she survives.
- Journal and dialogue must distinguish boss defeat, rescue, and evidence custody; each update should be idempotent.

## Cross-file review notes
- Q118 introduces the modern Veilbreaker operation and actionable Anchor lead, not its complete mechanism.
- The dependency JSON is a **derived editorial reference, not executable quest logic**. Its prerequisite strings cannot prove runtime permissions, stage persistence, replay, UI visibility, or journal implementation.
- Validate in runtime later: skip Q100/Q101; access denied before permission; fail/retry defense; disconnect after each durable receipt; die before/after Q115 boss defeat; re-enter instance; collect orders; duplicate interaction; complete Q116; verify journal and rewards.
- Editorial status: approved dialogue unchanged; no claim of tested runtime behaviour; Covenant 40–80 final sign-off pending.
