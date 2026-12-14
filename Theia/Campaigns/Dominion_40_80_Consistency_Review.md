# Dominion 40–80 narrative consistency review

**15 December 2026 — editorial review, not sign-off or runtime validation.** Scope: [adaptation register](Dominion_40_80_Shared_Campaign.md), six Dominion dialogue chapters, [canonical campaign](Human_1_80_Canonical_Campaign.md), [legacy dependencies](Human_1_80_Quest_Dependencies.json), creator decisions.

## Static checks

- 93 dialogue headings, 93 unique; complete Q092–184 coverage: PASS.
- Legacy dependency reference classifies 87 main quests and 6 optional quests (Q093, Q100, Q101, Q159, Q168, Q169). Traversal from Q091 using main quests alone, treating legacy flags as editorial references: PASS; no missing predecessor in this simplified sequence. This does not validate stage prerequisites or runtime IDs.
- No spoken Nhal reference in the first three dialogue chapters before Q137: PASS. Q137–142 reviewed in prior chapter pass; Q143 first explicit name.
- Q097 Father identity, Q115 Su'vareth death, Q145 Vaer'uun death, Q156 Khor'vun death/Veil/Binding/release, Q176 Thes'var death, Q181 Oth'varen death and final inversion retained in scripts. Q183 two reports and Q184 one racial conversation/reward retained. Q169 superseded survey excluded; current custody/expiry script retained.

## Issues and disposition

1. **Runtime blocking:** legacy HUMAN_Q flags cannot gate shared Dominion progression; source warns they are non-executable. Establish faction/race-aware shared identifiers and migration, not a global text rename. Q169 legacy minLevel 75 conflicts with explicit no additional hard level gate; locked decision takes precedence. Q159/Q168 locked conditions need explicit stage mapping. No runtime modifications authorized.
2. **Homecoming confidentiality:** Orc and Vaelari player lines name Oth'varen; Halfling Tovin assumes knowledge of his death. Proposed replacements for approval: Orc “Someone held the line so the rest of us could come home.” Vaelari “Someone found an answer. It cost him his life.” Halfling Tovin “You look like someone who has carried a great deal. I'm glad you made it home.” Keep Vorrath wording. No public disclosure of confidential Guardian information; revise both draft copies together after approval.
3. **Father/Elder:** Father is Oth'varen's covert honorific until Q097; use Father in pre-reveal player-facing speech, Oth'varen afterward. Two homeland placements, one character, never two deaths. Existing earlier Covenant speaker conflicts require targeted reconciliation against creator decisions; this review does not claim those files fixed.
4. **Q106/Q108:** equivalent access to Edric correspondence and suppressed original security orders remains unresolved; preserve independent provenance and avoid hostile loyal Dominion guards or friendly Covenant access.
5. **Q117/Q127/Q183:** exact Dominion audience authority and supporting investigator/representative remain proposed. Distinguish alliance office from Orc clan authority; no new sovereign title or institution.
6. **Q176:** source finale dialogue lacks explicit pre-combat Oth'varen/Thes'var confrontation in this dialogue section; creator ledger calls for it. Check key-scene/cinematic scripts and reuse existing approved scene rather than invent a divergent one.
7. **Q181:** explicit scene blocking must show alignment holding while Oth'varen alive, physical death, then final inversion. Spoken aftermath alone cannot validate order. Q183 separate acknowledgements durable and idempotent; Q184 requires both.
8. **Access and production:** map, Guardian entry and exact NPC placement, additional branches, barks, XP and runtime tests outstanding. No cross-faction cooperation requirement, no new public gate, no new fragment lore.

## Conclusion

Complete first-pass coverage and simplified main-chain dependency check pass. Narrative sign-off remains pending homecoming approval and resolution of the issues above. No changes to Covenant scripts, canonical outcomes or game assets.
