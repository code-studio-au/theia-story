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


## 15 December — follow-up after homecoming approval

This section supersedes the earlier issue status where explicitly noted; earlier findings remain historical audit evidence.

- **Q184 resolved for narrative:** all four Dominion homecomings and confidentiality-safe dialogue are creator-approved; see the latest decision ledger and finale scripts. Both independent Q183 acknowledgements remain required.
- **Father speaker correction:** Human Q067/Q070/Q072 now use Father; Q071 uses Father and Brynja. Retain equivalent Dominion engineering support and Q097 identity reveal. Other faction-specific staging remains open.
- **Q176/Q181:** shared confrontation and sequencing draft created; locked death/inversion order preserved. New spoken exchange still needs approval and integration; no completed cinematic asserted.
- **Cast and political authority:** supporting cast register is a proposal; High Ruler identity/continuity, exact delegated authority and candidate assignments remain unapproved.
- **Q106 proposed evidence route:** obtain independently preserved, authenticated copies of Edric's correspondence via the custodians' authorized evidence channel, not a friendly visit to Valecrown. Establish provenance and chronology independently. Source custody and acquisition challenge remain open.
- **Q108 proposed evidence route:** commission a limited inquiry into a compromised restricted Dominion records site; recover suppressed original orders and escape hostile conspirator-controlled security, not automatically hostile loyal Dominion soldiers. Preserve independent copies and corroboration. Site, authority and encounter specifics remain proposals requiring review.

### Editorial prerequisite contract

Use the shared Q references for narrative reasoning only. All four racial routes require their own completed homeland campaign, the High City opening, Minor Resonator shutdown and report, own briefing, three foreign capital completions and four evidence sets before DC-M01–05. Then require equivalent Q066–091 progression before Q092; Q066 grants associate access, not DC-M05. Preserve independent Kel'vari permission before the gate crossing.

The canonical 87-main-quest chain Q092–184 has no mandatory dependency on the six regional optional quests in the legacy dependency reference. Do not deploy HUMAN_Q completion flags as shared runtime identifiers.

All of Q159, Q168 and Q169 open after Q156 without additional hard character-level gates or Q157/Q181 requirements; legacy JSON lists 70/75/75 respectively and conflicts with locked decisions. Q159 additionally requires prior legitimate Kel'vari contact and Aru'ven's limited evacuation permission; Q168 requires ordinary regional access and specific permissions where applicable; Q169 requires ordinary regional access and restricted-site permission where applicable. Q169 at Q181 physical death: completed remains completed; new acceptance unavailable; accepted without authenticated conversation expires; accepted with conversation completed may finish outstanding custody only. Never grant completion automatically. Q174 finale authorization requires level 80 and readiness; Q175 cannot bypass it. Q176 and Q181 turn in to Sera after all objectives. Q183 requires two separate durable acknowledgements; Q184 requires Q183 complete and selects only the player's race.

### Checks and limits

Four simplified main-chain traversals from Q091 passed without optional quests; the same legacy graph was evaluated for each race, not independent runtime routes. Sixteen small Boolean/state-table sanity checks for Q169 accepted/conversation/death cases, Q184 report combinations and level-79/80 finale readiness matched the modeled expectations; these are illustrative editorial checks, not independent engine tests, and Q169 completed-state preservation is a separate mandatory rule. No runtime validation, XP simulation, or physical route validation performed. Existing JSON unchanged under the Markdown-only scope.

**Remaining before narrative sign-off:** confirm High Ruler continuity and supporting cast, approve Q106/Q108 evidence-route proposals and shared Q176 wording, then integrate approved changes. Exact map, placements, XP, runtime identifiers and production implementation may remain separately open. No game assets changed.

### High Ruler approval — 15 December

Draven Korr is creator-locked as the current Orc Dominion High Ruler and the same brother of the murdered Great Clan delegate. Q117's first-person account is now supported. Remaining approval scope is supporting cast, delegated authority, Q106/Q108 evidence routes and Q176 proposed dialogue. This supersedes the earlier unresolved identity/continuity status; no runtime or game asset changes.

### Supporting cast and evidence routes approved — 15 December

Creator approved the named supporting cast in the register and explicitly locked Q106/Q108. The clandestine authenticated-copy route and compromised Dominion archive route are now narrative decisions, not open approval issues. Exact custody, permissions, archive sites, deployment, specific escort selection, delegated representative and encounter mechanics remain open. The Q176 shared confrontation wording remains the outstanding explicit narrative approval; integration and final review follow. Historical audit findings above retain their original context. No runtime or Covenant changes.

### Shared Q176 confrontation approved — 15 December

Creator explicitly locked the six-line pre-combat dialogue. The approved exchange has been incorporated into both faction finale scripts and the common key-scene and cinematic references. This closes the prior explicit dialogue approval issue; remaining work includes integrating other approved cast assignments, checking shared handoffs and completing final narrative review. Exact staging, runtime prerequisites and gameplay implementation remain open. No canonical outcomes or game assets changed.


### Consolidation and homeland cross-check — 15 December

Verified five cast/handoff integration commits ending at e2de7441cb7be3ee7b500f8cd19a1bebe9f356cb. Fresh scan of six Dominion dialogue files: 93 distinct Q092–184 headings, no omissions or duplicates; no early spoken Nhal name in Q092–136, first reveal retained at Q143. Q111 escort identity remains a specific deployment choice: Commander Bram Oakfoot is a suitable candidate under the approved civilian-protection remit, not a newly locked assignment. Q083/Q183 delegated political speaker and site remain open; Draven Korr retains authority.

Cross-checked all four homeland catalogues against their NPC registers by editorial ID and exact title: Orc 60 (42 main/18 optional), Vaelari 48 (30/18), Vorrath 55 (37/18), Halfling 58 (40/18). Total 221 (149/72), no missing, extra or duplicate catalogue IDs and no title mismatches. This does not approve Orc contact assignments or establish executable dependencies. VA-M09 catalogue says present evidence to Therion; register assigns Letharis as offer and turn-in. Preserve both approved roles pending clarification: proposed staging is Letharis as quest contact with evidence presented to Therion as a scene/objective. No change to approved catalogue or register yet.

Reviewed 20–40 route framework and summons/briefings: each race uses own homeland completion, own evidence briefing and three foreign capitals; four evidence classes converge before DC-M01–05; Q066 remains Sera's Guardian reveal and Q097 the Father identity reveal. Existing 61-concept dialogue pass and logical checks are recorded in Dominion_20_40_Authoring_Pass.md. Homeland arcs remain local, Ghorund and Zharok ultimate fates open, Letharis and Tovin remain allies, and no fourth Orc clan or new Conclave connection introduced. Detailed homeland dialogue, Orc contacts, VA-M09 staging, remaining named deployments and exact access are not certified by this structural review. No game assets or runtime data changed. Narrative baseline is structurally consistent at this scope; full sign-off remains pending these editorial dispositions and dialogue review.
