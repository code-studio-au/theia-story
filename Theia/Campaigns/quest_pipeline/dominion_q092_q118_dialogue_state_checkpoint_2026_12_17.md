# Dominion Q092–Q118 dialogue and conditional-state checkpoint — 17 December 2026

**Status:** source-level editorial findings; runtime, persistence and journal branches not certified.

## Dialogue and canon findings
- Q092: Sel'ora grants supervised archive access after the missing-copyist task; oldest testimony remains restricted. No premature Oth'varen identity reveal.
- Q093: optional records preservation, available only after Q092 archive access; skipping must not block Q094.
- Q097: Father explicitly identifies himself as Oth'varen, after the preceding evidence sequence.
- Q100: Thalira prioritises rescuing people over disclosure disputes. Restricted archive routes must remain permission-gated; quest remains optional.
- Q101: Sel'ora permits comparing conflicting histories without presuming one tradition is definitive; quest remains optional and must not block main progression.
- Q106: Brugha obtains independently authenticated copies of Edric's letters without friendly Covenant authority access.
- Q108: Brugha recovers orders from a compromised Dominion archive; do not turn loyal Dominion guards into default enemies.
- Q111: Bram Oakfoot is creator-approved primary escort contact (Q111 heading reconciled in commit `ba91acb`). Witness protection is unconditional on testimony.
- Q115: Su'vareth dies permanently; witness protection, her defeat and recovered contingency orders require independent durable state records. Current dialogue confirms death but alone does not prove those objectives persist.
- Q116: contingency orders survive Su'vareth's death; their provenance and follow-on actions remain available.
- Q117: Draven Korr accepts evidence of his brother's death without ending the faction war.
- Q118: Veilbreaker is introduced as a modern operation without disclosing its complete mechanism.

## Implementation requirements still unverified
1. Server-authoritative prerequisite and access gates for Q092, optional Q093/Q100/Q101, and mandatory progression.
2. Independent objective/journal flags for Q115 witnesses, Su'vareth defeat, and contingency orders.
3. Skip, interrupted dialogue, retry, logout/reconnect and repeated turn-in behavior.
4. Secure evidence custody and quest availability after relevant NPC or world-state transitions.
5. Faction-specific Q106/Q108 NPC access, stealth/security and no friendly Covenant contact.
6. Dialogue branch-level review beyond current offer/player/response/completion coverage.

## Next
Review Dominion Q119–Q157 for Warden and Anchor revelation boundaries, Keeper concealment and Veilbreaker irreversible activation. Preserve prior approvals and avoid claims of gameplay certification.
