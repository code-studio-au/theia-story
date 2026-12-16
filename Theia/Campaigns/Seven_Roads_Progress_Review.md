# Seven Roads • progress tracker review

**17 December 2026 · Evidence review only** · [Map](../Atlas/Seven_Roads/README.md) · [Residents](../Characters/Seven_Roads_Roster.md) · [Journal](Seven_Roads_Playtest_Quests.md)

The [public tracker](https://theiaonline.com/progress/) at website revision `2404a54` showed **2/24** for world population. The [Seven Roads update](https://github.com/code-studio-au/theia-website/commit/428de32a992506730d46f40192dbeda6cc457051) corrects test coverage to **6/24 (25%)**. The provisional milestone percentages are unchanged. The original [implementation snapshot](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/src/data/implementation-progress.json#L11-L17) and [browser test](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/tests/progress.spec.ts) both used the earlier baseline. The [milestone criteria](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/docs/MILESTONE_CRITERIA.json#L3-L7) require a fresh assessment before publishing any new gate percentages. This review changes no score, gate, approval or campaign ID.

## Coverage and milestone evidence

| Measure | Evidence | Recommendation |
| --- | --- | --- |
| Populated homeland test settings | Millhaven, Stoneford, Valecrown, Orndal, Boughstead in Greenward and Ridgewatch in Canopy Marches | Under the existing test-population measure, **6 of 24 (25%)** have a populated hub. Name the unit explicitly. Counting all seven regions would include a frontier outside the 24-homeland list. |
| Alpha geography | Millhaven, Stoneford and Valecrown have placed NPCs and local jobs. Tidehold has a [place brief](../Atlas/Places/Tidehold.md) and story handoff, with no matching R9 hub, contacts or journal journey. | **Three of four locations represented** describes geography only. Keep the fourth location mandatory. |
| Playtest content | 147 named sites including 107 stops and 21 hostile camps, 212 dialogue contacts, 32 quests. | Add counts to the implementation notes. Keep the 369 homeland concepts, 738 contact assignments and 119 shared references on their existing narrative bases. |
| Progress bars | Seven narrative and eight implementation totals agree with the Alpha flags. No gate is marked complete. | Keep the existing 4/7 world-population checklist distinct from 6/24 test coverage. Neither establishes a completed Alpha. |

**Public summary**

> Six of 24 planned homeland settings now have a populated hub in the playtest. A seventh region covers the frontier. The build includes 212 residents with dialogue, 32 journal quests and 21 enemy camps. Three of the four locations required for the Human Alpha route are represented. The route through Tidehold still needs to be built and tested end to end.

Keep the individual roster, encounter clues, plot outcomes and editorial conflicts in the story project. The [site update guide](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/docs/DEVELOPMENT_PROGRESS.md) calls for public aggregate evidence. The updated narrative summary labels the eight races as planned. The [page](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/src/pages/progress.astro#L36-L42) previously dated both tabs from the narrative snapshot alone. The updated page shows separate dates when the snapshots differ and reserves the homeland unit for the population metric.

## Review against the locked scopes

The numbers below reproduce the draft website checklist. A new playtest placement can support an existing check without closing a missing one. The [Covenant sign-off](Covenant_Narrative_Signoff.md), [level 20 transition](Covenant_20_40_Authoring_Pass.md) and [Dominion review](Dominion_17_December_Editorial_Review.md) distinguish narrative coverage from execution.

### Narrative and lore

| Area | Current Alpha evidence | Review against R9 |
| --- | --- | --- |
| World history & lore | 4/6 · 67% | Local terminology and name collisions now have a review. Verify player-facing text across the missing part of the route, including Tidehold. |
| Racial campaigns | 4/6 · 67% | The Human route and ending have documentary support. Reassess the documentation row separately from playable sign-off. |
| Homeland quest authoring | 3/6 · 50% | Three title matches. None has an assigned ID in the editorial manifest. Reconcile the actions and prerequisites before importing. |
| Named quest NPC development | 3/6 · 50% | Check the placed actors against all Alpha roles. The 212 speakers include townsfolk, work crews and role labels. They cannot be added to the 110 named homeland contacts or 31 profile documents. |
| Homeland dialogue authoring | 3/6 · 50% | R9 has 734 dialogue nodes. These supply local conversations. Test the actual offer, in-progress, branch and completion states for the Human route. |
| Zone design | 4/6 · 67% | All three Human homeland hubs are represented. Physical arrival, access and story continuity at Tidehold remain open. |
| Shared campaign | 3/6 · 50% | The Human closing report, racial completion condition and summons have sources. Reassess the transition documentation row without granting a playable handoff. |

### Implementation

| Area | Current Alpha evidence | Review against R9 |
| --- | --- | --- |
| World population | 4/7 · 57% | Three required locations have populated hubs. A four-location travel and quest run through Tidehold with saved state remains open. |
| Quest engine & content | 4/7 · 57% | 32 journal definitions, 14 prerequisite edges and 22 areas provide evidence. A complete mapping and an accepted Human run remain open. |
| NPCs & dialogue | 4/7 · 57% | 212 placements, 31 explicit quest participants and one vendor catalogue. Validate the missing campaign roles and branches at the relevant stages. |
| Combat & character systems | 4/7 · 57% | Camp patrols and the Sidekick sword sequence have scoped evidence. They leave encounter balance and level 1–20 progression open. XP tuning remains deferred. |
| Multiplayer & persistence | 4/7 · 57% | Server and client population agreement supports the existing foundation. Check two players through the route, reconnect and restart with quest and character state intact. |
| Zone editor & authoring | 4/7 · 57% | The road, approach and export checks now cover a larger world. Confirm a repeatable four-location export and handoff. |
| Client, interface & launcher | 4/7 · 57% | The Linux 0.1.0.16 upgrade and tester feedback support distribution. Verify each supported target from installation through the complete route. |
| Playtesting & release readiness | 3/7 · 43% | Individual checks passed. A supported-target end-to-end run, blocker disposition and an explicit go/no-go decision are outstanding. |

### Beta and Release

**Beta** requires every race through level 40, including the faction and foreign-capital routes, multiplayer and persistence. The six represented homeland settings span three Covenant peoples. This package cannot establish the eight playable routes or the shared transitions. The campaign documents can establish intended travel and first-pass dialogue. Beta still needs per-route and systems evidence.

**Release** covers the full 1–80 experience, shared 40–80 progression and launch readiness. The detailed requirements remain subject to review. The website has proposed category descriptions for Beta and Release, with no scored subchecks for those phases. Do not extrapolate the Alpha fractions.

## Human route comparison

The [editorial manifest](Human_1_80_Current_Quest_Authoring_Manifest.json) and [dependency reference](Human_1_80_Quest_Dependencies.json) agree on titles and direct quest prerequisites for Q001–Q036. These 36 entries have 144 planned stages and 144 planned objectives. All 36 runtime IDs remain unassigned in the manifest. Comparing all 184 titles with all 32 journal titles gives **three exact matches**. These are the [adaptations](Seven_Roads_Playtest_Quests.md#relationship-to-the-campaign). A matching name, clue, set or NPC alone earns no completion credit.

The Human homeland has 19 main and 15 optional entries. The main route follows Q001–004 → Q009–013 → Q018–022 → Q027–031. Q031 finishes with Elara in Millhaven after Aldren’s commission. Q032–034 are optional. Q035 checks the appropriate homeland finale separately from ordinary quest prerequisites. Q036 follows it in Tidehold. The last two rows show the documented level 20 transition for review. The exact final acceptance action in Tidehold remains to be confirmed against the locked geographic requirement.

The contact column follows the manifest. The [Human register](../Characters/Human_1_20_Zone_NPC_Register.md), [early scripts](Human_1_10_NPC_Dialogue_Scripts.md) and [capital scripts](Human_10_20_NPC_Dialogue_Scripts.md) carry additional working assignments. For example, Q012 uses a role label in the manifest and Clerk Rowan Beck in the script. Q013 uses the clerk for a referral, with completion through Elara. Do not bind the Millhaven villager by first name.

### Millhaven

| Editorial quest | Path | Requires | Manifest contact | R9 comparison |
| --- | --- | --- | --- | --- |
| Q001 · Before the Next Caravan | Main | — | Elara | Brenna appears. The opening with Darian, Anwen and Elara is absent. Alden introduces a courier story. |
| Q002 · The Road Patrol | Main | Q001 | Darian | Wolf hunting exists. The predator signs, delayed worker and protection sequence are unbound. |
| Q003 · What the Healing House Needs | Main | Q002 | Anwen | The parcel, treatment and healer handoff have no corresponding job. |
| Q004 · The Missing Wheels | Main | Q003 | Brenna | Brenna and the caravan wreck are placed. The First Load checks a granary and turnout, with no survivor interview. |
| Q005 · The Fence at Dawn | Optional | — | Elara | Farm lanes are accessible. The fence repair and livestock defence are absent. Reconcile Martin Hale and Elara’s roles. |
| Q006 · Seed Before Winter | Optional | — | Tomas | Thimble Farm has missing seed in conversation. The levy ledger and requisition are absent. |
| Q007 · A Cart That Can Move | Optional | — | Heddan | Axle Bend and other wrecks are scenery. No Heddan repair sequence appears. |
| Q008 · The Healer's Ledger | Optional | — | Anwen | The two patient accounts, herbs and healer’s record are absent. |

### Stoneford and Greyfall

| Editorial quest | Path | Requires | Manifest contact | R9 comparison |
| --- | --- | --- | --- | --- |
| Q009 · An Unusual Buyer | Main | Q004 | Elara | No Iven Rusk evidence sequence. A named camp bounty grants no case evidence. |
| Q010 · A Seal Without a Name | Main | Q009 | Elara / Heddan | Bram’s letter mentions a seal. It supplies no workshop comparison or Q010 evidence. |
| Q011 · At the River Crossing | Main | Q010 | Brenna | **Adaptation.** Brenna offers after The First Load. Check Evin and the far yard, then return to Nera. No join-caravan stage. |
| Q012 · Three Books | Main | Q011 | Mara's local correspondent | **Adaptation.** The correspondent accepts three interactions. The discrepancy selection is absent. Reconcile the clerk’s identity. |
| Q013 · The Office After Edric | Main | Q012 | Elara | Perrin discusses a second destination. The authorised interview, payment copy and Elara’s introduction remain unbound. |
| Q014 · The Quarry Bell | Optional | — | Joss | **Adaptation.** Joss requires the yard job. The outdoor watch, wolves and loading shed replace the cave and recovered tally. |
| Q015 · One Bridge, Two Claims | Optional | — | Stoneford reeve | A stone bridge and two busy banks are present. No competing claims or repair choice. |
| Q016 · The Warehouse Night Watch | Optional | — | Brenna | The warehouse and Nera are present. There is no night patrol and tool recovery. |
| Q017 · The Long Way Home | Optional | — | Elara | Elowen’s escort leads to the ancient tree. The returning supply caravan is a different journey. |

### Valecrown

| Editorial quest | Path | Requires | Manifest contact | R9 comparison |
| --- | --- | --- | --- | --- |
| Q018 · An Investigator's Standard | Main | Q013 | Mara | The witness-copy trip leads to Lysa. No Mara Thorne authentication and restricted inquiry authorisation. |
| Q019 · Dates in the Register | Main | Q018 | Lysa | Lysa is present. The office chronology and authentication are absent. |
| Q020 · The King's Confidence | Main | Q019 | Aldren / Cassian | The palace precinct exists. No private audience or royal warrant stage. |
| Q021 · A Convenient Suspect | Main | Q020 | Garrick | Garrison Green has a drill leader. Garrick’s record check is absent. |
| Q022 · Before the Request | Main | Q021 | Mara | No investigation of the authorisation time and contradictions. |
| Q023 · The Clerk's Queue | Optional | — | Lysa | **Thematic overlap.** Lysa’s damaged index and the baker’s mark echo this job. Restoring cross-references remains a separate action. |
| Q024 · Bread and Barracks | Optional | — | City quartermaster | **Thematic overlap.** Arden Pike asks for bread. The campaign dialogue gives Edwin Shaw the depot investigation. |
| Q025 · A Witness's Own Words | Optional | — | Mara | The correspondent discusses public copies. A witness interview and independent statement are absent. |
| Q026 · The Walls Outside Court | Optional | — | Garrick | Field patrols do not fulfil Garrick’s request or record a safe route. |

### Royal case and return

| Editorial quest | Path | Requires | Manifest contact | R9 comparison |
| --- | --- | --- | --- | --- |
| Q027 · The Price of an Office | Main | Q022 | Mara | No authorised extraction or custody record. |
| Q028 · A Warrant, Not a Challenge | Main | Q027 | Aldren | No private evidence presentation, detention order or escape sequence. |
| Q029 · Before the Hidden Passage | Main | Q028 | Mara | No secured civilian exits, independent evidence copy or entry permission. |
| Q030 · The Hidden Passage | Main | Q029 | Mara | No hidden-passage instance, Sorn encounter or capture of Cassian alive. The Old Mine is unrelated. |
| Q031 · The Commission | Main | Q030 | Aldren → Elara | No custody confirmation, commission or return report to Elara. |
| Q032 · After the Arrest | Optional | Q031 | Elara | No post-arrest restitution state or household ledger. |
| Q033 · The Watch Restored | Optional | Q031 | Darian | No restored route from Darian or formal reopening. |
| Q034 · A Village Still Working | Optional | Q031 | Brenna | Brenna’s grain work is available without Q031. The relief choice is absent. |

### Tidehold transition

| Editorial quest | Path | Requires | Manifest contact | R9 comparison |
| --- | --- | --- | --- | --- |
| Q035 · The Covenant Calls | Main | own finale | Race-specific local summons bearer (Corven's office) → Tidehold High Ruler's office | The summons requires the player’s own homeland finale. No Tidehold registration in R9. |
| Q036 · Four Peoples, One Harbour | Main | Q035 | Corven | No Corven briefing or delegate meeting. Parley Camp serves the pass road. |

## Evidence needed for the next assessment

1. Resolve the role labels and endpoint differences in the [comparison](Seven_Roads_Playtest_Quests.md#relationship-to-the-campaign). Bind the actual quest and NPC IDs and record progression, optionality and player-visible outcomes.
2. Demonstrate the primary route with a fresh Human, including the return to Millhaven and travel to Tidehold. Repeat without optional jobs. Record the accepted stopping point, build, platform, evidence and any blockers.
3. Exercise two-player questing, recovery after reconnect and restart, and the supported launcher and client paths. Preserve XP until the separate balancing review.
4. Reassess all 15 categories against the locked [criteria](https://github.com/code-studio-au/theia-website/blob/2404a54de5a8c69d552ed6f9638b986c346ed244/docs/MILESTONE_CRITERIA.json). Keep changes to story maturity, content coverage and gate acceptance in separate records.

**Review method.** Compared Linux 0.1.0.15 and 0.1.0.16 with story `5a1dc8c` and [MMO release evidence](../../../theia-mmo/docs/STATUS.md). Parsed the criteria, narrative, implementation and milestone snapshots. Checked every published provisional count and rounded percentage against the 98 Alpha checks. The website’s static check and build passed. Public page text matched the local build. The browser test passed at 1440, 1024, 768, 390 and 320 pixels, including tab switching and keyboard return. At the original revision this test also enforced the older 2/24 snapshot.

The [updated browser test](https://github.com/code-studio-au/theia-website/blob/428de32a992506730d46f40192dbeda6cc457051/tests/progress.spec.ts) checks the 6/24 figure, journal and speaker counts, and provisional Alpha percentages against the checklist. TypeScript, Astro, the production build and all 11 browser tests passed in an isolated checkout. Desktop and mobile previews showed the separate population and Alpha figures.
