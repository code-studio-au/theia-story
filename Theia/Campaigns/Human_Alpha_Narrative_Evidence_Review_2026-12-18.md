# Human Alpha narrative evidence review — 18 December 2026

The [R16 editorial review](Human_Alpha_R16_Editorial_Review_2026-12-18.md) supersedes the earlier export findings below. The creator accepted **World history & lore**, **Homeland quest authoring** and **Racial campaigns** for the reviewed Alpha scope. Each now has six of six recorded checks. The scoring table below preserves the earlier assessment.

## Subsequent evidence and creator decisions

The [18 December decisions](../../DECISIONS.md) confirm the 17 Alpha names, roles and locations, the separate Q025 practice witness and the R16 four-zone layout. The creator accepted Alpha narrative Zone design. Shared campaign already has separate editorial approval. The [current contact record](../Characters/Human_Alpha_NPC_Reconciliation_2026-12-18.md#current-alpha-decisions) supersedes earlier role and placement findings below.

The creator clarified that the 17 December travel playtest reached **all Covenant zones in game**, with no quests completed. This supersedes the editor-only description below. The exact build, travel speed and platform were not specified. The [MMO candidate report](https://github.com/code-studio-au/theia-mmo/tree/41b24b0b5cab63a7553251273d89f143d1598a9a/docs/gameplay/evidence/covenant-alpha-2026-12-18) separately records four simulated paths to the shared briefing and Linux client checks at all four Alpha locations. The creator subsequently approved the [exact Human route](Human_Alpha_R16_Editorial_Review_2026-12-18.md#approved-human-route) for Alpha narrative. Continuous client questing, the full cast review and conditional dialogue remain open.

## Original assessment

**Status: source-review evidence; not a final playable Alpha gate acceptance.** Scope is the locked Human opening through Millhaven (H1), Stoneford (H2), Valecrown (H3) and Tidehold (S1): Q001–034 (19 required, 15 optional) plus Q035–036. Beta and Release remain separate. No canon, quest IDs, rewards, XP, mechanics or source dialogue changed by this review.

## Sources and evidence limits

- Story main at review: `928a21ec063aa95892e5bd612e2464ef40e29a1c`; [canonical Human campaign](Human_1_80_Canonical_Campaign.md), [current authoring manifest](Human_1_80_Current_Quest_Authoring_Manifest.json), [dependency reference](Human_1_80_Quest_Dependencies.json), [conditional dialogue supplement](Covenant_1_80_Dialogue_Review.md), [NPC register](../Characters/Human_1_20_Zone_NPC_Register.md), [World Bible](../../THEIA_WORLD_BIBLE.md) and [creator decisions](../../DECISIONS.md), including 12 November and 17 December controls.
- MMO main at review: [ffbb85fe](https://github.com/code-studio-au/theia-mmo/tree/ffbb85fe3bc6b609994911f93208b7cb70c7d46b). Committed [Human campaign source scripts](https://github.com/code-studio-au/theia-mmo/tree/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/campaign), [compiler](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/covenant_campaign.py), [full-realm transform](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/prepare_covenant_continent.py), [continent guide](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/CONTINENT.md) and [17 December R16 qualification](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/REVIEW.md).
- Existing R16 evidence: 278 roads, 103,462.3 metres walked each way by the movement controller; 110 further routes in both directions; all 584 speaking positions reached in dialogue range and line of sight; ten quest markers and five escort paths checked. Separate 21-quest Human run included Tidehold; full simulations used repositioning between objectives. These are reported results, not repeated tests performed for this review.
- On 18 December the creator reported personally traversing roads between zones in the editor with increased speed the preceding evening. This corroborates accessibility, not individual NPC interactions, normal-speed pacing or complete native-client quest progression. No inference of newly verified runtime behavior from conversational confidence.
- The compiler names a sibling story `Seven_Roads_Quest_Bindings.json` registry, but it was not present at the queried default-branch path (404). Generated bindings, local terrain and native runtime artifacts were not available for fresh inspection. Existing documented compiler/run evidence remains usable; independent re-execution and exact exported binding inspection are not claimed.

## Human route and lore review

Compared 36 distinct script keys against Q001–036: 144 source stages, with 144 corresponding scripted operations and no missing/extra quest references or stage-count mismatches. The compiler checks one source objective per operation; some operations are intentionally adapted into a different runtime mechanism. The following is a source trace, **not** equivalence certification.

| Segment | Required references | Optional | Source finding |
|---|---|---|---|
| Millhaven | Q001–004 | Q005–008 | Service, road safety, medical parcel and missing caravan advance naturally. Q003/Q008 depict observed healing improvements, not a confirmed supernatural cause. |
| Stoneford | Q009–013 | Q014–017 | Freight evidence, seal comparison and independently checked records precede the authorised interview and Elara’s introduction. No culprit inferred early. |
| Valecrown | Q018–022 | Q023–026 | Independent authentication, historical chronology, royal authority and Garrick's documented objection are distinct. Q021–022 do not conflate opposition to negotiations with guilt. |
| Valecrown → Millhaven | Q027–031 | Q032–034 | Corroboration precedes warrant, capture alive and lawful custody; human warrant is limited and war remains unresolved. |
| Tidehold | Q035–036 | None | Summons, registration, Corven briefing, sovereignty check and limited depot assignment. Ends before Q037; no later campaign revelation required. |

The World Bible and current creator decisions establish the separate Human monarchy and Covenant High Ruler; the four sovereign members and their offices; the Shattered Delegation as a failed peace effort; restricted travel and hidden orders; later revelation boundaries. Checked these against the 36 authored offers/objective labels/replies and branch alternatives, the campaign contact greetings, and targeted terminology searches of the existing resident/quest source tables. Q019–020 use the Delegation chronology and Edric's loss without revealing the hidden cause. Q031 separates proven local guilt from the unresolved war. Q035–036 do not name the covert orders, the Kel’vari, the divine threat or other gated discoveries, and correctly restrict Corven’s authority. No lore conflict in these key scenes was found. This records a **scoped Alpha-facing lore/terminology check**; exhaustive rendered player-facing string and ambient-content verification across all four zones remains open.

## Alternative dialogue source review

Checked all five explicit choice sets in the 36 scripts (11 presented alternatives; three knowledge checks, two valid-priority choices). In the committed compiler, a `check` makes the first option the required objective and exposes other responses as retry dialogue; `either` is an at-least-one completion rule. The R16 report records both full simulations choosing opposite valid branches at 13 catalogue decisions and exercising seven retryable interactions; no per-branch log was re-run here.

| Reference | Source-level review | Remaining verification |
|---|---|---|
| Q012 | One evidence comparison, two wrong answers; premature accusations rejected. | The twelfth/fourteenth discrepancy matches the existing draft but needs an explicit reason why those dates cannot both be true; ordinary transit alone is not proof of falsification. Keep this a lead, not proof. |
| Q015 | Two legitimate repair priorities; both reopen ordinary crossing. | Confirm selected choice and resulting acknowledgement persist correctly. |
| Q025 | Non-leading witness question advances; leading question prompts retry without fabricating testimony. | Verify interrupted conversation, repeat/reconnect and no unearned credit. |
| Q034 | Either aid priority permitted; common local aftermath. | Verify actual delivery acknowledgement, unselected aid and optional status. |
| Q036 | Correct sovereignty answer advances; incorrect centralised-authority answer explains limitation. | Verify prior-finale admission and retry in native UI. |

This is a completed review of the explicit **implemented-source** alternatives, not exhaustive authored-tone/conditional-state coverage or verified runtime binding. The optional narrative tones from the original scripts and the pre-finale summons response are not all present as equivalent playable dialogue. No extra branch or reward has been approved.

## Zone and travel narrative review

Reviewed the [Millhaven](../Atlas/Places/Millhaven.md), [Stoneford](../Atlas/Places/Stoneford.md), [Valecrown](../Atlas/Places/Valecrown.md) and [Tidehold](../Atlas/Places/Tidehold.md) briefs against the current R16 continent guide, route source, zone review, and the movement evidence above. All four provide the narrative functions and ordinary travel connections required for Q001–036: Millhaven market/watch/healer/roads; Stoneford bridge and warehouse with Greyfall spur; Valecrown archives, court, garrison, lawful pursuit and homeward road; Tidehold High Ruler offices, delegates and quay. Q031 returns to Millhaven before Q035. The older Q035 Long Rein directions are overwritten in the full-continent transform with Crownway → Valecrown east gate → Embassy Highway → harbour road; do not treat Seven Roads directions as the current full-realm route. This completes the narrative route/zone-plan review; does not sign off every exact boundary, site, service, visibility or placement. Q030 is explicitly an adapted surface patrol/guard-court scene rather than the intended solo passage dungeon. Scene acceptance and native journey remain open.

## Handoff approval and outstanding gates

The creator's 12 November locked decision explicitly approves independent homeland finales, universal Q035 summons, Q036 bounded briefing, and optional Q032–034 excluded from the handoff. For the Human Alpha slice Q031 is the active-race closure, not a universal prerequisite. R16 documents a 21-required-quest run and Q035 after Q031/Q036 after Q035; the compiler checks dependency mapping using the active-race finale reservation. Scope and source-level dependency design are signed off by that recorded creator decision; test reports corroborate the Human-only adaptation. Broader admission must not inherit Q031 for other races. No current exported binding registry was freshly verified; shared runtime admission remains an implementation/Beta requirement. The Alpha shared-arc source review ends at Corven's depot assignment; Q037+ are not Alpha acceptance requirements.

Additional gates to resolve before closing other categories:

- Q005 and Q013: derived NPC register differs from canonical/manifest endpoint interpretation (Martin participates in Q005, Elara offers/receives; Rowan contributes to Q013, Elara offers/receives). Reconcile derived NPC-role document with approved canon before altering runtime. Q020 uses Aldren as endpoint, Cassian as scene participant. Q012's correspondent is explicitly renamed Rowan Beck in the compiler. 
- 16 distinct offer/turn-in source aliases across Q001–036 (14 homeland plus Amabel and Corven); individual profile and supporting-contact mapping must be reconciled separately. This does not supersede the website's planning contact denominator or the previously reported count including supporting NPCs.
- Q002/Q011/Q017 use checkpoints and encounters in place of complete protected moving sequences; Q029–030 compress civilian evacuation, dungeon and capture to conversation/area/kill operations. Required outcome and sequence align; exact scene quality, persistent changes and failure/retry behavior are not yet accepted. Creator choice needed if retaining temporary Alpha adaptations as final Alpha requirements.
- 19 required homeland quests use development XP deltas (optional quests 75 XP; Q035–036 zero). Do not change reward or pacing until the deferred balance pass. Full normal-speed client journey, actual dialogue presentation, contact visibility and quest state/reconnect remain open.

## Checklist evidence recommendation

Only award source-review items whose wording is satisfied; evidence counts remain provisional, not formal gate completion:

| Narrative category | Prior | Reassessed | Rationale |
|---|---:|---:|---|
| World history & lore | 4/6 | 5/6 | Alpha-facing lore and terminology checked against the committed playable-slice sources; complete player-facing consistency verification remains. |
| Racial campaigns | 5/6 | 5/6 | Exact playable route sign-off still open, in particular adapted finale and continuous native journey. |
| Homeland quest authoring | 4/6 | 4/6 | Stage count/route reviewed; exact objective and handoff acceptance plus rewards remain. |
| Named quest NPC development | 3/6 | 3/6 | Endpoint inventory and accessibility evidence available; profiles/identities and exact role placement review require reconciliation. |
| Homeland dialogue authoring | 3/6 | 4/6 | Explicit Alpha alternative dialogue branches reviewed; full runtime binding and branch outcome verification open. |
| Zone design | 4/6 | 5/6 | Four location briefs and inter-zone narrative transitions reviewed; exact boundaries/access/placement sign-off open. |
| Shared campaign | 4/6 | 6/6 | Alpha spoiler-free references reviewed; locked scope/dependencies signed off at source level and Human handoff corroborated by documented simulation. No gate acceptance inferred; broader shared runtime not certified. |

Total: 32 of 42 provisional Alpha narrative checklist items evidenced (previously 27). All formal `completedGates` remain unchanged pending recorded final milestone approval. No implementation checklist or coverage, launch narrative maturity or content denominator changes recommended.

## Beta follow-on — proposed review, not a new score

Beta scope is all eight races through level 40. Source inventories already document eight homeland routes, 369 homeland quest concepts and 128 additional distinct Covenant/Dominion concepts through 40 (497 identified total). Do not count shared references twice. Next establish review denominators for: (1) eight completed route/dependency traces with race-correct gate and capital sequence, (2) quest, dialogue and NPC endpoint reviews through 40, (3) 24 homeland briefs plus later travel/site access plans, (4) faction-specific shared referrals, evidence and revelation timing, (5) eight end-to-end playable routes through 40 separately tracked as implementation. Beta acceptance remains unassessed until the criteria and measured denominators are agreed. Preserve the editorial 1–80 baseline and deferred XP balancing.

## Continuation — Stoneford Q012–Q018 evidence handoff

Source checkpoint: story `b166d2ee034b43a0e8f2aaea9bd1caf1bc5a998f`, MMO `71b6411d51109efbd4e5337b23cfd2b73dd60ce1`; compared the committed Stoneford and Valecrown campaign scripts with the current Human dialogue scripts, dependency reference, manifest and NPC register. This is a source recheck, not a new runtime test or acceptance decision.

- **Q012 — resolved at source level.** The approved same-warehouse clarification is present in both the narrative source and the current game-source script. All three records identify the same two cases; dispatch on the twelfth contradicts first physical arrival on the fourteenth. The four operations and one-correct/two-retry alternatives are retained. No culprit is established. Native retry behaviour and visibility still require verification.
- **Q013 — sequence and journal endpoints agree.** The dependency is Q012; Elara offers and receives the quest, Rowan's referral is contextual, and the three source operations are payment-order copy, authorised Perrin interview and Elara's introduction. Q018 depends on Q013, not the optional Q014–017. The planning manifest specifies an inspected document for the first operation, while the current game source uses a Perrin interaction labelled as copying the order. This is a source adaptation, not proof of a distinct inspectable object or inventory item. Retain the objective and lawful-custody requirement; confirm whether an inspectable cache is required for Alpha before treating this adaptation as final. Older Rowan/Perrin dialogue variants remain in the narrative source; the current game source does not expose them as separate selectable quest branches.
- **Q013 → Q018 — evidence language to clarify.** The older working Q013 line calls Elara's copy “authenticated,” but Q018 independently checks the courier docket and warehouse tally against their separate records before Mara opens the limited inquiry. Recommend distinguishing a lawful/certified copy (custody and fidelity) from independent verification of the shipment evidence (provenance and implications). Do not imply Q013 proves Cassian's guilt or bypasses Q018. No dialogue or canon change authorized by this note.
- **Q014–017 — optional Stoneford follow-through.** The source preserves the local quarry, bridge, theft and caravan outcomes without requiring those quests for Q018. Q015 has two legitimate priorities with a common restored-crossing outcome; Q017 is still represented by checkpoints and an encounter rather than a complete moving escort. Native choice persistence, completion evidence and escort behaviour remain open.

No additional checklist credit, quest changes, reward balancing or milestone acceptance claimed by this continuation.


## Continuation — Valecrown Q018–Q025 source evidence review

Compared the default-branch Valecrown campaign script, current Human authoring manifest and dependency reference, Human 10–20 dialogue drafts, NPC register and Q018–034 Rust authoring review. Source script blob `0fc3a46e721f52bb88ce45a95c7f709d1fa4fa77`; manifest blob `9c914817f88e5d649a2c299ec939825c2d665436`. No runtime playtest or new acceptance decision.

- **Q018–019 — narrative and required sequence align.** Q018 starts after Q013: Mara lodges the sealed packet, Talia independently matches the courier docket, Peter independently matches the warehouse tally, and Mara grants access to one restricted record room. Q019 then checks the reassignment records against the Shattered Delegation chronology; Lysa certifies the comparison without assigning blame. The source uses NPC conversations for record checks, while the planning manifest calls them object inspections. The older Rust review suggests either-order independent authentication, whereas the current manifest and script use ordered stages. These are implementation/interaction acceptance differences, not a story contradiction. Q018 grants access to Lysa's restricted register, not unrestricted court access; the audience follows in Q020.
- **Q020 — source outcome aligns.** The usher arranges the private audience, Aldren recounts Edric, Cassian directs attention to Garrick, and Aldren issues the continuing warrant. Cassian supplies a plausible lead rather than revealing guilt. Aldren is the journal giver and turn-in; Cassian is a scene participant, as already reconciled in the NPC register.
- **Q021 — report versus journal handoff to clarify.** The manifest and source journal specify Garrick as giver and turn-in, but the final mandatory source objective reports to Mara, matching the original dialogue's instruction. Mara explicitly tells the player to return Garrick's papers. The compiler binds the journal turn-in to the declared end actor; confirm whether returning the papers to Garrick is an intentional separate final handoff, or whether Mara should be the turn-in. Recommend retaining both Garrick's independently tested records and Mara's evidentiary conclusion; no endpoint change authorized here.
- **Q022 — evidence chain aligns.** The authorisation at first bell predates the request at third bell; the administrative form and independent witness support the discrepancy. This establishes grounds to trace the payments, not guilt. Q027 depends on Q022, not Q025.
- **Q025 — concrete witness duplication risk.** Both Q022 and optional Q025 use the same game-source `witness` actor and refer to a paper at the court clerk's desk. The older authoring review already flags this risk; the current source confirms it persists. Q025 may be accepted independently and includes a retryable leading-question alternative, so it must neither contaminate nor replace Q022's required testimony. Recommend a distinct witness or a clearly separate interview-training case; preserve the optional quest, its non-leading question and no dependency on Q027. No new NPC, dialogue change or quest dependency authorized here.

The Q013 certified-copy wording, Q021 final handoff and Q025 witness separation remain decisions to settle before final narrative/interaction acceptance. No additional checklist credit or changes to XP, quest IDs, runtime content or milestone status claimed.

## Creator decision — Q021 final handoff (18 December 2026)

Approved: **Garrick gives Q021; Mara turns it in and offers Q022.** This supersedes the unresolved endpoint recommendation above; retain the independently checked military records and Mara's limited conclusion without a required return trip to Garrick. The canonical campaign, planning manifest, dependency contact index, dialogue draft and NPC register have been aligned. Implementation queue: reconcile the `Q021` journal end actor in the MMO Valecrown script, remove the instruction implying a separate mandatory return to Garrick, and verify the final report, reward/turn-in and subsequent Q022 availability through native UI, including reconnect/repeat behavior. The Q013 wording and Q025 witness separation remain open. No MMO changes or additional checklist credit claimed.
