# Covenant Q119–Q157 — Detailed dialogue verification (17 December 2026)

**Status:** Source-level dialogue coverage and revelation check completed; editorial acceptance and runtime testing remain separate.

## Sources and coverage
Located the actual Human dialogue files, correcting the earlier readiness assumption that the full pack had not been found:
- Human_45_55_NPC_Dialogue_Scripts.md covers **Q119–Q128** (10 sections).
- Human_55_70_NPC_Dialogue_Scripts.md covers **Q129–Q157** (29 sections).
Together these contain a named quest section for **all 39 Q119–Q157 quests**. Both source files remain labelled Needs Review / first-pass; presence does not establish complete performance, branch or implementation readiness.

## Dialogue findings
- Q119: Sera receives Oth'varen's Veilbreaker lead but declines to define its purpose without independent evidence.
- Q125: Tarek explicitly rejects the false idea that Anchors imprison the Seven; Q128 prepares the expedition, not the final assault.
- Q129: signed Warden orders identify Khor'vun, without claiming his full plan is understood.
- Q134: Sera identifies the interrupted **local branch**; Q135 compares unaffected Anchors and concludes the wider operation continues. The two scenes have distinct tactical and strategic functions.
- Q137–139: Vaer'uun's history is investigated without using Nhal's name in the reviewed player-facing excerpts.
- Q140: Vaer'uun offers a verifiable destination while manipulating the player's distrust. Q142: Oth'varen admits omission, not complete innocence.
- Q143: Sel'ora first names **Nhal** from independent preserved sources; Q145 Vaer'uun acknowledges knowingly serving him and dies permanently.
- Q149: Keeper's deliberate concealment is established through records; Q150: Guardian's recorded testimony places his discovery **after** the Binding; Q151: Oth'varen explains the Binding, Shroud and distinct Anchor network.
- Q155: the cutoff threshold has already passed. Q156: Khor'vun dies but the Veil is gone, Binding dissolved and Seven freed; Shroud begins fading. Q157: Aru'ven describes the **ongoing** recession and independent Kel'vari future.

## Important editorial nuance
The Q155 line “the sequence may no longer be reversible” is less definite than the canonical fact that the irreversible threshold has already passed. The immediately preceding Q155 response states the threshold clearly, and Q156 resolves the outcome correctly. Recommend tightening that one aftermath line at the next dialogue polish pass to remove any implication that successful shutdown remains possible. This is a **wording improvement**, not a confirmed contradiction in the combined scene.

## Remaining acceptance conditions
1. Review all Q119–Q157 optional and conditional branches, journal/object/tooltip/speaker-label spoilers (especially before Q143), and per-race acknowledgements. This pass checked the quest-section inventory and key dialogue continuity, not every UI string.
2. Explicit editorial acceptance of these first-pass source scripts; do not silently relabel them approved.
3. Formal approval or revision of Human/Aelari Q184 wording, Q169 working speech and Q183 working speech.
4. Final cross-file consistency check and sign-off, with executable dependencies and persistent story state tested separately in Theia-MMO.

**Conclusion:** The previous 'missing dialogue pack' blocker is resolved: Q119–Q157 dialogue exists in two known files and the reviewed key lines follow canon. Full dialogue sign-off is still pending.
