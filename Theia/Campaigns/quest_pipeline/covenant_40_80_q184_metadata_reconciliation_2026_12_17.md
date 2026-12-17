# Covenant 40–80 — Q184 metadata reconciliation checkpoint (17 December 2026)

**Status:** Editorial metadata repair completed and verified on feature/approved-quest-pipeline; no gameplay implementation or full campaign sign-off.

## Correction
Updated Q184's `race_variants` narrative summary in Human_1_80_Current_Quest_Authoring_Manifest.json to identify the established homecoming contacts:
- Human — Elara in Millhaven; Anwen, Brenna and Darian as familiar community figures.
- Aelari — Talan at Maerin's orchard fence in Boughstead; orchard walk optional after quest completion.
- Dwarven — Torven at the reclaimed hold's public entrance in Orndal.
- Korrath — Urodan at an established First Highlands gathering place.

## Verification
Re-fetched and parsed the JSON after the commit; the Q184 `race_variants` summary matches all four corresponding homecoming sections in Human_80_Finale_NPC_Dialogue_Scripts.md. Q184 still requires Q183. The `turn_in_npc.stable_id` remains null and the contact still requires verification, correctly preserving the runtime actor-binding boundary. No quest stages, IDs, reward structure or completion conditions changed.

## Remaining editorial sign-off boundaries
The prior conditional dialogue audit still limits confidence in journal/UI labels, interrupted/retry branches and per-race shared acknowledgements outside Q184. Existing first-pass scripts Q092–Q168 and Q170–Q182 need explicit acceptance as editorial baseline or targeted revision, followed by a final cross-file semantic review. Q169/Q183 and all four Q184 homecomings already have their targeted editorial baseline approvals.

**Conclusion:** The specific Q184 stale-metadata issue is closed. Covenant 40–80 as a whole is not yet signed off.
