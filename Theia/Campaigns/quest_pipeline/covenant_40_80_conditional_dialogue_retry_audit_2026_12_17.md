# Covenant Q092–Q184 — Conditional dialogue retry audit (17 December 2026)

**Status:** Repository lookup retry succeeded. Targeted source-level conditional-text audit; not an exhaustive runtime/UI inspection.

## Files re-fetched
Human_35_45_NPC_Dialogue_Scripts.md, Human_45_55_NPC_Dialogue_Scripts.md, Human_55_70_NPC_Dialogue_Scripts.md, Human_70_80_NPC_Dialogue_Scripts.md, and Human_80_Finale_NPC_Dialogue_Scripts.md on feature/approved-quest-pipeline.

## Confirmed conditional text
- **Q169:** Explicit journal outcomes distinguish Oth'varen conversation completed before death (custodial preservation may continue) from conversation unfinished at death (quest expires). No post-death substitute interpretation, new acceptance, or automatic completion. Superseded transport survey is clearly archived.
- **Q183:** Distinct in-progress journal text for neither report delivered, only Kel'vari outstanding, and only Covenant outstanding. Two independent durable acknowledgements are required; skipping or reconnecting must not erase them.
- **Q184:** Aelari orchard walk is optional *after* turn-in; Dwarven forge visit optional; Korrath no compulsory ritual. Both Q183 reports gate the shared homecoming.

## Finding and remaining gap
No contradiction found in the explicitly authored Q169/Q183/Q184 conditional texts. The earlier Q092–Q157 dialogue files contain quest conversations but **no matches for these explicit optional/in-progress/retry markers** in this targeted scan. That is not proof conditional states do not exist elsewhere (e.g., manifest or UI), and cannot be treated as full branch coverage. Review objective journals, speaker labels, skipped-option handling and per-race acknowledgement variants separately before unconditional sign-off.

No quest objectives, canon, or engine code changed.
