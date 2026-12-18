# Story decisions and maintenance

## 2026-12-01 — Correct the Korrath documents' repository

The creator confirmed that the newly added Korrath story documents belong in
`theia-story`, not `theia-mmo`. Relocate the approved arc and its three supporting
planning documents here, preserving their recorded approval classifications,
provisional names and existing-map boundary constraints. This reaffirms the
27 November ownership decision; it does not approve additional narrative or
runtime behavior. See the [Korrath reading order](README.md#korrath-levels-120)
and [transfer provenance](MIGRATION.md#1-december-2026--korrath-location-correction).

## 2026-12-01 — Dwarven launch zone names locked

The Dwarven level 1–20 campaign uses three distinct canonical zones: **D1 Orndal** (levels 1–7), **D2 Karvek** (levels 8–14), and **D3 Kar Durn** (levels 15–20). **Kar Durn is also the ancient Dwarven capital.** Do not use Barund as the third-zone name. No broader umbrella name for these three zones is approved; the old terrain-map label **Deepward Holds** is not a canonical replacement or collective name. Keep the approved 40-quest narrative (24 main, 16 optional), Deepsteel nonmagical, and the unidentified mining group unrevealed. Historical archives and map-source labels may be retained as provenance, not asserted as current zone canon.


## 2026-11-27 — Story home moves to theia-story

The creator requested a new `theia-story` repository for all Theia story/lore,
zone and NPC/character Markdown documents. The complete narrative collection
and its supporting editorial/provenance JSON files move here from
`theia-mmo/docs/story/`. This supersedes the 26 October repository-location
decision below; canon, approval classifications and gameplay authority are
unchanged. Runtime code, assets and engineering documentation remain in
`theia-mmo`. See [migration provenance](MIGRATION.md).

## 2026-11-04 — LOCKED: Q169 unavailability at Oth'varen's death

**Creator approval:** Q169 becomes unavailable when Q181 reaches Oth'varen's physical-death event. This includes already accepted Q169 quests whose conversation with him has not been completed: mark them expired and explain clearly why they cannot continue. Preserve completed quests and recorded evidence; do not resurrect Oth'varen or substitute a new contact. Exact explanatory wording remains WORKING, not approved final dialogue. The separate edge case of a completed Oth'varen conversation with unfinished journal custody is not resolved by this instruction; do not infer its expiry. This records authoring semantics, not implemented runtime behavior.

## 2026-11-04 — LOCKED: Q183 Kel'vari report recipients and separate Covenant report

**Creator approval:** For Q183 *A World Unbound*, **Sel'ora** receives and safeguards the authenticated historical report of Nhal's coherent shattering and Oth'varen's physical death. **Aru'ven** participates in the Kel'vari response as a steward concerned for living communities; neither claims to speak for all five enclaves. The player then delivers a **separate** Covenant report to Mara and Corven. Both reports are required for quest completion; neither faction's acknowledgement substitutes for the other's permission or authority. The Shroud began dissipating at Q156, the Seven survive, the fate of Nhal's fragments is unresolved, and the Covenant–Dominion war continues. Exact dialogue is WORKING presentation, not a new canon revelation. Preserve Q183's identity and existing outcome; JSON/runtime reconciliation requires separate scope approval.


## 2026-11-04 — LOCKED: Q169 What the Shroud Concealed replaces transport survey

**Creator approval:** Retain optional quest ID Q169 but replace **The Route Between** with **What the Shroud Concealed**. Following Q156's Veilbreaker event and receding Shroud, the player explores a newly exposed historical site, recovers and authenticates a personal journal written by **Thes'var before the Second Sundering**, with its final entry stopping before the catastrophe, and brings it to **Oth'varen** for authentication and personal context. The narrative purpose is to humanise the original scholar and illuminate pre-Sundering Conclave relationships, without absolving his knowing later corruption or rewriting First Anchor sabotage. Tarek may introduce the exposed-site report; Oth'varen provides the interpretive conversation. The site and precise dialogue are WORKING pending geographic/chronological validation. Do not reveal future Q176–Q181 events, imply Oth'varen anticipates his death, or establish new fragment lore. Q169 remains optional and is available after Q156, with ordinary regional access and any required local custodian permission; no additional hard level gate or Q157/Q181 requirement. This is a **story approval**, not approval of new JSON/runtime content or final dialogue wording.


## 2026-11-04 — LOCKED: Q168 Life at the Edges optional access

**Creator approval:** Q168 unlocks after Q156 in the post-Veilbreaker environmental phase. Caelith gives the ecological survey assignment. The player uses established travel routes and ordinary regional access; obtain specific local permission only when entering restricted sites, respecting each people's sovereignty. Q157 and Q181 are not prerequisites and no additional hard level gate applies. Measurements and mitigation establish local effects only, not a universal ecological outcome. Preserve optional status, quest objectives and 184-quest count. JSON/runtime eligibility reconciliation remains separately scoped.


## 2026-11-04 — LOCKED: Q159 The Lands Revealed optional access

**Creator approval:** Q159 becomes available after Q156 completes. The player must already have established legitimate Kel'vari contact through the earlier main story. Aru'ven's evacuation request grants limited, purpose-specific permission to enter the affected settlement and assist evacuees; it does not authorise general enclave access. Q157 and Q181 completion are **not** prerequisites, and there is no additional hard character-level gate. The Shroud is already beginning to recede after Q156; the quest may proceed alongside Q157's aftermath. Preserve existing objectives, optional status and the 184-quest count. JSON/runtime eligibility changes require separate authorisation under the current Markdown-only cleanup scope.


## 2026-11-04 — LOCKED: distinct Q128 and Q154 titles

**Creator approval:** Q128 is titled **The Warden's Preparations**; Q154 retains **Before the Veil Breaks**. The two quests remain distinct: Q128 concerns earlier Anchor-network staging, extraction routes and measurement teams; Q154 concerns final Veilbreaker assault preparations. No quest IDs, objectives, prerequisite order, outcomes or quest count change. Update the canonical campaign and supporting Markdown titles. Reconcile JSON manifest and dependency titles only under separately authorized non-Markdown scope.


Use the [authority hierarchy and canon classifications](README.md#approval-and-precedence).
This ledger indexes creator decisions; historical entries retain their original
scope and are not all simultaneously current.

## 2026-11-03 — LOCKED: Q176 and Q181 turn-in contact

**Approval evidence:** when asked to choose between automatic completion after the
final objectives and turning both quests in to Sera, the creator explicitly chose
Sera for both. This resolves the previously OPEN completion-contact decision.

**Scope:** the [canonical campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md)
records Sera as the turn-in contact after all Q176 and Q181 objectives. Existing
objectives, permanent deaths and finale ordering are unchanged. This decision
does not approve new dialogue wording, runtime IDs or implementation. The JSON
manifest remains outside the current Markdown-only scope; its previously
documented contact labels require a separately authorized reconciliation.

## 2026-11-03 — LOCKED: canon stewardship and current launch outcome

**Approval evidence:** the creator explicitly supplied the Theia Canon & Repository
Steward instructions on 3 November 2026, confirming the source hierarchy, six
classification labels, protected documents, 184-quest working inventory, and the
level-80 finale below. The existing [canonical campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md#non-negotiable-story-rules)
records the detailed approved sequencing from the 2 November story review.

**Current outcome:** Thes'var dies; his sabotage misaligns convergence. Only then
Oth'varen learns the correction will kill him and makes an informed sacrifice.
He physically dies after seeing the alignment hold, before the Seven and mortal
teams finish shattering Nhal's coherent identity, will and memory. The Seven
survive. Divine essence is indestructible; the future fate of Nhal's fragments
remains OPEN for later development, not an approved expansion outcome.

**Supersession:** the October 29 post-launch placement, launch-survival constraint
and October 30 unapproved-launch-placement warning below are SUPERSEDED for this
finale. Earlier Act/level labels do not override current 1–80 placement. Retained
historical cause, staging or location proposals must conform to the canonical
sequence; they are not additional required events. This does not approve new
dialogue, encounter mechanics, runtime IDs or executable quest content.

**Maintenance:** the [story README](README.md#approval-and-precedence) is the one
home for hierarchy and status definitions; the canonical campaign owns detailed
launch sequencing. Preserve unique legacy ideas without promoting them to canon.

## 2026-10-26 — Story home moves to Theia-MMO

The user chose to continue game development in this repository and requested a
dedicated subfolder for Theia's story, lore, characters, acts, quests and story
decisions. `docs/story/` is that home. The Engine remains a research/reference
source; the transfer preserves its original story material without deleting it.

This is a repository ownership decision, not a new canon approval. Existing
creator locks, rejected directions, superseded choices and open questions retain
their recorded status. In particular, the complete human campaign review packet
remained Needs Review at import. This historical status does not override the
later approved Human 1–80 campaign.

## Existing story decisions

The [Source Decision Recovery](THEIA_SOURCE_DECISION_RECOVERY.md) preserves the
historical decision summaries, corrections and consolidated audit evidence. The [World Bible](THEIA_WORLD_BIBLE.md),
[Character Arcs](THEIA_CHARACTER_ARCS.md) and
[Modern Story Revelation Timeline](THEIA_MODERN_STORY_REVELATION_TIMELINE.md)
also contain dated creator locks. Use the [documentation guide](THEIA_DOCUMENTATION_GUIDE.md)
for reading order and the [import notes](README.md) for source limitations.

## Future updates

- Record new explicit creator decisions here with date, scope, approval evidence
  and affected documents; retain any superseded decision as history.
- Update the affected narrative documents so this index and their status agree.
- Keep proposals labelled WORKING or Needs Review until explicitly accepted.
- Keep story truth separate from when characters and players learn it.
- Keep design status separate from implemented behavior and runtime evidence.
- Keep private raw conversation/account exports out of Git.
- Treat the import manifest as the immutable transfer baseline. Subsequent edits
  should have their own decision or review record rather than rewriting its hashes.

## 2026-10-29 — Creator LOCK: Oth'varen's final alignment and death

> **SUPERSEDED IN PART:** the post-launch timing and statement that he survives
> launch below are historical, replaced by the current level-80 lock above.
> Read the original record below as provenance, not an alternate ending.

**Status: USER LOCKED.** Approval evidence: after proposing that Oth'varen die helping align the gods' six energies and receiving the developed sequence, the creator explicitly approved that sequence and requested it be locked. The creator separately proposed that a Conclave founder might interfere; that identity and encounter remain WORKING.

**Approved sequence and limits:**

- After launch, Oth'varen helps design the alignment, trains Guardian teams and prepares the inverted Major Anchor network. The Seven remain independent beings coordinating workings across six energies; there is no one-god-per-energy assignment or permanent reunion into Aethyr.
- He expects to survive. During the confrontation with Nhal, Nhal disrupts the alignment, endangering the gods, installations and nearby communities. Oth'varen recognises a failure resembling the First Anchor catastrophe.
- He gives the player and distributed teams the necessary corrections and remains at the central installation to stabilise the transition. His transformed nature permits exceptional endurance, but his magical reserves remain finite.
- The effort kills him after he sees the alignment hold, before Nhal's defeat. He is not resurrected, cleansed of corruption, made a divine vessel or imprisoned as an enduring power source.
- The player and trained Guardians keep the network operating and complete the work with the Seven. His knowledge survives him; his death contributes directly to the threat that forces Nhal to shatter, without making him the sole saviour.
- His permanent loss affects the player, the Guardians and surviving Kel'vari communities. The earlier evacuation-death suggestion is superseded. The launch constraint that he survives remains unchanged.

**Still open:** the central site's name and location, exact dialogue and encounter staging, the possible founder attack and all five Conclave founders' individual death timings, sites and methods. The previously suggested founder-death table was not approved. These locks do not approve the entire Future Saga, fix an expansion count, or resolve the conflicting launch-inversion drafts.

**Affected documents:** both story decision ledgers, both Character Arcs copies, Oth'varen's derived note, Future Saga and Historical Timeline. Narrative decisions do not establish implemented gameplay.

## 2026-10-29 — Creator LOCK: Conclave deaths and final succession

> **SUPERSEDED IN PART:** retain the approved permanent endings, but the older
> founder order and story-phase placement below are historical where they differ
> from the [canonical 1–80 campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md).
> In that current sequence, Q145 kills Vaer'uun before Q156 kills Khor'vun; the old
> Khor'vun-before-Vaer'uun order and Vaer'uun-after-arrival placement do not apply.
> Use the canonical campaign for current quest order, causes and exact finale
> sequencing. Old Act bands, post-launch assumptions and unresolved-launch-ending
> warnings below do not reopen current outcomes.

**Status: USER LOCKED.** The creator explicitly agreed to Oma'vira dying in Act V, then approved and requested locking the proposed endings for the remaining four founders, including Su'vareth's surviving contingencies and the pre-combat confrontation between Thes'var and Oth'varen. This dated decision supersedes earlier draft statements that all founders survive launch or that these five fates remain undecided.

1. **Oma'vira — Act V.** Her Act IV encounter remains a limited projection. During Act V the player reaches her actual conditioning facility within the Major Anchor complex, breaks control systems, rescues captives where possible and kills her. The Anchor operation remains the act's central objective. Existing conditioned forces do not automatically recover; Khor'vun must rely more on willing troops and surviving forces after losing her specialist work.
2. **Su'vareth — investigation leading to the Veilbreaker.** At her concealed intelligence headquarters, the player combines evidence from several cells to identify her location and dismantle escape arrangements. Independent verification defeats her final deception; the player kills her and recovers incomplete evidence of the project. Her death breaks coordination without exposing every agent. Explicitly established contingency instructions remain active after her death; they are not evidence of resurrection or a false death.
3. **Khor'vun — Veilbreaker activation.** At its fortified approaches, he refuses withdrawal despite danger to his own forces and commits his remaining troops. The player defeats and kills him while opening an evacuation route for captives and expedition survivors. Activation has already passed its stopping point; the victory determines who escapes rather than reversing activation.
4. **Vaer'uun — after Nhal's arrival.** At a major manifestation site, Nhal's actions expose the gap between its purpose and his doctrine. Despite evidence that his followers are expendable, he knowingly chooses obedience and binds himself to the manifestation's communication working. The player dismantles its supports and kills him. His death ends the Conclave's central authority and contributes evidence for constraining Nhal's physical presence.
5. **Thes'var — final alignment.** The last living Conclave founder attacks supporting connections at a critical junction of the inverted network. Before combat, he and Oth'varen confront one another: Thes'var recognises inversion works but rejects its protective purpose and chooses to destroy it. The player defeats and kills him; his interference leaves cascading instability. Oth'varen completes the correction at the cost of his life, sees the alignment hold and dies before Nhal's defeat. The player and distributed Guardian teams sustain the working with the Seven. This supplements, rather than replaces, the locked Nhal disruption: Thes'var's sabotage compounds the disturbance.

**Historical 29 October sequence (SUPERSEDED where noted above):** Oma'vira → Su'vareth → Khor'vun → Vaer'uun → Thes'var → Oth'varen → Nhal's final shattering. Oth'varen briefly becomes the last living member of the original six scholars. The five founders receive permanent endings; surviving agents, forces and institutional consequences may continue.

**Historical 29 October scope (subject to the supersession above):** Timing by story phase, broad site functions, causes of death and consequences were locked in this dated record. Exact site names, expansion counts, levels beyond launch, dialogue and encounter mechanics remain open. Existing permanent alliance separation and solo access to the essential story remain in force. This is narrative canon, not implemented gameplay or approval of every other Future Saga proposal. The conflicting launch-inversion outcomes remain separately unresolved.

**Future development retained:** develop substantial recurring bosses below the Conclave and later Nhal, supporting dungeons and optional raids, with personal motives, histories, territorial or institutional power and consequences for defeat. Independent major threats should also exist. No specific roster, six-to-eight count, named new boss or raid production scope is approved; essential story conclusions remain solo-accessible.

**Affected records:** both decision ledgers, both Character Arcs copies, Future Saga, Historical Timeline and all six scholar notes. Detailed human campaign/quest/encounter packets still require a deliberate revision pass to incorporate Oma'vira's Act V death; older survival statements are superseded by this lock and are retained as draft history.

## 2026-10-30 — Level 1–60 launch restructure draft — Needs Review

> **SUPERSEDED:** this historical proposal is not current campaign authority.
> The later approved 1–80 campaign and current lock above resolve launch placement;
> do not read this record as reopening those decisions.

The creator requested a detailed narrative outline of the proposed five-act launch story ending with Nhal's shattering. The draft retains Act I 1–20, II 20–30, III 30–40, IV 40–50 and V 50–60; later bands can contain longer campaigns through XP pacing and substantial regional content. A level interval does not imply a fixed amount of playtime.

The new `Main_Story_1_60_Draft.md` under the vault's Campaigns folder follows the human protagonist and includes regional journeys, character relationships, staged revelations, the agreed founder-death order, the final alignment and a homecoming. Other peoples retain their own openings and faction-loyal routes. All essential outcomes remain solo-accessible.

**Proposal boundaries:** Oma'vira's move to Act II, first Shroud access in Act III, the mainland Chainworks location, and moving Oth'varen's death and Nhal's shattering into the launch finale are draft changes, not silent supersessions of earlier locks. The existing detailed campaign and quest registers remain historical review drafts until a deliberate reconciliation pass. The creator's request to commit this work does not approve its unratified events or establish implemented gameplay.



## 2026-11-12 — Covenant racial openings, Tidehold handoff and cast review — Creator LOCKED (documentation)

**Campaign boundary:** Each Covenant playable race (human, dwarf, Aelari, Korrath) has a distinct level 1–20 homeland campaign with a satisfying local conclusion. Do not impose a political-conspiracy template on the other three races; their exact plots remain OPEN. Each may seed subtle folklore, divine absence, ancient history or unexplained clues, but no active racial investigation is required to continue the shared campaign. The human Cassian investigation and live capture remain within the human-only opening, ending in Valecrown/Millhaven. Edric, the murdered counsellor, attended the Shattered Delegation as an authorised representative of the human crown within the Covenant delegation, not as an independent peace negotiator; Cassian benefited from his death but did not replace him at the delegation.

**Shared handoff:** After completion of the respective racial campaign, all four Covenant races receive an identical formal summons issued by High Ruler Corven's office, delivered by a suitable local contact with race-specific acknowledgement. The shared Covenant campaign begins at Tidehold at level 20. **Q035 is renamed `The Covenant Calls`** and becomes the universal summons/travel quest, no longer relying on Cassian's ledger, a human warrant or Q031. **Q036 `Four Peoples, One Harbour`** is Corven's common introductory briefing: he recognises proven local service without treating adventurers as famous heroes or enlisted soldiers, affirms the sovereignty of the four peoples, and grants narrowly bounded Covenant investigative authority. Q037's ordinary provision-depot irregularities follow naturally; do not prematurely disclose a coordinated supernatural conspiracy. Q032–Q034 remain optional human aftermath and must not gate Tidehold. Q031 remains the human custody/commission and Elara home-report closure, without granting alliance-wide authority. Update quest manifests, dialogue, dependencies and cross-race entry conditions together before claiming implementation is complete.

**Human cast decisions:** Elara stays rooted in Millhaven; Q184 `The Road Home` retains one shared quest/completion structure but has race-specific homeland, NPC and dialogue variants, with Elara as the human contact. Darian Cole stays a human soldier temporarily attached to Nessa's Northwatch support unit, grows into reliable logistics/rescue work, survives and later helps train recruits. Brenna Holt remains an independent regional merchant supporting Millhaven's recovery; Brenna and Darian are **unrelated**. Sister Anwen's `Sister` title belongs to a healing order, not a religious vocation. King Aldren and Covenant High Ruler Corven cooperate with mutual respect but occasionally disagree over the Dominion; no open feud. Aldren remains human monarch, not alliance High Ruler.

**Prior character/culture review decisions to carry forward:** Dwarven supreme racial title is High Thane (not High King), with subordinate thanes; Bromund is the approved High Thane name. Oth'varen's covert Guardian honorific is **Father** (without mandatory `The`), replacing `Grey Surveyor` in future player-facing drafts until his reveal; this is a trusted personal title, not a public religious office. Guardians remain completely clandestine. His transformed body is concealed until the Sixth Scholar revelation. Korrath Urodan remains wise, old and traditional, with productive tension against Tarek's approach. Veylan's sale of information should not reveal the buyer to the player prematurely; his Vaelari sympathy informs motivation without proving who received the information. Specific unrecorded dialogue and biographies from the voice review require separate verification rather than invented detail.

**Scope:** These are creator-approved narrative decisions. This entry records them, but does not by itself implement all dependent quest data, dialogue, cast sheets or runtime behavior.

## 19 November 2026 — Aelari homeland campaign and Q184 homecoming

- **Approved for further work:** The First Hunt, levels 1–20, covers 18 main quests and 16 side quests across Boughstead, Ridgewatch and Sylvaren. The approved outline, role roster and comparable atlas briefs support further authoring. Detailed dialogue, XP, rewards and exact map and service placements retain their review status; working names remain provisional.
- **Locked:** Q184 uses the shared quest and reward structure. The Aelari variant returns the player to Talan at Maerin’s orchard fence in Boughstead. The conversation completes the quest. The apprentice orchard walk is optional after turn-in. The Human variant remains Elara in Millhaven. The shared post-20 Covenant storyline remains in place.

[First Hunt dialogue scripts](Theia/Campaigns/Aelari_1_20_NPC_Dialogue_Scripts.md) · [Q184 finale dialogue](Theia/Campaigns/Human_80_Finale_NPC_Dialogue_Scripts.md#q184--the-road-home-race-specific-shared-epilogue)

## 2026-12-02 — Korrath atlas naming and progression correction (LOCKED)

Creator-confirmed Covenant Terrain & Zone Atlas (planning revision 4; supplied 2026-12-02): **K1 First Highlands (levels 1–6, 3.65 km²), K2 Wardstone Uplands (levels 6–12, 4.77 km²), K3 Drom Kar / Chronicle Basin (levels 12–20, 4.39 km²)**. Shared transition levels 6 and 12 are intentional. Existing boundaries, terrain and land areas are unchanged. Chapter titles are narrative labels, not zone names. The approved 24 main and 16 optional quests retain their order and objectives; individual quest level tuning is editorial, not executable content.
This supersedes the previous Korrath chapter level bands and unnamed K1/K2 placeholders only. Other races' later naming or progression decisions remain unaffected by the older atlas labels. See [approved arc](KORRATH_LEVEL_1_20_APPROVED_ARC.md) and [geography](KORRATH_LEVEL_1_20_ZONE_GEOGRAPHY_LAYOUT.md).

## 2026-12-02 — Covenant racial openings documentation consolidation

All four homeland campaigns now have documented narrative/catalogue baselines; [Covenant racial 1–20 overview](COVENANT_RACIAL_1_20_OVERVIEW.md) records the current coverage and source-specific status. Earlier statements that non-Human plots remain open are historical as of their date and superseded by the subsequent approved scopes (Aelari 19 November, Dwarven 1 December naming/campaign, Korrath approved arc). No extra plot approval is implied. Human Q001–Q034: 19 main/15 optional; Aelari 18/16; Dwarves 24/16; Korrath 24/16. Q035 onward excluded from totals. Narrative documents, NPC registers and conceptual geography belong only in the story repository. Game assets and executable implementation remain separate. No geography or story outcome is changed.

## 2026-12-02 — Korrath provisioner naming correction

At the creator's request, rename the K1 provisioner previously provisionally called Borin to **Vorun**. Preserve the established Dwarven Borin unchanged. Vorun's role, K1-S01 Highland Provisions association, and existing review status of quest endpoints and dialogue are unchanged. The selected replacement name is an editorial naming decision under the creator's rename instruction.


## 2026-12-09 — Shared Covenant 20–40 campaign structure

Creator approved integrating the proposed shared campaign into all four racial quest lines. Human canonical order and outcomes are retained; reuse Kar Durn, Sylvaren and Drom Kar quest chains, add six main and four optional Valecrown quests for non-Human visitors, adapt racial homecoming and transitions, retain second coastal expedition and shared convergence at Q066. Exact quest levels, dialogue, travel feasibility, runtime IDs and prerequisite implementation remain authoring work.

[Campaign framework](Theia/Campaigns/Covenant_20_40_Shared_Campaign.md).

## 2026-12-09 — Covenant 20–40 detailed authoring instruction

Creator authorised completing racial transitions, dialogue, prerequisites, levelling balance and NPC/zone documentation, followed by cross-race review. [Working authoring pass](Theia/Campaigns/Covenant_20_40_Authoring_Pass.md) and [shared register](Theia/Characters/Covenant_20_40_Zone_NPC_Register.md) record the expansion. No new plot outcomes or runtime approval implied; tuning and detailed validation remain reviewable.


## 2026-12-09 — unified level 40–80 continuation

Creator confirmed all four Covenant races share exactly the same level 40–80 questline, with occasional dialogue acknowledgments and a racial homeland variant of Q184. The distinct level 1–20 openings and approved level 20–40 routes remain unchanged. [Human](Theia/Campaigns/Human_1_80_Canonical_Campaign.md) · [Dwarven](Theia/Campaigns/Dwarven_1_80_Campaign_Outline.md) · [Aelari](Theia/Campaigns/Aelari_1_80_Campaign_Outline.md) · [Korrath](Theia/Campaigns/Korrath_1_80_Campaign_Outline.md).

## 2026-12-11 — Dwarven and Korrath Q184 homecomings (LOCKED)

Creator explicitly approved both revised homecomings as presented: Torven at the reclaimed hold entrance in Orndal, with references to Borin, Dagna, the Shaper and community rebuilding; Urodan at a village gathering place in First Highlands, with references to Tarek, the Keeper, remembrance and freedom to question. The dialogue variants in the [finale scripts](Theia/Campaigns/Human_80_Finale_NPC_Dialogue_Scripts.md#q184--the-road-home-race-specific-shared-epilogue) are approved. Both Q183 reports remain required; the conversation completes Q184 using the shared reward structure. No compulsory subsequent activity, disclosure of confidential finale evidence or new story outcomes. Exact coordinates, performance and runtime implementation remain separate.

## 2026-12-11 — Q169 unfinished custody after Oth'varen's death

Under creator instruction to resolve the outstanding edge case, the editorial resolution is: if the authenticated Oth'varen conversation was completed before the Q181 death event, retain its durable evidence and allow only the remaining journal custody/record-preservation objectives to finish with the already authorised custodians. No new acceptance, renewed audience, substitute interpreter, automatic completion or duplicate reward. If the conversation was incomplete at death, expire as previously locked. Completed quests remain completed. This extends the November cutoff without changing story outcomes; runtime enforcement remains pending.

## 13 December 2026 — Orc civilization foundation

**Creator approval:** Replace the earlier six-Great-Clan model with three Great Clans and corresponding grassland zones: Drumak (Flame, O1), Broggan (Stone, O2), Skarn (Storm, O3). Retain the heavy, rugged Orcish naming style. The approved histories, cultural identities and leaders are recorded in [Orcs](Theia/Lore/Peoples/Orcs.md): Drogun and Mogra, Uldrok and Gronda, Mogdar and Zogra (champion and shaman respectively). Ancestral spirituality is shared; no separate Spirit, River or Wild Great Clan remains. The postwar pact has no formal proper name. Each clan retains autonomy; the ancient racial capital, reclaimed together after the war, is neutral ancestral ground for sacred gatherings and peaceful dispute resolution, not a royal or centralized political seat. No permanent Orc High Chief is established. Martial honour is the central theme of the Orc 1–20 campaign. Capital name, exact map placement, succession mechanics, detailed quest content and Dominion-wide government remain open. This supersedes incompatible earlier clan-count and capital-origin concepts; historical source records remain provenance.

## 13 December 2026 — Vaelari cultural and homeland foundation

**Creator approval:** Vaelari culture emphasizes discovery, knowledge and magical mastery, with curiosity and arrogance as contrasting tendencies; preserve civilian diversity and the deliberately stark, precise aesthetic. Scholastic orders and First Archon Selrion form the leadership foundation. Lock formal, angular naming style and three connected mountain-lake zones: V1 Veltharis (levels 1–7), V2 Thalveris (8–14), V3 Lorinthal (15–20, racial capital). The campaign explores knowledge and responsibility. See [Vaelari lore](Theia/Lore/Peoples/Vaelari.md) for approved geography, history and visual identity. Exact boundaries, additional NPCs, institutional details and quest implementation remain open.

## 2026-12-13 — Racial campaign gameplay baseline (LOCKED)

Creator-approved: all eight racial 1–20 campaigns must use meaningful combat and adventure to drive story progression, with varied enemies and objectives, exploration, discoveries, escalating danger and memorable climactic encounters. Lore should emerge primarily through action, dialogue and consequences, not extended reading or repetitive procedural tasks. Quiet civilian and character moments provide contrast. Preserve each race's cultural identity. Combat density should be comparable across races; no numerical quota or automatic rewriting of existing approved quests is implied. Existing campaigns require a separate review against this standard. The approved Vaelari escalation (Veltharis disturbances, Thalveris ruins and boss, Lorinthal containment crisis and major battle before Selrion's audience) is recorded in [Vaelari lore](Theia/Lore/Peoples/Vaelari.md). Detailed quest design and runtime implementation remain open.

## 2026-12-13 — Veltharis homeland adventure (LOCKED)

Creator-approved V1 narrative outline, extending rather than replacing the Vaelari foundation:

- Levels 1–2: Selvaris, the main lakeside settlement, introduces civilian life through guards, farmers and artisans. Protect agricultural workers from aggressive wildlife and recover supplies from abandoned farms.
- Levels 3–4: Vareth Quay and surrounding wetlands; missing fishing boats, aggressive aquatic predators and malfunctioning irrigation mechanisms. Rescue survivors, explore flooded passages and discover disturbances affecting magical infrastructure.
- Levels 5–7: Lower Observatory and Ruins of Eltharis; rogue constructs, magically altered creatures and evidence of experimentation further up the mountain. A substantial underground encounter beneath the irrigation network culminates in defeating a powerful altered creature, protecting settlements and establishing a lead into Thalveris.
- Recurring local cast: Magistrate Therion (pragmatic administrator prioritising civilian safety), Captain Veyrath (experienced local guard commander and principal military contact), Scholar Letharis (curious but responsible researcher investigating the disturbances).

This is a local magical crisis, with no immediate Conclave attribution. Preserve the gradual wider campaign revelations, approved zone geography and action-driven gameplay baseline. Individual quest scripts, exact locations, enemy and boss identities, encounter tuning and runtime implementation remain open. No game assets are affected.

## 2026-12-13 — Vaelari level 1–20 connected homeland arc (LOCKED)

Creator approved the connected three-zone adventure, extending the already locked Veltharis outline. The research originally sought to improve magical infrastructure, agriculture and civilian life. Researchers encountered an unexplained phenomenon but continued despite risks because of professional pride, ambition and academic competition. The arc progresses from civilian consequences in Veltharis, through institutional reluctance to acknowledge failure in Thalveris, to accountability in Lorinthal. This is a self-contained local crisis; no Conclave involvement is established or revealed. Scholar Letharis recurs across zones to maintain character continuity.

### V2 Thalveris (8–14)
- Levels 8–9: arrive with evidence from Veltharis; scholastic orders disagree over findings while the player defends mountain settlements against rogue constructs and altered creatures. Principal academic settlement working name: Valthren.
- Levels 10–11: abandoned research facilities, mountain caverns, ancient elven ruins, expeditions and rescue of missing researchers; uncover evidence that experiments continued despite instability.
- Levels 12–14: substantial underground research complex, malfunctioning constructs, unstable manifestations and a major encounter against an escaped experimental guardian. A regional disaster is averted; records point to continued related research in Lorinthal.
- Proposed local cast for detailed development: Archmagister Velrion (ambitious advocate of calculated risk), Scholar Serathis (questions safety), Commander Thalren (protects settlements and expeditions). Preserve non-villainous intellectual disagreement. Optional hunting, missing caravans and ruin exploration provide variety.

### V3 Lorinthal (15–20)
- Levels 15–16: bring evidence to the racial capital; institutional reluctance gives way to visible disturbances. Assist the city guard, protect citizens and investigate damaged infrastructure.
- Levels 17–18: discover continued research in sealed chambers beneath the city; restricted precincts, underground archives, combat and rescue missions.
- Levels 19–20: catastrophic containment failure threatens part of the capital. Fight alongside the guard against magical creatures and rogue constructs, then descend into the research complex for the final confrontation.
- Proposed local cast for detailed development: High Magister Vaelthron (also rendered Velthron in spoken outline; final spelling to confirm), Commander Serynth, and existing canon First Archon Selrion.
- Following the final battle, Selrion recognizes the player's achievements, acknowledges institutional failures and demands greater oversight, without condemning knowledge or abandoning research outright. The thematic resolution is responsibility for the consequences of discovery.

The action-led gameplay baseline remains binding. Detailed quest lists, scripts, final local names and cast biographies, the nature of the unexplained phenomenon, boss identities, precise map placement, numerical encounter tuning and runtime implementation remain open. No existing approved quests or game assets are changed.

## 2026-12-13 — Vorrath cultural and homeland campaign foundation (LOCKED)

Creator-approved direction, extending existing ancestry, religious exile and storm-coast canon. The Vorrath emphasize devotion, personal transformation, endurance and overcoming limitations, contrasting with Korrath preservation and restraint. Faith is a source of strength and potential conflict, not universal fanaticism. Religious authorities guide law, education, ceremonies and interpretation of the Ascendant's teachings; military commanders retain responsibility for defence and warfare. Storms are understood as natural trials, not divine punishment; helping others endure hardship is honourable. Determination and conviction are strengths; believing suffering is always necessary for growth is a potential weakness. Architecture features weathered dark coastal stone, monumental stairways, carved pillars, fortified harbours and ocean-facing temples. Naming style is deep, resonant and ceremonial, with sounds such as Vor, Thar, Zhor, Rath and Vek; examples are not approved proper names.

### Homeland and level 1–20 campaign

Three connected storm-coast zones, linked by roads and coastal sea routes (no new runtime travel mechanics implied). The campaign explores faith, endurance and responsible use of divine gifts, with action-led gameplay and a self-contained local resolution.

- Levels 1–7: fishing villages, cliff shrines, dangerous storms, wrecked ships and sea creatures. Defend settlements and shrines, rescue survivors, hunt dangerous creatures and aid travellers. Proposed recurring roles: young cleric mentor, harbour defender and village elder who interprets storms.
- Levels 8–14: fortress monasteries and ancient sanctuaries along the cliffs. Protect pilgrims, investigate competing interpretations of faith, confront zealots imposing dangerous trials and battle creatures resulting from misused religious rites. No new divine intervention or magic-system rule is established.
- Levels 15–20: sacred racial capital with monumental temples and fortified harbour exposed to ocean storms. A radical religious order attempts to invoke a dangerous storm trial threatening the city. Fight alongside harbour guards and loyal clerics, stop the ritual and confront a former mentor leading it. The resolution demonstrates that genuine strength is perseverance guided by wisdom, not inflicting suffering for its own sake.

Preserve existing divine history, the reciprocal Korrath/Vorrath ancestry decision, and later campaign reveal timing. No Conclave connection is established. Exact zone names and boundaries, capital name, named local NPCs, religious ranks, the identity and relationship of the former mentor, ritual mechanics, detailed quests, boss identities and runtime implementation remain open. The universal racial gameplay baseline applies. No game assets or existing quests are changed.

## 2026-12-13 — Vorrath zone names and shared Troll language (LOCKED)

Creator-approved names: Vorak Coast (levels 1–7; fishing settlements, cliff shrines, wrecks and sea caves); Tharok Reach (8–14; cliff fortresses, monasteries, pilgrim roads and storm-swept plateaus); Rath Kavor (15–20; sacred racial capital, monumental temples and fortified harbour). Korrath and Vorrath share one ancestral Troll language with regional dialects, not separate languages. Shared naming roots remain recognizable; exact vocabulary and literal etymologies are open. Exact map boundaries and local settlements remain open.

## 2026-12-15 — Halfling cultural foundation and level 1–20 homeland arc (LOCKED)

Creator-approved: preserve Keeper creation, Seeker worship, guild governance, ancestral underground-valley cities, modern surface capital and historic Orc protection of Halfling refugees. Culture emphasizes ingenuity, curiosity, resourcefulness and cooperation; engineers, inventors, explorers, traders, farmers and craftspeople contribute to civic life. Professional reputation and practical achievement matter. Commercial ambition and innovation without adequate regard for consequences are potential weaknesses, not universal traits. Visual identity: fertile river valleys, mills, workshops, terraced settlements, elaborate bridges and ancestral underground ruins.

- **Rivermeet Vale (levels 1–7):** River towns, mills, workshops, markets and caravans. Help communities, defend trade routes, repair damaged mills, clear dangerous creatures from irrigation tunnels and test inventions. Introduce a respected guild mentor and the cooperative guild ethos.
- **Deepway Warrens (levels 8–14):** Ancestral underground cities, collapsed passages, surviving trade routes, ancient mechanisms and guardians. Explore ruins, rescue or protect travellers, confront underground predators and malfunctioning mechanisms, and uncover the consequences of guild rivalry and unsafe shortcuts. Keep exploration adventurous rather than uniformly grim.
- **Brightwater Conflux (levels 15–20, racial capital):** Surface city at a major river crossing, with layered bridges and guild halls. An ambitious guild experiment threatens trade routes, public safety and civic trust. The player protects citizens and infrastructure and resolves the crisis through meaningful combat, adventure and cooperation. The respected mentor acknowledges their mistakes and assists the resolution rather than becoming the final villain; redemption and accountability distinguish this ending from the Vorrath arc.

One continuous local homeland adventure, not three unrelated guild disputes or a world-spanning conspiracy. No Conclave connection is established; preserve later revelation timing. The universal racial gameplay baseline applies. Exact map boundaries, settlements, NPC names and biographies, guild identities, experiment mechanics, enemy and boss identities, individual quests and runtime implementation remain open. No game assets are changed.

## 2026-12-15 — Deepway Warrens settlements and principal cast (LOCKED)

Creator approved the following level 8–14 Halfling homeland details:
- Coppergate: inhabited, fortified underground trading settlement at the entrance to the ancestral cities; principal quest hub.
- Underwick: ancient, partially reclaimed city with workshops, abandoned residential districts and extensive ancestral machinery.
- The Hollow Ways: network of collapsed and forgotten passages, ruined settlements and underground waterways, supporting exploration and combat.
- Guildmaster Harlan Brasswick: oversees excavation and restoration under commercial pressure.
- Forewoman Bessa Flintwell: practical engineer prioritising worker safety and challenging questionable guild decisions.
- Warden Rollo Deepfoot: commands underground patrols protecting merchants and excavation teams.
- Recurring proposed Rivermeet characters Pippa Reedbrook and Tovin Gearwell continue here as exploration companion and inventor involved in restoring ancestral machinery respectively. Their broader Rivermeet details remain pending separate approval.
- Adventure includes rescues, burrowing creatures, ancient mechanical guardians, treasure chambers and rival expeditions. A major encounter in an abandoned engineering complex reveals recovered machinery is being incorporated into a larger Brightwater Conflux project, leading into the capital arc.

Preserve the approved mentor redemption ending and action-led gameplay baseline. Exact map placement, quest scripts, boss identity, mechanics and runtime implementation remain open. Rivermeet settlement names and Brightwater local cast are not locked by this decision. No game assets changed.

## 2026-12-15 — Rivermeet Vale and Brightwater Conflux homeland details (LOCKED)

Creator approved the remaining two Halfling zone outlines, settlements, principal cast and capital resolution, completing the three-zone narrative foundation alongside the previously locked Deepway Warrens details.

### Rivermeet Vale (levels 1–7)

- Willowford: starting village, farms, irrigation channels and small watermills; introduces everyday Halfling life.
- Cogbrook: workshop town of engineers, inventors and craftspeople; introduces guild life.
- Barleybridge: fortified trading settlement at a major river crossing, providing access to Deepway Warrens.
- Master Tovin Gearwell: respected, generous and enthusiastic inventor and guild mentor, sometimes overconfident in his inventions.
- Captain Merrin Stonefoot: local militia commander protecting settlements and trade caravans.
- Pippa Reedbrook: young explorer and cartographer, recurring adventure companion across the three zones.
- Opening adventure is lively and adventurous, with malfunctioning inventions, dangerous wildlife, caravan rescues and underground exploration, gradually escalating into a serious investigation. Tovin and Pippa provide continuity into Deepway Warrens; their Rivermeet roles are now approved, resolving the earlier pending status.

### Brightwater Conflux (levels 15–20; racial capital)

Bustling surface capital at the meeting of two major rivers, with elaborate bridges connecting districts.
- Guildheart: political and commercial centre, guild council chambers, markets and guild headquarters.
- Ironwheel Quarter: industrial workshops, foundries and experimental machinery.
- Rivercross Docks: trading harbour and distribution hub.
- Oldwater Vaults: underground chambers integrating ancestral machinery with modern infrastructure.
- First Councillor Elara Copperwick: elected representative of the guild council.
- Commander Bram Oakfoot: responsible for capital defence.
- Guildmaster Osric Cogsworth: principal advocate for the ambitious river regulation project, ignores safety warnings to meet commercial deadlines.

Levels 15–16: explore the living capital, meet the council, protect trading shipments and help prepare the river regulation system. Establish relationships with people whose livelihoods depend on it. Levels 17–18: investigate minor failures and damaged floodgates, rescue missing engineering crews, uncover ignored warnings; Tovin questions his involvement as recovered Deepway machinery is integrated into the system. Level 19: catastrophic failure floods lower districts, destabilizes bridges and causes mechanical guardians to become hostile; fight alongside the militia and evacuate civilians. Level 20: descend into Oldwater Vaults with Tovin and Pippa, confront an enormous uncontrollable ancestral engineering construct while Tovin works to disable the machinery and Pippa guides rescue teams through underground passages.

After victory the guild council publicly acknowledges its failures, Osric faces a formal guild inquiry, Tovin accepts responsibility and earns the opportunity to redeem himself through reconstruction, and the guilds cooperate to rebuild. The player is celebrated for uniting the guilds as well as defending their homeland. Preserve the established distinction from the Vorrath fallen-mentor arc: Tovin assists the resolution, not the final villain. Optional adventure directions include competitive invention trials, river pirates, smuggling, treasure hunting and helping merchants.

Preserve existing Halfling ancestry, guild governance, later campaign revelation timing, local scope and universal racial gameplay baseline. Nemi Brindlewick retains her existing military role and review status; no new homeland role is established. Individual quest scripts, exact map placement/boundaries, guild procedural details, final boss proper name, encounter mechanics and runtime implementation remain open. No game assets changed.

## 2026-12-15 — Vorrath homeland settlements, principal cast and connected finale (LOCKED)

Creator approved the three-zone settlement and character proposals, extending the locked cultural foundation, zone names and shared Troll language. Preserve a self-contained, action-driven adventure about faith, endurance and wisdom, with a gradual personal conflict rather than a condemnation of Vorrath religion.

### Vorak Coast (levels 1–7)

- **Vornak:** fortified fishing town and main quest hub.
- **Kareth:** smaller coastal village surrounding an ancient shrine.
- **Cleric Zharok:** the player's spiritual mentor, initially compassionate, respected and courageous; fights alongside the player and earns their trust. His conviction that hardship builds strength gradually develops into an extreme belief in deliberately imposing suffering.
- **Harbour Warden Torvak:** experienced coastal defender and principal local military contact; values practical action and civilian protection.
- **Elder Uratha:** respected village elder who interprets storms and preserves ancestral traditions; teaches that faith should help people endure suffering, not deliberately create it.
- Defend fishing communities and shrines, rescue shipwreck survivors, hunt dangerous coastal creatures, aid travellers and explore sea caves. Establish genuine relationships before Zharok's beliefs become more extreme.

### Tharok Reach (levels 8–14)

- **Thar Vok:** fortified monastery overlooking the ocean, main settlement and centre of religious education. Editorial spelling follows the written proposal; the spoken recap rendered the name Tharok. The zone itself remains Tharok Reach.
- **Kharoth:** mountain pilgrimage settlement providing shelter, supplies and protection to travellers.
- **The Steps of Ascension:** ancient sacred complex built into coastal cliffs, traditionally used for spiritual trials.
- **High Cleric Vorath:** respected religious teacher who believes devotion must be guided by compassion.
- **Warden Dravok:** responsible for protecting pilgrimage routes.
- **Sister Rathara:** healer who questions increasingly dangerous trials and cares for those affected.
- Zharok returns; show his changing beliefs gradually through dialogue, decisions and consequences. Protect pilgrims, battle mountain predators, explore ancient sanctuaries, rescue people abandoned during dangerous trials and confront creatures resulting from misused rites. A major encounter follows an unauthorized ritual going wrong at the Steps of Ascension. Zharok interprets the disaster as insufficient conviction rather than a reason for restraint, establishing the transition into Rath Kavor. Torvak's correspondence may maintain contact with ordinary coastal concerns.

### Rath Kavor (levels 15–20; racial capital)

Monumental terraced coastal city, temples overlooking a fortified harbour.
- **The Ascendant's Crown:** central temple complex and seat of religious authority.
- **The Pilgrim's Rise:** residential and ceremonial district accommodating pilgrims.
- **Stormwatch Harbour:** fortified harbour, naval headquarters and commercial centre.
- **The Sanctum of Trials:** ancient religious sanctuary beneath the city, site of the final confrontation.
- **High Prelate Zarath:** supreme Vorrath religious leader; this establishes the approved capital title rather than importing a Vaelari First Archon title.
- **Commander Kharvak:** responsible for capital defence.
- **Archivist Othara:** scholar of ancient religious teachings, challenges Zharok's extreme interpretations.
- Levels 15–16: experience the living capital, assist defenders and participate in traditional religious ceremonies.
- Levels 17–18: Zharok gathers followers and prepares an unauthorized city-wide storm trial.
- Level 19: a devastating storm strikes as the ritual unfolds; battle hostile creatures, protect civilians and help defend the harbour alongside loyal clerics and military forces.
- Level 20: descend into the Sanctum of Trials, confront the former mentor Zharok and stop the ritual. He genuinely believes his actions strengthen his people despite the danger. The resolution demonstrates that protecting others is itself an expression of devotion and strength. Vorrath society rejects his extreme interpretation while retaining its religious identity.

No new Conclave involvement, divine intervention or magic-system rule is established. Preserve the existing ancestry, religious history, shared Troll language and later campaign reveal timing. Warden Shorvek Tal retains his existing review status and role; no new homeland role is assigned. Zharok's ultimate fate after defeat, exact map boundaries and placements, additional settlements, local NPC biographies, individual main and optional quest scripts, boss identities other than Zharok, detailed religious rites and mechanics, and runtime implementation remain open. No game assets changed.

## 2026-12-15 — Orc level 1–20 homeland campaign (LOCKED)

Creator approved the connected three-zone campaign, capital name Urgath, Broken Oath faction, Warlord Ghorund and closing ceremony. Creator reiterated that there are exactly **three Great Clans**: Drumak (Flame), Broggan (Stone), Skarn (Storm). This preserves and does not reopen the December 13 reduction from six. The six leaders are two per clan, not six clans. No additional Great Clan or permanent supreme leader is introduced.

- **Drumak (1–7):** Goruk, fortified agricultural starting settlement with communal forges and training grounds; Durgan Hold, mining and industrial settlement with armouries; Ashen Plains, grasslands with abandoned settlements, ancient battlefields and outlaw encampments. Champion Drogun and Shaman Mogra guide the player. Levels 1–2 protect farmers, hunters and miners from wildlife; 3–4 defend trade caravans and isolated settlements against organized outlaws; 5–7 uncover deliberate interception of supplies intended to provoke Drumak–Broggan conflict. Assault an occupied fortress, defeat its commander and recover evidence leading to Broggan. Kargun, Drumak blacksmith, supports equipment and supplies. Drogun recurs as mentor.
- **Broggan (8–14):** Grondak Hold, administrative and military fortress; Durmok Crossing, fortified bridge and trade settlement; Broken Ramparts, ancient defensive complex dating to the Divine War, partly ruined and occupied by outlaws. Champion Uldrok and Shaman Gronda guide the player; Uldrok initially distrusts Drumak. Levels 8–9 bring evidence; 10–11 defend caravans, reinforce settlements, rescue scouts and uncover deliberate provocations; 12–14 defend against coordinated assault, counterattack the Broken Ramparts and defeat a major enemy, uncovering plans to disrupt the sacred capital gathering. Drogun arrives personally to help rebuild trust with Uldrok. Brugha, Broggan scout, assists the investigation.
- **Skarn (15–20):** Gorvash, permanent gathering settlement with stables, markets and training grounds; Thunderhorn Plains, hunting grounds, nomadic camps and ceremonial monuments; **Urgath**, ancestral racial capital on an elevated plateau in the O3 vicinity, neutral ground belonging equally to all three clans. Champion Mogdar and Shaman Zogra guide the player. Levels 15–16 hunting expeditions, martial challenges, camp defence and scout rescues; 17–18 uncover the outlaws' plan to break the confederation by targeting the sacred gathering; 19 defend Urgath as Drogun, Uldrok and Mogdar unite their forces; 20 counterattack and defeat Warlord Ghorund. Rokgar, Skarn mounted warrior, assists the defence.
- **Broken Oath:** breakaway military faction of disaffected warriors drawn from across the three clans, not a fourth Great Clan or a representative of any whole clan. Its leader, Warlord Ghorund, a formerly respected commander, believes cooperation weakens Orcish civilization and seeks supremacy through conquest, exploiting historical rivalries. No Conclave connection is established.
- **Resolution:** all six leaders (Drogun and Mogra, Uldrok and Gronda, Mogdar and Zogra) gather at Urgath's ancient sanctuary of the Warrior. The clans collectively recognize the player's service as a trusted representative of their people, without assigning new clan membership or elevating the player above champions. Clans retain autonomy and reaffirm their sacred agreement; no permanent High Chief, monarchy or centralized supremacy. Honour is earned through protecting one's people, and unity need not diminish identity or strength. This provides a narrative bridge into travel beyond the homeland at level 20 without fixing later routes.
- Optional adventures include martial arena challenges, ancestral tombs, legendary hunts, ancient weapon recovery, livestock defence and traveller rescues.

Preserve existing ancestry, Warrior worship, historical Halfling partnership, distinct clan identities, later revelation timing and action-led racial gameplay baseline. Exact map placement, additional NPCs, Ghorund's ultimate fate after defeat, other boss names, detailed quests and encounter/runtime implementation remain open. Captain Rukhan Graal retains existing review status and role. No game assets changed.

## 2026-12-15 — Vaelari homeland settlements, principal cast and narrative refinements (LOCKED)

Creator approved continuation of the proposed final homeland foundation. Extend the locked Veltharis and connected 1–20 outlines without changing their established events.

### Thalveris (levels 8–14)
- **Valthren:** principal academic settlement; previously a working name, now adopted.
- **Serathen Terrace:** mountainside residential and agricultural settlement supporting academic institutions.
- **Asterion Observatory:** major research centre overlooking the mountain lake, with competing scholastic orders.
- **Vaults of Therys:** ancient underground complex partly converted into a modern research facility; site of the established zone finale against an escaped experimental guardian.
- **Archmagister Velrion:** advocates calculated research risks; **Scholar Serathis:** questions experiment safety; **Commander Thalren:** protects mountain settlements and expeditions. Confirm these previously proposed roles and names.
- **Artisan Maerith:** engineer maintaining magical infrastructure, representing civilian concerns.
- Scholar Letharis continues from Veltharis, interpreting evidence alongside the player. Optional directions include mountain hunts, stranded researcher rescues, relic recovery, settlement defence and forgotten elven ruins.

### Lorinthal (levels 15–20)
- **The Silver Promenade:** commercial and residential heart, plazas, gardens, merchants and artisans.
- **The Scholastic Spires:** prestigious academies, scholastic orders and libraries.
- **The Archon's Terrace:** seat of government, residence and ceremonial chambers of First Archon Selrion.
- **The Sealed Arcanum:** underground research complex, site of the established capital containment crisis and final battle.
- Preserve **First Archon Selrion** as established ruler; confirm **High Magister Vaelthron** (written spelling, resolving earlier spoken Velthron) as research overseer and **Commander Serynth** as capital military contact.
- **Archivist Elanthir:** historian helping uncover suppressed earlier research warnings.
- Letharis remains a recurring ally; Maerith can return to help protect civilian magical infrastructure.
- Optional directions include arcane duelling, stolen relic recovery, escaped magical creatures, ancient archives and civilian assistance.

### Connected character and thematic refinements
The crisis concerns misunderstood magical forces rather than an engineering or commercial project, distinguishing it from the Halfling arc. The precise phenomenon and magic mechanics remain open; no new magic-system rule is established. Vaelthron genuinely believes the research will benefit civilization; intellectual arrogance blinds him to its dangers rather than deliberate malice defining his role. Letharis develops from a relatively junior researcher into a respected voice whose judgment earns Selrion's recognition. Following the final battle, Selrion honours the player at the Archon's Terrace, acknowledges academic failures and reaffirms responsible discovery. He asks the player to represent Vaelari interests beyond the homeland, providing a narrative bridge to Dominion 20–40 without fixing a specific route or quest implementation.

Preserve existing Veltharis names and cast, local scope, no established Conclave involvement, later revelation timing and the universal action-led gameplay baseline. Ilyss Varen retains existing review status and role; no new homeland role is assigned. Exact map boundaries, further NPC biographies, individual main and optional quests, boss proper names, the exact magical discovery, encounter tuning and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Orc Drumak opening quest outline (LOCKED)

Creator explicitly approved the opening outline. Use the Dwarven level 1–20 questline, rather than Human, as the authoring benchmark for all four Dominion races: structure, narrative depth, pacing, objective variety, main and optional coverage, dialogue, NPC development and zone transitions. Dwarven baseline is 24 main / 16 optional concepts; exact Dominion counts remain subject to detailed design.

Goruk opens during seasonal gathering preparations. Champion Drogun introduces martial responsibility, Shaman Mogra anchors ancestral traditions, and Kargun the blacksmith recurs throughout the opening. Approved early main quest concepts (approximately levels 1–3):

- **The First Oath:** introduction to Orcish combat, traditions and warrior responsibility.
- **Beyond the Palisade:** protect farmers and investigate missing livestock.
- **Blood and Iron:** escort miners and secure forge materials.
- **The Missing Hunters:** search for an overdue hunting party.
- **Ashes on the Road:** investigate a destroyed supply caravan, first hint of organized outlaw activity.

Optional directions: hunting, crafting, ancestral rituals, exploration and small civilian stories. Establish personal connections and Flame Clan culture before expanding to Durgan Hold and revealing the Broken Oath conspiracy. Exact quest levels, dialogue, objectives beyond these concepts, NPC placements, remaining quest catalogue and runtime data are open. Existing three-clan canon and zone boundaries remain unchanged. No game assets changed.


## 2026-12-15 — Drumak middle quest progression (LOCKED)

Creator approved the proposed Durgan Hold progression (approximately levels 3–5), following the five locked Goruk opening concepts.

- **The Road to Durgan:** escort a supply caravan through dangerous territory.
- **Fires of the Forge:** help restore production disrupted by attacks on mining settlements.
- **An Enemy Among Us:** investigate stolen weapons and discover Orcish outlaws drawn from multiple clans.
- **Honour Before Vengeance:** prevent Flame Clan warriors retaliating against innocent Stone Clan traders. Drogun teaches discipline over anger.

Optional adventure directions: abandoned mines, wounded veterans, blacksmithing, escaped war beasts and an ancient battlefield. Reveal the Broken Oath conspiracy gradually; the outlaws are not a fourth clan and no whole clan is implicated. Exact quest tuning, dialogue, optional quest scripts and later encounters remain open. No game assets changed.


## 2026-12-15 — Drumak Ashen Plains finale (LOCKED)

Creator approved the final Drumak main quest section (approximately levels 5–7), following the nine previously locked Goruk and Durgan Hold concepts.

- **Embers of the Past:** explore an ancient battlefield with Shaman Mogra and learn of historical clan sacrifices.
- **Tracks Across the Ashes:** follow a missing supply convoy and discover outlaw encampments.
- **A Warrior's Duty:** rescue captured traders and warriors from the Flame and Stone Clans.
- **Breaking the Siege:** fight alongside Drogun's warriors to reclaim the occupied fortress.
- **The Broken Oath:** defeat the local outlaw commander and recover evidence of deliberate attempts to turn Drumak and Broggan against one another.

The fortress assault includes allied warriors fighting beside the player. Following victory, Drogun entrusts the player with delivering the recovered evidence to Champion Uldrok in Broggan; Mogra warns that historical rivalries will complicate persuasion. Drumak now has 14 approved main quest concepts and an approved planning target of six substantial optional quests with civilian stories, exploration and combat variety. Individual optional concepts, exact levels, dialogue, boss name, encounter mechanics and runtime implementation remain open. Preserve exactly three Great Clans; the Broken Oath is an outlaw faction, not a clan, and no Conclave connection is established. No game assets changed.


## 2026-12-15 — Drumak optional quest catalogue (LOCKED)

Creator explicitly approved all six optional quest concepts:

- Goruk (levels 1–3): **The Last Hunt** — accompany an ageing hunter on a final expedition to honour a promise to his fallen brother; **A Smith's Promise** — help Kargun recover materials and forge a ceremonial weapon for a young warrior preparing for their first oath.
- Durgan Hold (levels 3–5): **Beneath the Mountain** — explore an abandoned mine, rescue trapped miners and defeat its resident creature; **The Unbroken Warrior** — help a wounded veteran rediscover purpose by training young warriors and defending livestock from escaped war beasts.
- Ashen Plains (levels 5–7): **Echoes of the Fallen** — explore an ancestral tomb, recover ceremonial relics and help Mogra restore a forgotten memorial; **The Beast of the Ashen Plains** — multi-stage legendary beast hunt culminating in an optional boss encounter.

Drumak now has 20 approved quest concepts (14 main, six optional). Preserve independent civilian, cultural, exploration, crafting and combat stories rather than linking all quests to the Broken Oath. Exact levels, dialogue, additional NPC and boss names, detailed objectives and runtime implementation remain open. Dwarven questline remains the authoring benchmark. No game assets changed.


## 2026-12-15 — Broggan level 8–14 quest catalogue (LOCKED)

Creator approved the entire Broggan outline in one pass, following Drumak's 20 approved concepts. Retain Grondak Hold, Durmok Crossing and the Broken Ramparts, with Champion Uldrok, Shaman Gronda and Scout Brugha as principal contacts.

### Main quests (14)

Grondak Hold (approximately levels 8–9):
1. **An Unwelcome Messenger:** deliver Drogun's evidence to a suspicious Uldrok.
2. **Earned Respect:** accompany Stone Clan warriors on a defensive expedition and demonstrate intentions through action.
3. **The Silent Watch:** investigate a remote watchtower whose garrison has disappeared.
4. **Blood on the Trade Road:** work with Brugha to expose fabricated evidence implicating Flame Clan warriors in attacks.

Durmok Crossing (approximately levels 10–11):
5. **The Broken Crossing:** help restore the damaged trade bridge.
6. **Behind Enemy Lines:** infiltrate an outlaw encampment and rescue captured scouts.
7. **The Weight of History:** accompany Gronda to an ancestral monument and learn the roots of clan distrust.
8. **An Unexpected Ally:** Drogun arrives personally with supplies and warriors.
9. **Stand Together:** defend Durmok Crossing alongside both clans against a Broken Oath assault.

Broken Ramparts (approximately levels 12–14):
10. **The Gathering Storm:** uncover preparations for a major offensive against Grondak Hold.
11. **Hold the Line:** defend Grondak Hold with Uldrok, protecting civilians and reinforcing vulnerable positions.
12. **Into the Ramparts:** counterattack the ancient occupied defensive complex.
13. **The Price of Betrayal:** defeat the regional Broken Oath commander and uncover Warlord Ghorund's plans to attack the sacred gathering in Urgath.
14. **Brothers in Arms:** witness Drogun and Uldrok reaffirm their alliance; Uldrok entrusts the player with warning Champion Mogdar in Skarn.

### Optional quests (6)
- **The Stoneworker's Legacy:** help a family restore an ancestral monument damaged by a landslide.
- **The Mountain King:** track and defeat a legendary mountain beast.
- **The Forgotten Garrison:** explore an abandoned military outpost and discover the history of its defenders.
- **A Mother's Vigil:** search for a missing young warrior whose mother refuses to abandon hope.
- **The Shieldmaker's Challenge:** recover rare materials and participate in traditional Stone Clan craftsmanship.
- **Beneath the Ramparts:** explore forgotten chambers beneath the Divine War fortifications, culminating in an optional boss encounter.

Uldrok's gradual recognition of his own assumptions is the central character arc. Drogun earns respect through actions, Gronda provides historical and emotional perspective, and Brugha is the recurring investigative ally. The clans cooperate voluntarily while retaining autonomy; exactly three Great Clans remain, and the Broken Oath is not a clan. No Conclave involvement is established. Broggan has 20 approved quest concepts (14 main, six optional); cumulative Orc total is 40 (28 main, 12 optional). Dwarven campaign remains the authoring benchmark, not a mandatory numerical cap. Regional commander name, detailed dialogue, additional NPCs, exact level tuning, optional placements, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Skarn level 15–20 quest catalogue (LOCKED)

Creator explicitly approved the entire Skarn outline, including the finale and six optional quests. Retain Gorvash, Thunderhorn Plains and neutral ancestral capital Urgath; Champion Mogdar, Shaman Zogra and mounted warrior Rokgar are principal contacts, with Drogun and Uldrok returning.

### Main quests (14)

Gorvash (approximately levels 15–16):
1. **The Storm Clan:** deliver Uldrok's warning to Mogdar, who begins preparations.
2. **Children of the Plains:** accompany Rokgar and experience nomadic traditions.
3. **Ride with the Storm:** undertake a mounted expedition and defend herders against dangerous wildlife.
4. **The Scattered Camps:** rescue nomadic families attacked by Broken Oath warriors.

Thunderhorn Plains (approximately levels 17–18):
5. **The Sacred Gathering:** assist Zogra in preparing ancestral ceremonial grounds.
6. **Riders in the Distance:** investigate suspicious military movements.
7. **The Warlord's Ambition:** discover Ghorund's plan to overthrow the confederation and impose his supremacy.
8. **The Three Banners:** coordinate arrival of Flame, Stone and Storm Clan warriors.
9. **The Road to Urgath:** escort civilians and pilgrims to the capital as the offensive begins.

Urgath (approximately levels 19–20):
10. **The Siege of Urgath:** defend the capital alongside all three clans.
11. **No Warrior Left Behind:** rescue wounded defenders and trapped civilians.
12. **The Strength of Three:** counterattack with Drogun, Uldrok and Mogdar.
13. **The Last Broken Oath:** confront and defeat Warlord Ghorund in the final boss encounter.
14. **One People, Three Clans:** attend the ceremony at the ancient sanctuary of the Warrior; all six clan leaders recognize the player's service.

### Optional quests (6)
- **The Wild Thunderhorn:** track and confront a legendary grassland beast.
- **A Rider Without a Mount:** help an injured mounted warrior reunite with their missing companion.
- **The Warrior's Tournament:** participate in traditional martial challenges in Urgath.
- **Beneath the Standing Stones:** explore an ancient burial complex and confront its guardian.
- **The Last Nomad:** help an elderly herder preserve travelling community traditions.
- **The Ancestral Blade:** recover a lost ceremonial weapon and return it to its rightful family.

Following Ghorund's defeat, all six leaders reaffirm the sacred agreement; exactly three autonomous Great Clans remain, no permanent supreme ruler is appointed, and the player becomes a trusted representative of the Orcish people, establishing a transition into Dominion 20–40 without fixing its route. Ghorund's ultimate fate remains open. No Conclave connection is established.

Skarn has 20 approved concepts (14 main, six optional), completing the Orc level 1–20 catalogue at 60 concepts (42 main, 18 optional). Preserve the approved narrative material; review pacing and possible objective consolidation against the Dwarven 40-quest benchmark before final quest scripts, without silently deleting approved content. Detailed dialogue, supplementary NPCs, encounter mechanics, exact level tuning, geography and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Orc quest count retained for progression testing (LOCKED)

Creator declined the proposed reduction to 40 quests. Retain all 60 approved Orc concepts (42 main, 18 optional) as the baseline for testing progression, experience distribution and quest density against the Dwarven campaign. No consolidation or deletion is authorized by the earlier trim proposal. Dwarven authoring quality remains the benchmark, not a fixed quest count.

## 2026-12-15 — Vaelari Veltharis level 1–7 quest outline (LOCKED)

Creator approved the entire opening zone outline in one pass. Preserve established Veltharis lore, settlements, principal cast and revelation timing; Scholar Letharis is a recurring companion. Establish the mountain homeland, academic culture and ordinary livelihoods before escalating the consequences of misunderstood magical research.

### Main quest concepts (9)

Selvaris (approximately levels 1–3):
1. **The Pursuit of Knowledge:** meet Scholar Letharis and learn Vaelari traditions of discovery.
2. **Beyond the Terraces:** protect agricultural workers from dangerous mountain wildlife.
3. **An Unusual Disturbance:** investigate unexplained magical fluctuations in the countryside.

Vareth Quay and Lower Observatory (approximately levels 4–5):
4. **Troubled Waters:** investigate aggressive lake creatures and protect fishing communities.
5. **The Missing Expedition:** locate researchers who disappeared investigating the disturbances.
6. **A Flaw in the Theory:** help Letharis examine findings contradicting initial scholarly assumptions.

Ruins of Eltharis (approximately levels 6–7):
7. **Echoes of Eltharis:** explore ancient ruins and recover evidence of earlier magical research.
8. **Beyond Containment:** confront a dangerous magical entity unleashed by experimental research.
9. **Questions Unanswered:** present recovered evidence and accompany Letharis toward Thalveris to continue the investigation.

### Optional directions (6)
Mountain hunting, helping fishing communities, recovering historical manuscripts, assisting an apprentice scholar, restoring an abandoned garden, and exploring a forgotten ancestral sanctuary. Individual optional titles, precise objectives and contacts remain open.

Veltharis has 15 approved concepts (nine main, six optional directions). No fixed racial quest count; maintain Dwarven-standard depth and objective variety. The conflict is local and arises from unintended consequences of research, not an organized enemy or established Conclave involvement. Exact levels, dialogue, boss identities, additional NPCs, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Vaelari Thalveris level 8–14 quest outline (LOCKED)

Creator approved the complete zone outline in one pass. Preserve established locations, principal cast and the Vaults of Therys finale against an escaped experimental guardian. Retain Artisan Maerith as the established title (spoken recap used Artificer). No fallen mentor, deliberate betrayal or new Conclave connection is established.

- **Valthren:** Letharis arrives with conflicting research data from Veltharis. Mediate disagreements between archivist factions, recover damaged notes and reassure frightened citizens. Establish that knowledge can be shared rather than owned.
- **Serathen Terrace:** scholars and farmers clash over risky field experiments. Help reroute water, rescue researchers after a failed field test and rebuild trust through joint work. Safety and discovery are complementary.
- **Asterion Observatory and Vaults of Therys:** collaborate with Maerith to stabilize magical surges and protect observatory crews; descend into the vaults with Letharis, confront the established escaped experimental guardian and contain the dangerous arcane phenomenon. The cause is misunderstood magic, not betrayal. The orders agree to shared oversight in the aftermath; this does not resolve the later Lorinthal crisis or replace its established events.

Six approved optional quest directions: mountain lake rescue; restoring a terrace shrine; tracking a legendary lakeshore beast; mediating a guild apprenticeship dispute; recovering displaced instruments from cliffs; helping a caretaker restore a ruined sky-garden.

Retain Archmagister Velrion, Scholar Serathis, Commander Thalren, Letharis and Artisan Maerith in their established roles. Individual main and optional quest titles, exact quest segmentation/counts, dialogue, NPC assignments, level tuning, boss names, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Vaelari Lorinthal level 15–20 quest outline (LOCKED)

Creator explicitly approved the capital adventure in one pass, completing the three-zone Vaelari quest outline. Preserve the previously locked capital districts, cast, magical containment crisis and closing recognition.

- **Silver Promenade:** address civic strains and assist Artisan Maerith in stabilizing civic wards; establish ordinary citizens' needs before the crisis escalates.
- **Scholastic Spires:** work with Scholar Letharis to mediate tensions between academic orders. Preserve High Magister Vaelthron's established motivation: genuine belief in beneficial research, compromised by intellectual arrogance rather than deliberate malice.
- **Archon's Terrace:** address political tensions and prevent scapegoating as panic rises; preserve First Archon Selrion and Commander Serynth's established roles and Archivist Elanthir's evidence of suppressed warnings.
- **Sealed Arcanum:** protect civilians during magical failure and bring the accumulated investigation to a coordinated final containment encounter. The crisis arises from misunderstood magic rather than betrayal or machinery. Letharis and Maerith contribute in their established roles. Preserve the previously approved final battle without fixing its boss identity or mechanics.
- **Resolution:** Selrion publicly acknowledges academic failures and the interdependence of scholars, defenders and citizens, recognizes the player's service without hero worship, and asks the player to represent Vaelari interests beyond their homeland. Preserve Letharis's growth and the theme of knowledge accompanied by responsibility. No specific Dominion 20–40 route is fixed.

Approved optional directions: arcane duelling tournament, stolen relic recovery, helping overwhelmed healers, taming or safely recovering escaped magical creatures, and preserving fragile records for families. The previously approved archive-investigation direction remains available. These are directions, not a fixed count or final segmentation.

All three Vaelari zones now have approved quest narrative outlines. Individual quest titles and segmentation for Thalveris and Lorinthal, final quest counts, optional titles and detailed objectives, NPC contact assignments, dialogue, exact level tuning, boss names and mechanics remain open. No new Conclave connection or magic-system rule is established. No game assets changed.


## 2026-12-15 — Vaelari level 1–20 consolidated quest catalogue (LOCKED)

Creator explicitly approved the consolidated [quest catalogue](Theia/Campaigns/Vaelari_1_20_Quest_Catalogue.md) and associated [zone and NPC register](Theia/Characters/Vaelari_1_20_Zone_NPC_Register.md), including the proposed titles, segmentation, editorial quest IDs, locations and quest giver/turn-in role assignments as narrative planning. Veltharis: nine main and six optional; Thalveris: eleven main and six optional; Lorinthal: ten main and six optional. Total 48 quests (30 main, 18 optional). Preserve all previously approved narrative events, action-led combat and exploration, Letharis's development, Vaelthron's non-malicious motivation and the local misunderstood-magic crisis. No established Conclave involvement. Unnamed contacts remain role labels; detailed dialogue, additional NPC names, exact placements and level tuning, boss identities, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Vorrath Vorak Coast level 1–7 quest catalogue (LOCKED)

Creator approved the entire opening zone in one pass: 11 main and six optional quest concepts. Cleric Zharok remains a courageous, compassionate and trusted mentor throughout; his belief that hardship strengthens devotion is introduced gradually, not as established extremism. Preserve Harbour Warden Torvak and Elder Uratha.

### Main quests
1. **Faith Against the Storm:** meet Zharok and defend Vornak.
2. **The Coastal Watch:** assist Torvak in protecting fishing communities from dangerous creatures.
3. **Those Lost at Sea:** rescue shipwreck survivors with Zharok, who risks his life for others.
4. **The Elder's Wisdom:** learn traditions from Uratha while protecting an ancestral shrine.
5. **The Restless Tide:** investigate aggressive coastal creatures and disappearing fishermen around Kareth.
6. **Shelter from the Storm:** protect isolated families and escort survivors.
7. **The Caverns Below:** explore coastal caves and investigate the source of attacks.
8. **The Measure of Faith:** undertake a traditional trial alongside Zharok; he begins expressing his belief that hardship strengthens devotion.
9. **Beyond the Sacred Shore:** investigate abandoned shrines and hostile creatures in the coastal wilderness.
10. **The Storm's Fury:** defeat the powerful coastal creature threatening both settlements in the zone's principal encounter.
11. **The Pilgrim's Path:** receive Uratha's blessing and accompany Zharok towards Tharok Reach.

### Optional quests
- **The Fisherman's Promise:** recover a missing boat and search for its crew.
- **Offerings to the Sea:** help a grieving family honour a lost relative.
- **The Coastal Predator:** track and defeat a legendary shoreline beast.
- **Beneath the Tide:** explore submerged ruins and recover ancestral relics.
- **The Broken Shrine:** restore a neglected coastal sanctuary.
- **A Lantern in the Darkness:** defend an isolated lighthouse keeper's home during a storm.

17 approved quest concepts. Detailed dialogue, additional NPCs, exact placements and levels, boss names, encounter mechanics and runtime implementation remain open. No new Conclave connection or magic-system rule established; no game assets changed.


## 2026-12-15 — Vorrath Tharok Reach level 8–14 quest catalogue (LOCKED)

Creator explicitly approved the complete zone in one pass: 13 main and six optional quests. Preserve Thar Vok, Kharoth, the Steps of Ascension, High Cleric Vorath, Warden Dravok, Sister Rathara and Zharok's gradual transformation.

### Main quests

Thar Vok (approximately levels 8–9):
1. **The Mountain Pilgrimage:** escort pilgrims through dangerous mountain passes to the monastery.
2. **The Teachings of the Faithful:** meet Vorath and learn traditional spiritual disciplines.
3. **Guardians of the Pass:** help Dravok defend pilgrimage routes against predators.
4. **The Price of Endurance:** help Rathara rescue pilgrims injured during increasingly demanding trials.

Kharoth (approximately levels 10–11):
5. **The Missing Pilgrims:** investigate a group missing after an unsanctioned pilgrimage.
6. **Sanctuary in the Mountains:** defend Kharoth against hostile creatures and protect recovering pilgrims.
7. **Strength Through Suffering:** accompany Zharok on a spiritual expedition and witness his hardening convictions.
8. **A Question of Wisdom:** help Rathara rescue abandoned pilgrims while Vorath challenges Zharok's interpretation.

Steps of Ascension (approximately levels 12–14):
9. **The Forgotten Sanctuaries:** explore cliffside shrines and recover sacred teachings.
10. **Beyond the Sacred Laws:** discover preparations for an unauthorized ritual.
11. **The Trial Unleashed:** battle hostile manifestations from the failed ritual and rescue trapped pilgrims.
12. **The Wrath of Ascension:** defeat the powerful creature unleashed during the disaster.
13. **Divided by Faith:** Zharok rejects Vorath's warnings, interprets the disaster as insufficient devotion and departs for Rath Kavor; the player follows.

### Optional quests
- **The Cliffside Hunter:** hunt a legendary mountain predator.
- **A Pilgrim's Promise:** help an elderly pilgrim complete a lifelong journey.
- **The Forgotten Bell:** recover a ceremonial bell from an abandoned sanctuary.
- **The Healer's Burden:** help Rathara treat travellers and gather medicinal supplies.
- **Beneath the Monastery:** explore forgotten chambers under Thar Vok.
- **Against the Mountain:** rescue stranded climbers during a severe storm.

Zharok sincerely believes he is helping his people; his compassion is increasingly overshadowed by conviction. Preserve the established religious identity and the gradual mentor conflict. No new Conclave connection, divine intervention or magic-system rule is established. Detailed dialogue, additional NPCs, boss names, exact levels and placements, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Vorrath Rath Kavor level 15–20 quest catalogue (LOCKED)

Creator explicitly approved the entire capital quest outline, completing the Vorrath homeland catalogue. Preserve the established districts, cast, gradual mentor conflict and religious identity.

### Main quests (13)

Ascendant's Crown and Pilgrim's Rise (approximately levels 15–16):
1. **The Sacred Capital:** arrive in Rath Kavor and meet High Prelate Zarath.
2. **Among the Faithful:** participate in traditional ceremonies and assist visiting pilgrims.
3. **Defenders of Rath Kavor:** assist Commander Kharvak against dangerous creatures on the coastal approaches.
4. **The Gathering Followers:** discover that Zharok is attracting followers who share his increasingly extreme beliefs.

Stormwatch Harbour and temple districts (approximately levels 17–18):
5. **The Wisdom of Ages:** work with Archivist Othara to uncover ancient teachings contradicting Zharok's interpretation.
6. **A Friend Lost:** confront Zharok personally and attempt to persuade him to abandon his plans.
7. **The Forbidden Trial:** discover preparations for an unauthorized ritual intended to test the faith of the entire capital.
8. **The Gathering Tempest:** assist Kharvak in preparing the city's defences as conditions deteriorate.

Capital crisis and Sanctum of Trials (approximately levels 19–20):
9. **When the Heavens Break:** battle hostile creatures as a devastating storm strikes the capital.
10. **Faith in Action:** rescue civilians alongside Sister Rathara and loyal clerics.
11. **Into the Sanctum:** fight through the underground sanctuary to reach Zharok.
12. **The Final Trial:** confront and defeat Zharok, ending his unauthorized ritual.
13. **The True Meaning of Strength:** attend Zarath's ceremony reaffirming that protecting others is an expression of faith and strength.

### Optional quests (6)
- **The Harbour Beast:** hunt a legendary sea creature.
- **The Last Pilgrimage:** help an elderly devotee fulfil a lifelong promise.
- **Treasures of the Deep:** explore submerged ruins beneath the harbour.
- **The Sacred Tournament:** participate in traditional martial competitions.
- **A Family's Prayer:** reunite a family separated during the storm.
- **The Forgotten Temple:** explore an abandoned religious sanctuary and confront its guardian.

The ending is bittersweet: the player saves their homeland but loses their former mentor relationship. Vorrath society remains deeply religious and rejects Zharok's extremism, not faith itself. Zharok's ultimate fate remains open; defeat does not establish death or imprisonment. No new Conclave connection, divine intervention or magic-system rule is established.

Rath Kavor has 19 approved concepts (13 main, six optional); the complete Vorrath level 1–20 catalogue is 55 concepts (37 main, 18 optional), including Vorak Coast 17 and Tharok Reach 19. Retain Dwarven authoring quality as the benchmark, not a fixed numerical cap. Detailed dialogue, additional NPCs, quest contact assignments, exact levels and placements, other boss names, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Vorrath level 1–20 consolidated quest catalogue and NPC register (LOCKED)

Creator explicitly approved the consolidated [quest catalogue](Theia/Campaigns/Vorrath_1_20_Quest_Catalogue.md) and [zone and NPC register](Theia/Characters/Vorrath_1_20_Zone_NPC_Register.md), including editorial quest IDs, narrative hub assignments and proposed quest giver/turn-in role assignments. Vorak Coast: 11 main and six optional; Tharok Reach: 13 main and six optional; Rath Kavor: 13 main and six optional. Total 55 quests (37 main, 18 optional). Preserve Zharok's gradual transformation, final defeat and the Vorrath's enduring faith. His ultimate fate remains open. Unnamed contacts remain role labels; detailed dialogue, additional NPC names, exact placements and level tuning, other boss identities, encounter mechanics and runtime implementation remain open. No new Conclave connection, divine intervention or magic-system rule established. No game assets changed.


## 2026-12-15 — Halfling Rivermeet Vale level 1–7 quest catalogue (LOCKED)

Creator approved the entire opening zone in one pass: 12 main and six optional quest concepts. Preserve Master Tovin Gearwell as generous, enthusiastic, sometimes overconfident mentor, Captain Merrin Stonefoot as military contact, and Pippa Reedbrook as recurring exploration companion. Tone begins lively and adventurous, with humour gradually giving way to the mystery of ancestral machinery.

### Main quests

Willowford (approximately levels 1–3):
1. **A Small Beginning:** meet Tovin and test his latest invention with unexpected consequences.
2. **Trouble in the Fields:** protect farmers from dangerous wildlife and recover stolen supplies.
3. **The Mill That Stopped:** investigate a damaged watermill and clear hostile creatures from irrigation tunnels.
4. **An Explorer's Ambition:** accompany Pippa on an expedition into forgotten ruins.

Cogbrook (approximately levels 4–5):
5. **The Inventor's Challenge:** assist engineers in testing experimental inventions.
6. **Something Beneath the Workshop:** investigate underground disturbances and malfunctioning ancestral machinery.
7. **A Caravan Overdue:** find missing merchants and rescue survivors from roadside attackers.
8. **The Guilds Disagree:** investigate competing claims over recovered machinery and commercial pressures.

Barleybridge (approximately levels 6–7):
9. **Trouble at the Crossing:** defend the trading settlement against hostile creatures.
10. **Beneath the River:** explore abandoned underground waterways with Pippa.
11. **The Forgotten Mechanism:** confront a malfunctioning ancestral guardian in the principal zone encounter.
12. **Into the Deepway:** accompany Tovin and Pippa toward Coppergate to investigate the machinery's origins.

### Optional quests
- **The Great River Race:** competitive boating challenge.
- **An Invention Too Far:** recover escaped experimental contraptions.
- **The Missing Recipe:** help a family recover a treasured recipe and gather ingredients.
- **The Riverbank Menace:** hunt a legendary river predator.
- **Pippa's Treasure Map:** follow clues to a forgotten treasure chamber.
- **A Merchant's Misfortune:** recover lost merchandise and rescue stranded travellers.

18 approved concepts. Preserve Tovin's eventual accountability and redemption rather than a fallen mentor arc, and Pippa's continuity. No established Conclave connection or new magic-system rule. Exact levels, contacts, additional NPCs, dialogue, boss names, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Halfling Deepway Warrens level 8–14 quest catalogue (LOCKED)

Creator explicitly approved the complete zone in one pass: 14 main and six optional quests. Preserve Coppergate, Underwick, the Hollow Ways, Guildmaster Harlan Brasswick, Forewoman Bessa Flintwell, Warden Rollo Deepfoot, Master Tovin Gearwell and Pippa Reedbrook.

### Main quests

Coppergate (approximately levels 8–9):
1. **The Gates Beneath:** arrive and meet underground guild representatives.
2. **The Deepway Patrol:** assist Rollo in defending merchants against underground predators.
3. **A Road Forgotten:** explore collapsed ancestral trade passages with Pippa.
4. **The Missing Excavators:** rescue trapped excavation workers.

Underwick (approximately levels 10–11):
5. **The City Beneath the Stone:** explore the partially reclaimed ancestral city and discover its history.
6. **Machines of the Ancestors:** help Tovin investigate ancient mechanisms.
7. **The Cost of a Shortcut:** rescue workers endangered by an excavation rushed for commercial deadlines.
8. **Beneath the Guild's Ambition:** assist Bessa in investigating unsafe restoration practices.
9. **Guardians Awakened:** defend Underwick against malfunctioning mechanical guardians.

The Hollow Ways (approximately levels 12–14):
10. **Through Forgotten Waters:** explore underground waterways with Pippa.
11. **The Rival Expedition:** rescue a competing guild expedition trapped in the ruins.
12. **The Ancient Engineering Hall:** discover an abandoned engineering complex.
13. **The Guardian Below:** defeat a powerful ancestral mechanical guardian in the principal zone encounter.
14. **A Greater Invention:** discover recovered machinery is being incorporated into the Brightwater Conflux project; Tovin is enthusiastic and Bessa expresses serious reservations.

### Optional quests
- **The Deepway Delicacy:** hunt underground creatures and gather ingredients for a traditional feast.
- **The Lost Cartographer:** rescue an explorer and recover unfinished maps.
- **Pippa's Greatest Discovery:** follow an ancient treasure trail through forgotten chambers.
- **The Underground Angler:** investigate unusual creatures in subterranean waterways.
- **A Home Reclaimed:** help a family restore its ancestral residence.
- **The Beast of the Hollow Ways:** track and defeat a legendary underground predator.

Deepway Warrens has 20 approved concepts (14 main, six optional), bringing the Halfling total to 38 (26 main, 12 optional). Preserve Tovin's overconfidence and eventual redemption rather than a fallen mentor arc; Bessa provides a safety-focused counterbalance and Pippa sustains exploration. No established Conclave connection or new magic-system rule. Exact levels, contacts, additional NPCs, dialogue, boss names, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Halfling Brightwater Conflux level 15–20 quest catalogue (LOCKED)

Creator explicitly approved the entire capital quest outline, completing the Halfling homeland catalogue. Preserve the established districts, principal cast, optimistic resolution and Tovin's accountability and redemption.

### Main quests (14)

Guildheart and Ironwheel Quarter (approximately levels 15–16):
1. **The City of Bridges:** arrive and meet First Councillor Elara Copperwick.
2. **The Grand Invention:** accompany Tovin to inspect Guildmaster Osric Cogsworth's river regulation project.
3. **Goods and Guilds:** protect trading shipments and establish relationships with local merchants.
4. **An Engineer's Pride:** assist engineers preparing the ancestral machinery for operation.

Rivercross Docks (approximately levels 17–18):
5. **Cracks in the Design:** investigate damaged floodgates and increasingly frequent mechanical failures.
6. **The Missing Engineers:** rescue an engineering crew trapped beneath the docks.
7. **Warnings Ignored:** discover Osric disregarded safety concerns to meet commercial deadlines.
8. **A Mentor's Doubt:** Tovin begins acknowledging his mistakes and helps investigate the machinery.
9. **Against the Current:** defend the harbour against hostile mechanical guardians.

Capital crisis and Oldwater Vaults (approximately levels 19–20):
10. **When the Rivers Rise:** fight through flooded districts and rescue trapped citizens.
11. **Bridges of Hope:** assist Commander Bram Oakfoot in securing evacuation routes.
12. **Into the Oldwater Vaults:** descend beneath the capital alongside Tovin and Pippa.
13. **The Ancient Colossus:** battle the enormous ancestral construct while Tovin works to disable the machinery and Pippa guides rescue teams. Quest title does not establish a boss proper name.
14. **Together We Rebuild:** witness the council acknowledge its failures, Osric face a formal inquiry, and Tovin accept responsibility and commit to reconstruction.

### Optional quests (6)
- **The Brightwater Invention Fair:** participate in competitive invention trials.
- **Pirates of the Conflux:** defend merchant vessels against river pirates.
- **Secrets of the Smugglers:** investigate an underground smuggling operation.
- **Pippa's Ultimate Treasure:** explore a hidden ancestral treasure chamber.
- **A Merchant's Second Chance:** help a struggling merchant rebuild their business.
- **Champion of the River:** confront a legendary aquatic creature.

Brightwater Conflux has 20 approved concepts (14 main, six optional). The complete Halfling level 1–20 catalogue totals 58 (40 main, 18 optional), including Rivermeet Vale 18 and Deepway Warrens 20. The guilds cooperate to rebuild and the player is recognised for uniting them. Tovin remains an ally and actively helps resolve the crisis, distinguishing this ending from the Vorrath. No established Conclave connection or new magic-system rule. Exact levels, contacts, additional NPCs, dialogue, boss names, encounter mechanics and runtime implementation remain open. No game assets changed.


## 2026-12-15 — Halfling level 1–20 consolidated quest catalogue and NPC register (LOCKED)

Creator explicitly approved the consolidated [quest catalogue](Theia/Campaigns/Halfling_1_20_Quest_Catalogue.md) and [zone and NPC register](Theia/Characters/Halfling_1_20_Zone_NPC_Register.md), including editorial quest IDs, narrative hub assignments and quest giver/turn-in roles. Rivermeet Vale: 12 main and six optional; Deepway Warrens: 14 main and six optional; Brightwater Conflux: 14 main and six optional. Total 58 quests (40 main, 18 optional). Preserve Tovin's accountability and redemption, Pippa's continuity, Osric's formal inquiry and guild cooperation. Unnamed contacts remain role labels; detailed dialogue, additional NPC names, exact placements and level tuning, boss identities, encounter mechanics and runtime implementation remain open. No game assets changed. This completes the eight playable races' homeland quest foundations: Covenant 148 and Dominion 221, 369 concepts across 24 zones. Repository-wide consistency and documentation review remains a separate task.


## 2026-12-15 — Dominion level 20–40 convergence and Father accessibility (LOCKED)

Creator approved the Dominion transition into the shared Guardian campaign. Preserve the creator-confirmed High City opening and three foreign racial capital visits for each race, with equivalent evidence supplied through its own homeland briefing. Spread the visits broadly across the same level range as the Covenant (approximately 25–34/35); level bands remain working pacing targets, not fixed gates. Do not change existing Covenant quest order, content or level bands by this decision. Retain proposed content for progression testing. Exact travel order and map connections remain subject to validation.

Before convergence, require completion of the initial High City investigation and Minor Resonator shutdown, all three assigned foreign capital chains, and four authenticated evidence sets (Orc military, Vaelari research, Vorrath ancestral, Halfling commercial). Return to the High City and combine the evidence to locate a concealed enemy supply operation. Approved transition quest concepts:

1. **Four Pieces of the Puzzle:** combine the four authenticated evidence sets.
2. **The Hidden Network:** locate and investigate the regional enemy supply operation.
3. **Breaking the Network:** assault the stronghold and recover evidence of a larger operation.
4. **An Unexpected Ally:** encounter a Guardian representative who recognises the evidence and facilitates contact.
5. **An Audience with Father:** meet Father at his Dominion homeland placement and receive the same core revelations as Covenant players, respecting the established revelation sequence.

**Father accessibility:** one canonical character, same character model asset, identity, voice, core knowledge and narrative role; two physical NPC instances/world placements, one on Covenant homeland and one on Dominion homeland. Faction-aware introductions and dialogue may differ without changing core revelations or outcomes. No compulsory entry into hostile faction territory to reach Father. Apply the same accessibility principle to recurring Guardian contacts where required; do not create separate canonical characters or duplicate major world events. This is a narrative/accessibility decision, not a claim of implemented NPCs or engine architecture.

Reuse the existing shared Guardian/Anchor/Kel'vari quest concepts where objectives and outcomes match, with equivalent faction access, permissions and evidence. Preserve canonical sequence, Oma'vira's single canonical defeat, Major Anchor inversion, destroyed Passage evidence, independent Kel'vari consent, Lantern Redoubt, and the Sixth Scholar lead by level 40; Elder identity remains concealed until the established level 40–45 revelation. Earlier Dominion homeland crises remain independent of the new conspiracy. The exact Guardian representative, homeland meeting sites, travel connections, detailed dialogue, quest IDs, pacing, encounter mechanics and runtime implementation remain open. Earlier proposed Dominion opener and capital quest lists remain working authoring material pending their specific catalogue review. No game assets changed.


## 2026-12-15 — Dominion level 20–40 opening and capital investigations (LOCKED)

Creator explicitly approved the eight-quest shared opening and all four reusable racial capital investigations together, extending the locked convergence and Father accessibility decision. Keep the Covenant shared structure as the benchmark; retain the full catalogue for progression testing, with no premature cuts. The High City is the shared alliance opening hub. Every race visits all three other racial capitals, receives equivalent authenticated evidence through its own homeland briefing, and returns to the High City before the five approved convergence quests. Capital visits broadly span levels 25–34/35; exact bands, XP and route order remain working targets, subject to map and progression validation. Proposed rotation: Orcs Lorinthal → Rath Kavor → Brightwater Conflux; Vaelari Rath Kavor → Brightwater Conflux → Urgath; Vorrath Brightwater Conflux → Urgath → Lorinthal; Halflings Urgath → Lorinthal → Rath Kavor. This approval does not change the existing Covenant sequence or level bands.

### Shared High City opening (eight main)

1. **The Dominion Calls:** travel to the High City as a representative of one's people.
2. **Four Peoples, One Purpose:** attend a joint briefing with representatives of all four races.
3. **The Missing Convoy:** investigate a shipment missing between racial territories.
4. **Beyond the Trade Road:** rescue captured merchants and defeat organized raiders.
5. **Cargo Without a Record:** recover evidence of deliberately concealed shipments.
6. **The Forgotten Outpost:** explore an abandoned military installation used by an unidentified organization.
7. **An Unfamiliar Device:** defeat its commander, discover and shut down the Minor Resonator; exact shutdown stages remain open, satisfying the locked convergence prerequisite.
8. **A Pattern Emerges:** return to the High City, connect incidents across Dominion territories and obtain authority to investigate the other capitals.

### Urgath (eight main, four optional directions)

Drogun, Uldrok, Mogdar and Rokgar return. Exactly three autonomous clans; neutral ancestral capital. Orcs receive equivalent military evidence through a homeland briefing.

1. **Among the Three Clans:** present credentials and obtain investigative permission.
2. **The Missing Arms:** investigate weapons and supplies disappearing from legitimate shipments.
3. **Tracks Across the Plains:** track a missing convoy with Rokgar.
4. **The Captured Quartermaster:** rescue an officer who witnessed the interception.
5. **A Familiar Mark:** identify markings linking the stolen supplies to the Minor Resonator inquiry.
6. **The Hidden Stronghold:** assault a concealed supply depot.
7. **Orders Without a Name:** defeat its commander and recover correspondence connecting other territories.
8. **The Word of Three:** present findings to the champions and obtain authenticated military records and onward authority.

Optional directions: mounted hunting expeditions, defending nomadic settlements, martial competitions, recovering ancestral weapons. No revival of the Broken Oath or link to Ghorund.

### Lorinthal (eight main, four optional directions)

Selrion, Letharis, Serynth and Elanthir return. Letharis is a respected researcher; post-crisis oversight remains in place. Vaelari receive equivalent authenticated research through a homeland briefing.

1. **An Audience with the Archon:** present credentials and obtain investigative permission.
2. **An Unfamiliar Resonance:** examine Minor Resonator evidence with Letharis.
3. **The Silent Observatory:** investigate an isolated research facility that has stopped communicating.
4. **Knowledge Under Siege:** rescue researchers and defeat the hostile occupiers.
5. **The Stolen Records:** recover targeted research documents.
6. **Beneath the Mountain:** explore an abandoned research complex and unfamiliar magical components.
7. **The Unseen Experiment:** defeat the hostile overseer and recover unauthorized research evidence.
8. **The Archon's Findings:** present evidence to Selrion, obtain authenticated research and onward authority.

Optional directions: mountain expeditions, arcane duelling, hunting altered creatures, recovering ancient manuscripts. The earlier containment disaster remains independent.

### Rath Kavor (eight main, four optional directions)

Zarath, Kharvak, Othara and Rathara return. Vorrath receive equivalent authenticated ancestral evidence through a homeland briefing.

1. **Within the Sacred City:** present credentials to Zarath and obtain permission.
2. **Disturbances Along the Coast:** investigate attacks against coastal patrols with Kharvak.
3. **The Missing Pilgrims:** rescue witnesses near abandoned sanctuaries.
4. **The Stolen Teachings:** identify historical records targeted by intruders with Othara.
5. **Beyond the Cliffs:** explore remote coastal ruins and evidence of unauthorized excavations.
6. **The Sanctuary Below:** fight through an occupied underground religious complex.
7. **Secrets of the Storm:** defeat the expedition commander and recover historical references to unfamiliar disturbances.
8. **The Prelate's Testimony:** present the evidence to Zarath and obtain authenticated ancestral records.

Optional directions: legendary coastal creature, shipwreck exploration, restoring damaged sanctuaries, protecting pilgrimage routes. No premature Anchor or Guardian revelations; no link to Zharok's earlier ritual.

### Brightwater Conflux (eight main, four optional directions)

Elara Copperwick, Bram Oakfoot, Tovin Gearwell and Pippa Reedbrook return. Tovin is more responsible without losing his enthusiasm. Halflings receive equivalent authenticated commercial evidence through a homeland briefing.

1. **A Welcome at the Conflux:** present credentials to Elara and obtain authority.
2. **The Missing Cargo:** investigate engineering components missing from legitimate shipments.
3. **Two Sets of Books:** examine contradictory shipping records with merchants.
4. **Pirates or Professionals:** defend a merchant vessel against organized raiders.
5. **The Inventor's Insight:** identify how stolen components relate to the Minor Resonator with Tovin.
6. **Pippa's Hidden Passage:** explore underground waterways leading to a concealed distribution network.
7. **The Smuggler's Stronghold:** defeat the operation's commander and recover records connecting the racial inquiries.
8. **The Council's Authority:** present evidence to Elara and obtain authenticated commercial records.

Optional directions: river races, invention competitions, treasure hunting, merchant vessel defence. Osric's inquiry and earlier flooding crisis remain separate.

### Catalogue totals and remaining work

61 unique pre-Guardian quest concepts: eight opening main, 32 capital main, 16 capital optional directions, five previously approved convergence main. Each racial route includes eight opening main, 24 foreign-capital main, 12 available foreign-capital optional, and five convergence main (49 concepts: 37 main, 12 optional), plus own-homeland briefing and racial transitions not yet enumerated. Reuse regional objectives/outcomes; vary introductions, prior-evidence dialogue and onward destinations. Preserve all four authenticated evidence requirements. Use the same canonical Father, accessible through two homeland placements, and reuse the established shared Guardian/Anchor/Kel'vari progression where appropriate. No new direct link between the homeland crises and the conspiracy. Exact optional titles, quest IDs, contact assignments, map connections, specific locations, dialogue, pacing, mechanics and runtime implementation remain open. No game assets or existing Covenant quests changed.

## 2026-12-15 — Dominion Q184 racial homecomings (LOCKED)

Creator reviewed all four revised homecomings individually and explicitly instructed “Lock” when asked to approve and lock all four together. The locations, returning contacts, emotional beats and revised dialogue as presented are approved: Orc — Drogun at Goruk, Drumak; Vaelari — Letharis at Selvaris, Veltharis; Vorrath — Uratha at Vornak, Vorak Coast; Halfling — Tovin Gearwell with Pippa Reedbrook at Willowford, Rivermeet Vale. See [approved homecoming dialogue](Theia/Campaigns/Dominion_70_80_Finale_NPC_Dialogue_Scripts.md#q184-homecoming-dialogue-approved).

Retain one shared Q184 completion and reward contract. Both independent Q183 reports must be acknowledged first. The conversation with the nominated primary contact completes Q184; no additional mandatory combat, ceremony, activity or confidential Guardian disclosure. Any subsequent Pippa conversation is optional. Preserve unresolved Ghorund and Zharok fates and Osric inquiry. Exact coordinates, props, staging, performance and runtime implementation remain open. This approval does not lock other proposed supporting cast assignments or the shared Q176 confrontation wording. No Covenant outcomes or game assets changed.

## 2026-12-15 — Dominion High Ruler Draven Korr (LOCKED)

Creator explicitly instructed “Lock it in” after reviewing Draven Korr as the current Orc Dominion High Ruler, the same officeholder who lost his brother in the Shattered Delegation. Draven earned the alliance office through the established trials involving all four member civilizations, not clan inheritance. His brother was a Great Clan chief who opposed peace but attended as an official delegate at Draven's persuasion and was killed at the conference. The loss shaped Draven's hostility towards the Covenant. He accepts the authenticated evidence of Su'vareth's conspiracy and corrects the historical record, but the war continues. Preserve the three autonomous Orc Great Clans and distinguish alliance leadership from clan leadership. No brother name, exact tenure dates, new office, or wider supporting cast approval is implied. Q117's first-person response is consistent with this decision; exact dialogue and other quest assignments remain authoring work. No game assets or Covenant outcomes changed.

## 2026-12-15 — Dominion supporting cast and Delegation evidence routes (LOCKED)

Creator affirmed the supporting cast assignments and subsequently explicitly instructed “Lock it” for Q106 and Q108. Reuse Scout Brugha as lead investigator, Commander Serynth as principal expedition commander, Tovin Gearwell with Artisan Maerith for engineering, Archivists Elanthir and Othara for historical evidence, Commanders Bram Oakfoot and Kharvak for regional defence and civilian evacuation, and Scholar Serathis for environmental safety. Draven Korr handles principal political audiences and expedition authorizations. Shared Guardian and Kel'vari contacts retain their roles. All four Dominion races have equivalent access; assignments do not establish permanent deployments, automatic Guardian membership, new offices or new characters. Exact delegated representative, individual escort selection and map placements remain open.

Q106: recover independently authenticated copies of Edric's correspondence through the clandestine investigative network, not friendly access to Valecrown. Preserve provenance and chronology. Q108: infiltrate a compromised Dominion military archive, recover the suppressed original orders, preserve independent evidence and escape conspirator-controlled security. Loyal Dominion soldiers are not default enemies of Dominion players. Exact archive sites, custody channels, permissions and encounter mechanics remain open. The Covenant versions and canonical discoveries remain unchanged. No new quest IDs or game assets; Q176 proposed confrontation wording remains separately unapproved.

## 2026-12-15 — Q176 shared Thes'var and Oth'varen confrontation (LOCKED)

Creator explicitly instructed “Lock in that confrontation dialogue” after review of the shared six-line pre-combat exchange. The approved dialogue below applies identically to Covenant and Dominion, before the Q176 boss encounter. It does not require optional Q169.

**Oth'varen:** “You've seen the measurements. You know inversion can break the pattern that sustains him.”

**Thes'var:** “Yes. Your work succeeds on its own terms. That is precisely why I cannot allow it to continue.”

**Oth'varen:** “We once disagreed because we wanted to understand the same thing. Now you would preserve his will at the expense of everyone who must live beneath it.”

**Thes'var:** “I understand what you intend to protect. I reject the future you would preserve.”

**Player:** “You know what Nhal will do.”

**Thes'var:** “I know whom I serve. I know what I have chosen.”

Preserve the established finale: Thes'var knowingly rejects the protective purpose of inversion; he dies permanently, his final sabotage is discovered afterward, and Oth'varen only then learns that the correction will cost his life. He verifies alignment while alive, physically dies, and Sera directs the final inversion. Nhal's unified identity is shattered while divine essence persists. The Seven survive; the faction war continues. Q176 and Q181 retain Sera as turn-in. No new outcomes, asset changes or runtime implementation are implied. Exact cinematic staging, timing and performance remain open.

## 2026-12-17 — Dominion pre-Guardian pacing direction (LOCKED)

Creator approved moving the Dominion foreign-capital investigations earlier, targeting completion around level 31 rather than 34/35, to leave room for the shared Guardian/Anchor/Kel'vari narrative before level 40. This supersedes the previous pacing target only. Retain every approved quest concept; do not retime or change Covenant content. Approximate bands remain planning targets, not hard gates. Exact XP, convergence duration, travel and runtime implementation remain open.

## 2026-12-17 — Dominion Guardian counterpart (LOCKED)

Creator rejected a Human Guardian appearing as a friendly Dominion-land contact and approved a distinct Vaelari Guardian scholar for Dominion players. Sera remains Covenant-side; the new character belongs to the independent Guardian order, not to a political alliance, and fills the equivalent narrative function from DC-M04 through the finale. Adapt Sera's Dominion-side appearances, dialogue, quest contacts and finale function (including Q176 and Q181 turn-ins) to the counterpart; retain Covenant Sera unchanged and preserve identical shared objectives and canonical outcomes. Father remains one character accessible on both continents. No public diplomacy, shared envoy or direct Covenant–Dominion relations. Name, biography, exact placements and dialogue are not approved yet.

## 2026-12-17 — Dominion shared-campaign contact substitutions (LOCKED)

Creator approved the Dominion substitution rule: Sera → distinct Vaelari Guardian scholar; Mara → Scout Brugha; Nessa → Commander Serynth; Brynja → Tovin Gearwell and Artisan Maerith; Caelith → Scholar Serathis; Corven → High Ruler Draven Korr. Halden Marr requires a distinct Dominion Guardian who preserves the severance-versus-inversion disagreement; name, race and biography remain open. Keep Father, Kel’vari characters, Conclave and Seven shared where canon and permissions permit. Reuse shared objectives/outcomes and replace speakers, locations and dialogue only as required by faction access. Exact per-stage assignments, dialogue branches and regional access still require review. Covenant sources unchanged.

## 2026-12-17 — Dominion Guardian field operative (LOCKED)

Creator approved Halden’s Dominion counterpart as an Orc Guardian field operative. His preference for destroying Anchors comes from witnessing their destructive consequences and wanting to protect civilians; he gradually accepts evidence that bounded inversion can be safe. Preserve the severance-versus-inversion disagreement and canonical outcomes, not Halden’s exact personality. Name, detailed backstory, dialogue and locations remain open.

## 2026-12-17 — Thalira and Grask (LOCKED)

Creator approved Thalira, Vaelari Guardian scholar and analytical principal contact, and Grask, Orc Guardian veteran and protective field operative. Retain their independent identities and equivalent campaign functions; Father guides both. Thalira replaces Sera and Grask replaces Halden in Dominion quest variants only. No new political office, public faction cooperation, exact deployment or dialogue is approved.

## 2026-12-17 — Dominion Guardian Passage and faction-race consistency (LOCKED)

Creator approved a separate concealed ancient Guardian Passage within Dominion territory leading independently to Lantern Redoubt, with separate access permissions for both factions; no friendly passage into hostile homelands. Preserve low-capacity travel, Kel’vari sovereignty, and existing Covenant Passage. Exact Dominion location and implementation remain open. Creator additionally directed that Covenant NPCs belong to Covenant races; apply the corresponding faction-appropriate friendly contact rule for Dominion. Shared independent Kel’vari/Father and hostile antagonists are not political faction representatives. No public diplomacy or ordinary cross-faction cooperation.

## 2026-12-17 — Dominion Passage region and binding dialogue rule (LOCKED)

Creator approved the faction-race consistency rules and the proposed Vorrath coastal ancient ruin as the Dominion Passage regional setting. Exact ruin, coordinates and map links remain to be validated. Apply faction-appropriate friendly contacts across all dialogue, with shared neutral characters only where lore justifies access, and opposing-faction encounters only where explicitly justified. Do not connect the Vorrath homeland crisis to the Conclave.

## 2026-12-17 — Tarek Oss Dominion role distribution (LOCKED)

Creator approved distributing Tarek’s Dominion responsibilities to Othara for historical records and Artisan Maerith for Passage and Anchor technical safety, with Thalira coordinating Guardian involvement. Preserve Covenant Tarek, existing expertise and independent permissions. Neither specialist gains automatic Guardian membership. Exact per-quest assignment, staging and dialogue remain authoring work.

## 2026-12-17 — Dominion Shattered Delegation narrative tone (LOCKED)

Creator reaffirmed Draven Korr’s existing history and approved the Dominion perspective: perceived Covenant betrayal, grief, anger and guilt over persuading his brother to attend, followed by acceptance of independently authenticated evidence of Su’vareth’s manipulation and correction of the Dominion historical record. The war does not end. Preserve the brother’s official delegate status and prior opposition to peace, without naming him or inventing new chronology. Q106/Q108 evidence routes and Q115 outcome unchanged. Individual dialogue wording and deployment remain authoring work.

## 2026-12-17 — Unified Dominion summons and briefing (LOCKED)

Creator approved combining the initial summons and substantive High Ruler briefing into one audience at High City, with Draven Korr recognising homeland achievements, authorising the initial investigation and commissioning the three foreign racial capital visits. No race must return to its own homeland to obtain its equivalent evidence: provide the own-race authenticated evidence through the High City briefing, with verification against the Minor Resonator report where needed. Retain DO-M01/02 as editorial stages/references, all approved investigations, three foreign capital visits and four independently authenticated evidence sets. DO-M08 remains the investigative report/handoff rather than a duplicate political audience; preserve DC-M01–05 and return to High City after the foreign visits. No Covenant changes. Exact representative staging, travel, quest IDs and runtime remain open.

## 2026-12-17 — Ancient magical orders: surviving institution superseded (LOCKED)

Creator approved removing the previous decision that one original great magical order survives secretly as a separate active organisation. Retain the Age of Wonders orders as historical institutions and their scattered knowledge in archives, ruins and scholarly traditions; preserve the Kel’vari, Guardians, and Unmade/Conclave as distinct established actors. Q434’s earlier one-survivor selection is superseded; unanswered Q436–444 remain historical provenance, not launch development requirements. Do not invent a fourth active secret faction.

## 2026-12-17 — Divine War opposing blocs (LOCKED)

Creator approved two clear opposing sides: Guardian, Warrior, Judge and Keeper sought containment of dangerous knowledge and protection of survivors; Seeker, Shaper and Ascendant resisted restrictions in pursuit of knowledge and restoration. Both had legitimate concerns and internal tensions. Conclave manipulation intensified their disagreements without making either side inherently good or evil. These alignments do not map directly to Covenant and Dominion. Preserve Keeper’s later knowing deception in the Binding, survival of all Seven, and existing chronology. Exact battle sequence, mortal allegiances, dates and individual experiences remain open.

## 2026-12-17 — Elven schism and lost capital (LOCKED)

Creator approved the original elven capital being destroyed during the Divine War. During reconstruction, surviving elves gradually divided over religious principles and the responsibility to restrain or restore magical knowledge, ultimately forming Aelari and Vaelari civilizations. Preserve each civilization’s established new capital, patronage and sovereignty. Neither is inherently evil; precise destructive event and dates remain open.

## 2026-12-17 — Korrath and Vorrath schism (LOCKED)

Creator approved the reconstruction-era exile arising from Korrath religious authorities prohibiting certain Ascendant-associated magical practices. The future Vorrath refused to renounce them and were exiled, establishing a separate civilization on the storm coast. Preserve their established religious identities, sovereignty and historical grievances; exact prohibited practices, dates and competing historical accounts remain open.

## 2026-12-17 — Halfling migration (LOCKED)

Creator confirmed flooding of the ancestral underground valleys following the Second Sundering as the cause of the Halfling migration to the surface. Orcs offered refuge and protection; Halflings contributed engineering, agriculture and trade, laying the foundations of Dominion through cooperation. Preserve their independent guild civilization; exact sites, dates and surviving ruins remain open.

## 2026-12-17 — Alliance formation chronology (LOCKED)

Creator approved approximate chronology relative to the Binding: years 0–100 reconstruction, migrations and early schisms; years 100–200 consolidation of eight distinct civilizations; years 200–300 formal Covenant and Dominion formation from their earlier partnerships; centuries of peaceful coexistence precede escalation into war over territorial and religious disputes. Exact dates, initiating armed conflict and launch-era calendar remain open. Preserve the Shattered Delegation as a later failed peace attempt amid inherited warfare.


## 2026-12-17 — Progression balancing deferred (LOCKED)

Creator authorized publishing the approved narrative changes after editorial dialogue branch and travel access review. Leave existing XP values untouched; no new XP or level-reward balancing in this pass. Physical routes and encounter/runtime checks remain implementation work.

## 2026-12-18 — Q012 Three Books evidence clarification (LOCKED)

Creator approved making the discrepancy a genuine contradiction: the same two marked cases are recorded as departing the same Stoneford warehouse on the twelfth, before their first physical arrival there on the fourteenth. This is not ordinary transit between different locations and does not establish a culprit, motive or forgery. Preserve the three independent records, existing four-stage structure, Rowan Beck's role, retryable deduction and Q013 handoff. Exact dialogue wording is working presentation. The game-source dialogue must subsequently be reconciled against this decision; this story-only change does not claim a new runtime build or modify game assets.

## 2026-12-18 — Q021 A Convenient Suspect: Garrick gives, Mara receives (LOCKED)

Creator approved Garrick Ashford as the Q021 quest giver and Mara Thorne as its turn-in contact. Keep Garrick's account and the independent deployment/signature checks; the player reports the evidence to Mara, who concludes Q021 and offers Q022. Do not require a separate player return to Garrick merely to hand in the quest; arrange any return of his papers without an additional mandatory backtrack. Preserve Garrick's genuine opposition to peace and the distinction between that opposition and evidence of involvement. The existing Q020 prerequisite, four objective stages, Q022 handoff and all XP remain unchanged. Exact delivery wording is working. Reconcile the MMO journal endpoint, final acknowledgement and next quest availability in the consolidated implementation pass; no runtime change or verification is claimed here.

## 2026-12-18 — Human Alpha contact identities and Q025 practice witness (LOCKED)

The creator approved the **names, roles and locations** of the 17 linked
[Alpha contact profiles](Theia/Characters/Human_Alpha_NPC_Reconciliation_2026-12-18.md).
These are the fifteen Human homeland planning contacts and the two Tidehold
contacts. Martin Hale supports Q005. Elara gives and receives it. This
decision leaves biographies, appearances, family relationships, schedules,
other supporting identities and complete client interaction review open.

The creator also approved **Halden, the Valecrown petition writer**, as
the practice witness for optional Q025. Mara gives and receives the exercise.
Halden describes a public hearing. The usher's seating record helps the
player check his account. He is distinct from Halden Marr and from the
independent case witness required by Q022. Q025 cannot award case evidence,
replace Q022 or gate Q027.

## 2026-12-18 — Human Alpha narrative Zone design accepted (R16)

The creator signed off the [R16 boundaries, access and placement](https://github.com/code-studio-au/theia-mmo/blob/5fa6697da9c45e7c5d3b00c7c2abb5b58eddc2e8/content/zones/covenant/CONTINENT.md)
for H1 Millhaven, H2 Stoneford, H3 Valecrown and S1 Tidehold and accepted
**Zone design for Alpha narrative**. The design covers the farm and
freight roads, bridge and yard, gates and royal court, and the Embassy
Highway to coastal Tidehold. Historical geography proposals outside the
R16 layout retain their existing status. This decision leaves campaign
sign-off, player-facing lore review, full quest play, multiplayer and
implementation acceptance open.

## 2026-12-18 — Human Alpha lore and quest authoring accepted (R16)

The creator accepted two additional narrative categories for the Human
level 1–20 route through Millhaven, Stoneford, Valecrown and Tidehold.
The [R16 editorial review](Theia/Campaigns/Human_Alpha_R16_Editorial_Review_2026-12-18.md)
records the inventory and individual adaptations. The [revision 8 evidence](https://github.com/code-studio-au/theia-mmo/tree/41b24b0b5cab63a7553251273d89f143d1598a9a/docs/gameplay/evidence/covenant-alpha-2026-12-18)
identifies the tested export.

- **World history & lore** covers the reviewed four-zone wording and
  terminology, including the corrected scope of Vessa's two bounties.
  Text in images and prompts created only at runtime remain outside scope.
- **Homeland quest authoring** covers the 34 Human homeland quests and
  their handoff through Q035 and Q036. The accepted Alpha adaptations
  include movement checkpoints, an evacuation conveyed through dialogue
  and a surface encounter for the arrest.

These decisions complete the two Alpha narrative checklists. The next
decision records the separate route approval. NPC interactions, conditional
dialogue, encounter balance and implementation acceptance remain open.
Later milestones and the approval status of the wider working manifest
are unchanged.

## 2026-12-18 — Human Alpha racial campaign route accepted

The creator accepted **Racial campaigns** for Alpha narrative, completing
all six checks. The [approved R16 route](Theia/Campaigns/Human_Alpha_R16_Editorial_Review_2026-12-18.md#approved-human-route)
covers Human levels 1–20 through Millhaven, Stoneford, Valecrown and
Tidehold. The required sequence is Q001–Q004, Q009–Q013, Q018–Q022,
Q027–Q031 and Q035–Q036. The 15 optional homeland quests remain optional.

The decision includes the surface arrest, the return to Elara after the
commission, Amabel's registration at Tidehold and Corven's briefing.
The server completed the 21 required quests using development travel and
restored the journal after a database restart. Continuous client questing,
the full cast interaction review, conditional dialogue and implementation
acceptance remain open. The decision covers the Human Alpha route only.
