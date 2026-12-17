# Dwarven 1–20 — dialogue and continuity review (2026-12-17)

**Status:** source-level review complete; editorial sign-off pending targeted clarification. No canon changed.

## Sources
- `Dwarves_1_20_Campaign.md`: 24 main quests with offer and completion dialogue; 16 optional quest descriptions.
- `Dwarves_1_20_Optional_NPC_Dialogue_Scripts.md`: 16 optional quest entries with offer and completion lines, marked WORKING.
- `Covenant_20_40_Shared_Campaign.md`: Q035–Q047 shared opening and Dwarven route through Sylvaren, Valecrown and Drom Kar.

## Coverage and dependency findings
- All 24 main quests have explicit predecessor chains (M01 starts the campaign; M02–M24 each require previous main quest) and named offer/turn-in characters.
- All 16 optional quests have offer and completion dialogue in the supplement. The mixed `DW-D-S*` and `DW-K-S*` identifiers are preserved as written; these IDs are unique within the zone/quest listing but not reliably interpretable as zone prefixes. Do not renumber without an explicit migration plan.
- Optional quests have level/zone availability, not main-chain prerequisites. Q035 shared opening does not cite any Dwarven optional quest prerequisite. Exact runtime transition is still to be authored.

## Three continuity issues requiring editorial clarification
1. **Bromund's two hearings (M16/M17):** M16 can be a preliminary arrival report, M17 the formal witness hearing and investigation authority. Existing text supports that reading; explicitly distinguish them in stage summaries to avoid a duplicate report.
2. **Borin's rescue (M22):** Borin offers M22 while M22's objective says to rescue trapped Borin. The scene can work only if Borin gives the rescue order before becoming trapped, or another character becomes the offer NPC. This is a genuine timing ambiguity; do not declare resolved without an edit.
3. **Prisoner identity (M14/M22):** M14 frees missing prospectors; M22 frees prisoners from the later occupation and rescues Borin. Clarify that these are distinct captives; otherwise players could infer a repeated rescue of the same people.

## Canon continuity
- Deepsteel is explicitly nonmagical; Dagna's testing and Torven's craftsmanship establish its material identity.
- Varek claims verbal authority but no document proves it. His employers remain unknown, he dies at M23, and the local operation ends.
- Torven's Orndal decision, later volunteer role and homecoming are consistent.

## Dialogue/state review still needed
- Optional supplement lines are marked WORKING; editorial approval needed for their exact wording.
- Validate NPC lines after M14 and M22, especially Borin's whereabouts, and after M16/M17 concerning Bromund's knowledge.
- No executable Dwarven dialogue state graph was checked.

## Disposition
Narrative coverage: complete in source (24 main, 16 optional).
Structural source ordering: consistent.
Confirmed blocking issue: M22 offer-versus-entrapment timing requires editorial resolution.
Potential clarity improvements: M16/M17 and M14/M22 distinction.
Runtime implementation: deferred to Theia-MMO.
