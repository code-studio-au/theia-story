# Human Alpha · R16 editorial review · 18 December 2026

**Creator acceptance · 18 December 2026.** The creator accepted **World history & lore** for the reviewed four-zone export and **Homeland quest authoring** for the 36 entries below, including the listed Alpha adaptations. The creator also accepted **Racial campaigns** for the [exact Human route](#approved-human-route). All three categories have six of six Alpha checks. The [decision record](../../DECISIONS.md) keeps full client interaction and conditional dialogue open.

This review uses the [canonical campaign](Human_1_80_Canonical_Campaign.md), [184-entry working manifest](Human_1_80_Current_Quest_Authoring_Manifest.json), [dependency reference](Human_1_80_Quest_Dependencies.json), [Human register](../Characters/Human_1_20_Zone_NPC_Register.md), [summons register](../Characters/Covenant_20_40_Zone_NPC_Register.md#q035-summons), [World Bible](../../THEIA_WORLD_BIBLE.md) and [decisions](../../DECISIONS.md). The [earlier evidence](Human_Alpha_Narrative_Evidence_Review_2026-12-18.md) and [four-zone audit](Human_Alpha_Four_Zone_Lore_Terminology_Audit_2026-12-18.md) describe earlier candidates. The [current contact decisions](../Characters/Human_Alpha_NPC_Reconciliation_2026-12-18.md#current-alpha-decisions) govern the cast.

## Inventory and results

[MMO candidate 41b24b0b](https://github.com/code-studio-au/theia-mmo/tree/41b24b0b5cab63a7553251273d89f143d1598a9a/docs/gameplay/evidence/covenant-alpha-2026-12-18) generated the full R16 realm from the approved Story inputs at `9c743cd4` and the pinned local bindings. Quest catalogue revision 8 has SHA-256 `d86a461469ce588c8fa617f23284935244224e335d049efa2312abda51d15ab4`. The 28-file inventory contains 113,298 string occurrences, including identifiers. The previous keyword scan missed scope errors in two local jobs. The revised scan detects all three obsolete Seven Roads references in revision 7 and none in revision 8.

**What changed.** In Millhaven, Vessa's *The Yellow Trail* and *A Name for the Ledger* now describe the territory covered by the actual kill credit. The full realm has 34 authored boss groups. The old text specified seven regions and 21 camp leaders. The new offers and objectives avoid a fixed count. No condition, reward, quest version, speaker or campaign line changed. The historical seven-region build retains its wording.

The local editorial selection contains 3,062 occurrences and 2,171 distinct strings. The UTF-8 JSONL selection has SHA-256 `4f93a565b212bbc46fd1c05886e268744c882ae6f3055fcdd7ed877e7bfc9e75`. Preserve the exporter’s file and pointer order. Select Millhaven, Stoneford, Valecrown and Tidehold by centres on the R16 region grid (1, 2, 3 and 13), include jobs linked by speaker or objective area and include their other contacts. Include all four local acknowledgements and the shared map and item catalogues. This deliberately includes some outlying and editor labels. The record covers exported text. It cannot certify lettering baked into art, runtime-only prompts, clipping or every conversation state.

| Surface | Review boundary |
| --- | --- |
| Residents | 46 Millhaven, 38 Stoneford, 83 Valecrown and 41 Tidehold, plus four connecting contacts. All 212 names match the marker labels. The selection contains 621 greetings and replies and 409 choice labels. The 148 numbered compass hints agree with their destination bearings and rounded distances. |
| Journal | All 36 campaign entries and 25 local jobs touching the route. Includes 61 titles, 61 descriptions, 192 objective labels, 11 return labels and four local acknowledgements. The local jobs stay outside the campaign totals. |
| Locations and services | All 192 landmark names and descriptions, the 20 region names, selected path, marker, encounter and area names, both pages of the roadside orders, vendor, item and reward labels. A label alone makes no claim that a service operates. |

### Lore boundaries

- [Millhaven](../Atlas/Places/Millhaven.md) keeps the opening about farm work, the watch, lost freight and Anwen's observations. Q003 and Q008 record recovery times without a supernatural conclusion. Bram's local rolls and Martin's fence work are separate. The villager Rowan is distinct from Clerk Rowan Beck.
- [Stoneford](../Atlas/Places/Stoneford.md) distinguishes freight wagons from a passenger service. The local quarry consignment and missing shift are separate errands. Neither grants Q012 evidence. Perrin, Evin and Nera identify the same cases at the same warehouse. The dates suggest an inquiry and cannot establish guilt.
- [Valecrown](../Atlas/Places/Valecrown.md) separates the Human court from alliance government. Garrick's opposition is insufficient evidence. The case witness and Halden have distinct statements, actors, gates and records. Cassian's responsibility is established through evidence before detention. Sorn is the combat target. Cassian survives in custody. The Dominion's wider role remains unresolved.
- [Tidehold](../Atlas/Places/Tidehold.md) presents a mixed harbour. Aldren rules the Human kingdom. Corven's alliance mandate preserves the authority of all four peoples. No other homeland requires Aldren's commission. Neither the later hidden society nor the divine threat or covert orders are disclosed in the reviewed slice.

## Approved Human route

The creator approved the 21 required quests below for Alpha narrative on 18 December. The [current Human quest manifest](Human_1_80_Current_Quest_Authoring_Manifest.json) and [contact register](../Characters/Human_1_20_Zone_NPC_Register.md) govern the homeland sequence. The [summons register](../Characters/Covenant_20_40_Zone_NPC_Register.md#q035-summons) governs the transition.

| Required quests | Story progression |
| --- | --- |
| Q001–Q004 and Q009–Q013 | Follow the missing caravan from Millhaven to the Stoneford records and secure the introduction to Mara. |
| Q018–Q022 and Q027–Q031 | Establish the case in Valecrown, secure Cassian alive in the surface encounter and report the commission to Elara. |
| Q035–Q036 | Receive the summons from Elara, register with Amabel at Tidehold and hear Corven's briefing. |

The [revision 8 server results](https://github.com/code-studio-au/theia-mmo/blob/102073a45f63d18a34a7affdca859bbb4fb73631/docs/gameplay/evidence/covenant-alpha-2026-12-18/checks.json) record 70 distinct dialogue actions, three retries and 9,650 XP on the required Human run. The character reached level 20 and retained all 21 completions after restart. The separate 36-quest run included all 15 optional quests. Development travel moved the character between objectives. The continuous client journey remains unverified.

## Quest handoff

One name means the same offer and turn-in contact. Two names show the handoff in order. Actions count the **editorial** requirements. XP is the development quest grant before the cap, excluding kills. The 19 required homeland grants total 9,650. Optional grants do not gate the summons. No new level gate, reward balance, migration or production encounter is approved by this comparison.

| Quest | Route and prerequisite | Offer → return | Actions | XP | R16 adaptation and narrative outcome |
| --- | --- | --- | ---: | ---: | --- |
| Q001 · Before the Next Caravan | Main · Open | Elara | 4 | 100 | Elara receives the patrol, healing house and market accounts in a fixed order. The earlier flexible order remains a design option. |
| Q002 · The Road Patrol | Main · Q001 | Darian | 5 | 150 | Two road marks, a conversation and a predator kill cover the rescue. The worker stays at a post. No moving protection sequence. |
| Q003 · What the Healing House Needs | Main · Q002 | Anwen | 3 | 175 | Parcel custody and treatment use the porter and Anwen's lines. A dated observation gives no cause or promise of a cure. |
| Q004 · The Missing Wheels | Main · Q003 | Brenna Holt | 4 | 225 | Two stops and the outrider establish targeted theft. No buyer is identified. |
| Q005 · The Fence at Dawn | Optional · Open | Elara | 4 | 75 | Elara owns both ends. Martin supplies the rails and checks the repair after a kill. The map fence stays static. |
| Q006 · Seed Before Winter | Optional · Open | Tomas | 3 | 75 | Tomas corrects duplicate tags after the count. The levy carries no conspiracy evidence. |
| Q007 · A Cart That Can Move | Optional · Open | Heddan | 3 | 75 | A visit and two conversations stand in for salvaging iron and fitting the wheel. No crafting gate. |
| Q008 · The Healer's Ledger | Optional · Open | Anwen | 4 | 75 | The villager Rowan and the miller report recovery times. The porter and Anwen record them without attributing a cause. |
| Q009 · An Unusual Buyer | Main · Q004 | Elara | 6 | 250 | The camp visit and Cinder Goblin kill precede the scout's list, instructions and damaged seal. A crown identifies no buyer. |
| Q010 · A Seal Without a Name | Main · Q009 | Heddan | 3 | 300 | Heddan compares the workshop reference and fitting. A copyable mark requires independent authentication. |
| Q011 · At the River Crossing | Main · Q010 | Brenna Holt | 4 | 350 | The factor starts the crossing. Bridge and freight-yard checkpoints plus Nera's receipt replace a moving caravan. Return to Brenna in Millhaven. |
| Q012 · Three Books | Main · Q011 | Clerk Rowan Beck | 4 | 400 | Two records show the same two cases leaving on the twelfth before their first arrival there on the fourteenth. Two wrong answers give hints. No forgery finding. |
| Q013 · The Office After Edric | Main · Q012 | Elara | 3 | 450 | Perrin certifies a copy before the authorised interview. Elara sends the player to Mara. No separate cache puzzle or portable case file. |
| Q014 · The Quarry Bell | Optional · Open | Joss Arden | 4 | 75 | The shift leader and two kills lead to a tally pickup. Possession and reporting share the final stage. No separate cave instance. |
| Q015 · One Bridge, Two Claims | Optional · Open | Reeve Agnes Holt | 5 | 75 | Both claims precede the flour or timber decision. Either choice reopens the lane in dialogue. The bridge stays traversable. |
| Q016 · The Warehouse Night Watch | Optional · Open | Brenna Holt | 4 | 75 | Nera's stock check, a service-lane checkpoint, a Cutpurse and the tool pickup stand in for a timed watch. No case credit. |
| Q017 · The Long Way Home | Optional · Open | Elara | 4 | 75 | Evin's manifest, Long Rein, a road kill and Elara's report replace a moving return escort. Independent of the main route. |
| Q018 · An Investigator's Standard | Main · Q013 | Mara Thorne | 4 | 500 | Mara routes the two records to separate examiners. Only their receipts open the restricted inquiry. |
| Q019 · Dates in the Register | Main · Q018 | Lysa | 4 | 550 | Lysa and the Collegium distinguish reassignment after Edric's death from evidence of earlier duties. Copies use dialogue. |
| Q020 · The King's Confidence | Main · Q019 | King Aldren | 4 | 600 | The usher, Aldren and Cassian supply the audience and warrant as conversations. Cassian offers a lead. No verdict. |
| Q021 · A Convenient Suspect | Main · Q020 | Garrick → Mara Thorne | 4 | 650 | Garrick opens the inquiry. Kelda and Elsin corroborate separate records. Mara receives the report and offers Q022. |
| Q022 · Before the Request | Main · Q021 | Mara Thorne | 4 | 700 | Elsin's first and third bells, Lysa's form comparison and the petition witness establish a contradiction. No accusation. |
| Q023 · The Clerk's Queue | Optional · Open | Lysa | 4 | 75 | The index repair uses Lysa and the copyist. Public records confer no private access. |
| Q024 · Bread and Barracks | Optional · Open | Quartermaster Edwin Shaw | 4 | 75 | Edwin, Alwin and Netta resolve the delayed bread lawfully. Arden's local bread job is independent. |
| Q025 · A Witness's Own Words | Optional · Open | Mara Thorne | 4 | 75 | Mara's exercise uses Halden the petition writer and Dane's seating record. A leading question retries. No case credit or dependency. |
| Q026 · The Walls Outside Court | Optional · Open | Garrick | 4 | 75 | The west approach and two Slate Oracles resolve Garrick's patrol. No political inference. |
| Q027 · The Price of an Office | Main · Q022 | Mara Thorne | 5 | 750 | The runner, a Hollow Seer kill and the separately kept payment record corroborate the intended death. The runner stays at a post. |
| Q028 · A Warrant, Not a Challenge | Main · Q027 | King Aldren | 4 | 800 | Aldren orders detention privately. The usher reports flight. Mara conveys the pursuit order. No attack on the neutral court actor. |
| Q029 · Before the Hidden Passage | Main · Q028 | Mara Thorne | 4 | 850 | Dane and Talia clear the exits in dialogue. Basil lodges the copy before Mara authorises entry. No simulated evacuation. |
| Q030 · The Hidden Passage | Main · Q029 | Mara Thorne | 4 | 900 | A surface checkpoint, Sorn kill, marshal's receipt and report to Mara replace the planned solo dungeon. Cassian is taken alive. |
| Q031 · The Commission | Main · Q030 | King Aldren → Elara | 4 | 950 | Aldren confirms custody, removal and a limited commission. A return checkpoint and Elara close the Human arc. Dominion responsibility remains open. |
| Q032 · After the Arrest | Optional · Q031 | Elara | 4 | 75 | Household numbers protect witnesses. Tomas and the miller handle distribution in dialogue. No public disclosure. |
| Q033 · The Watch Restored | Optional · Q031 | Darian | 4 | 75 | Patrol sheet, marker, predator kill and Darian's report. No moving patrol or escort timer. |
| Q034 · A Village Still Working | Optional · Q031 | Brenna Holt | 4 | 75 | Grain or linen goes first. Both outcomes use the same cart and return to Brenna. No persistent allocation or town change. |
| Q035 · The Covenant Calls | Shared · Own finale | Elara → Amabel Cross | 4 | 0 | The local finale contact delivers the same letter on acceptance. Reach the quay and register with Amabel. No compulsory aftermath or foreign warrant. |
| Q036 · Four Peoples, One Harbour | Shared · Q035 | Corven | 4 | 0 | The delegates share a post. Corven corrects the central-rule answer. The mandate ends at inspecting the Tidehold provision depot. |

All 144 source actions are accounted for. The runtime has 115 dialogue objectives, 18 area objectives, ten kills and two possession objectives. Two decisions each expand to two alternatives. Receiving the Q035 letter occurs on acceptance. Two Q014 actions share a stage. These differences explain why counting objectives or stages alone gives a different total.

## Conversation and acceptance limits

Compared the [opening](Human_1_10_NPC_Dialogue_Scripts.md), [court](Human_10_20_NPC_Dialogue_Scripts.md), [shared briefing](Human_20_30_NPC_Dialogue_Scripts.md) and [conditional supplement](Covenant_1_80_Dialogue_Review.md) with the actual choices, gates and replies. The [opening](Human_Q001_Q017_Rust_Authoring_Review.md), [court](Human_Q018_Q034_Rust_Authoring_Review.md) and [shared](Human_Q035_Q062_Rust_Authoring_Review.md) authoring proposals retain their original status.

- Q012 rejects an incorrect quantity and an unsupported forgery claim. Q025 rejects a leading question. Q036 corrects a claim of direct rule. Q015 and Q034 preserve two legitimate priorities each. Both choices in each pair converge on a shared follow-up.
- The export condenses first-pass questions and reactions. For example Q001 has a single acceptance, Q013 combines Perrin's answers, Q032 and Q034 use the miller and the factor for the deliveries, and Q035 hides the offer before eligibility instead of speaking the proposed waiting line. Review incomplete-stage dialogue, returning to contacts after the arrest, relief-choice acknowledgement and reconnect during a conversation in the client.
- The creator accepted the movement checkpoints, evacuation through dialogue and surface arrest encounter for Alpha authoring. Moving protection, a staged evacuation, the solo dungeon, persistent scene changes and final reward tuning remain separate implementation work. The creator's all-zone travel playtest completed no quests. A continuous client journey to Tidehold and an in-client pass across the 44 campaign actors remain open.
