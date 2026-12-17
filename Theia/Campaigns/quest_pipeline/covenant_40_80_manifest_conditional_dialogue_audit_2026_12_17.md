# Covenant 40–80 — Manifest versus conditional dialogue audit (17 December 2026)

**Status:** Source-level comparison completed; NOT executable quest validation or full editorial sign-off.

## Source
Fetched and parsed Human_1_80_Current_Quest_Authoring_Manifest.json (184 quest entries, schema version 1, explicitly non-executable) and compared selected conditional story gates with active Q169/Q183/Q184 dialogue and canonical finale.

## Confirmed alignments
- Q159 and Q168: optional quests each have Q156 prerequisite, no inferred extra minimum-level gate; individual stage objectives cover the permitted aid/survey work.
- Q169: five ordered stages — investigate, recover journal, authenticate, speak with Oth'varen, preserve original with custodians. Authoring availability explicitly keys cutoff to Q181's physical-death objective; conversation completed before death permits only remaining custody, otherwise accepted quest expires; completed quest stays recorded. Matches active conditional journal text.
- Q174: final authorization stage explicitly requires level 80; preceding readiness stages are not automatically gated by a minimum-level value.
- Q181: five stages place alignment hold while Oth'varen lives, physical death, then final inversion and Nhal identity fracture in the correct order.
- Q183: four stages include separate Sel'ora/Aru'ven and Mara/Corven reports, then aftermath and continued war. The two independent report acknowledgements are specified in source dialogue; the manifest's ordered stages do not themselves prove independent durable state or allow both visit orders.
- Q184: Q183 prerequisite, shared four-stage homecoming; no second reward or optional orchard walk is defined as mandatory.

## Concrete editorial metadata discrepancy
The manifest's Q184 **race_variants** summary still says Dwarf/Aelari/Korrath homeland contacts are 'to be bound when racial campaigns approved'. This is stale relative to the approved narrative homecoming choices and current finale dialogue: Aelari Talan at Maerin's orchard fence in Boughstead, Dwarven Torven at Orndal reclaimed hold, Korrath Urodan at First Highlands gathering place. This is an **editorial metadata drift**, not a demonstrated runtime contradiction. Recommend updating only the narrative race_variants summary, leaving stable actor IDs and exact world bindings unresolved.

## Limits
The comparison does not exercise objective-level event emission, optional acceptance, recovery, persistence, race-dependent actor IDs, localization or UI spoiler labels. The manifest remains non-executable; no gameplay changes are implied.

## Next
Reconcile the stale Q184 editorial race_variants summary to already-approved homecomings, then review remaining dialogue and manifest branches for explicit acceptance and final source-level sign-off.
