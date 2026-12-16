# Theia Story

This repository is the home for Theia's story, lore, zones, NPCs, characters,
campaigns, quests and narrative decisions. It was separated from `theia-mmo`
on 27 November 2026 at the creator's request. These are narrative design
documents; they do not establish working quests, NPCs, combat, persistence or
approved engineering requirements.

Keep `theia-story` and `theia-mmo` as sibling checkouts so cross-repository
engineering links resolve. Start with the authority and reading order below.
The `Theia/` directory retains its existing Obsidian-friendly organization.
See [migration provenance](MIGRATION.md) for the source revision and file inventory.

## Current authority — read this first

The historical import table below records source provenance and is **not** the current campaign reading order. For active Human story work, use [Current Human Campaign](Theia/Campaigns/CURRENT_HUMAN_CAMPAIGN.md), then [Canonical 1–80 Campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md) and the [184-quest authoring manifest](Theia/Campaigns/Human_1_80_Current_Quest_Authoring_Manifest.json). The manifest is editorial planning, not executable Rust quest data. Unique unused historical hooks belong in the [legacy ideas archive](Theia/Campaigns/Human_Legacy_Sidequest_Zone_Character_Archive.md). [Story decisions](DECISIONS.md) govern precedence. The [temporary cleanup tracker](STORY_CLEANUP_TRACKER.md) is noncanonical and must be removed after final verification.

The older 1–60 campaign, quest register and imported review materials below are historical references only. Their old quest counts, progression and finale do not override the approved 1–80 campaign. Historical source documents may still contain unreconciled details; do not delete them without comparison and link verification.

## Covenant playtest world

The [Seven Roads atlas](Theia/Atlas/Seven_Roads/README.md) records the seven playable regions in client 0.1.0.16, including outlying works, ruins, enemy camps and the six new wards of Valecrown. Look up a [resident and their dialogue](Theia/Characters/Seven_Roads_Roster.md) or [compare the 32 journal quests with campaign plans](Theia/Campaigns/Seven_Roads_Playtest_Quests.md). The [milestone review](Theia/Campaigns/Seven_Roads_Progress_Review.md) checks the public tracker against these placements and the Human route to Tidehold. Local interpretations retain WORKING status.

## All racial homeland campaigns — levels 1–20

The [unified eight-race overview](RACIAL_1_20_OVERVIEW.md) indexes 369 quest concepts across 24 homeland zones: Covenant 148 (85 main, 63 optional), Dominion 221 (149 main, 72 optional). These are narrative concepts, not executable quests. The Dwarven campaign is the authoring-quality benchmark, not a numerical cap.

## Dominion racial campaigns — levels 1–20

All four Dominion homeland quest catalogues are approved: Orcs (42 main / 18 optional), Vaelari (30 / 18), Vorrath (37 / 18), Halflings (40 / 18). Retain all 60 Orc quests for progression testing.

| Race | Campaign catalogue | Zone and NPC register |
|---|---|---|
| Orcs | [60 quests](Theia/Campaigns/Orc_1_20_Quest_Catalogue.md) | [Register](Theia/Characters/Orc_1_20_Zone_NPC_Register.md) |
| Vaelari | [48 quests](Theia/Campaigns/Vaelari_1_20_Quest_Catalogue.md) | [Register](Theia/Characters/Vaelari_1_20_Zone_NPC_Register.md) |
| Vorrath | [55 quests](Theia/Campaigns/Vorrath_1_20_Quest_Catalogue.md) | [Register](Theia/Characters/Vorrath_1_20_Zone_NPC_Register.md) |
| Halflings | [58 quests](Theia/Campaigns/Halfling_1_20_Quest_Catalogue.md) | [Register](Theia/Characters/Halfling_1_20_Zone_NPC_Register.md) |

Vaelari, Vorrath and Halfling hub and contact roles are approved narrative planning; Orc contact assignments remain working design. Detailed dialogue, supporting names, precise placements, encounter mechanics and runtime implementation remain open. Dominion level 20–40 routes are not yet established.

## Covenant racial campaigns — levels 1–20

All four Covenant racial openings are now documented: Human (Q001–Q034: 19 main / 15 optional), Aelari (18 / 16), Dwarven (24 / 16), and Korrath (24 / 16). **148 homeland quest concepts across 12 existing zones.** The Human narrative is locked, Aelari is approved for further work, and the Dwarven and Korrath narrative baselines are approved; detailed authoring and runtime implementation remain separately scoped.

Start with [Covenant racial 1–20 overview](COVENANT_RACIAL_1_20_OVERVIEW.md) for the one-page quest, zone, settlement and NPC matrix. [Human NPC/quest register](Theia/Characters/Human_1_20_Zone_NPC_Register.md) · [Aelari NPC/quest register](Theia/Characters/Aelari_1_20_Zone_NPC_Register.md) · [Dwarven NPC/quest register](Theia/Characters/Dwarven_1_20_Zone_NPC_Register.md) · [Korrath NPC/quest register](Theia/Characters/Korrath_1_20_Zone_NPC_Register.md).

Q035 and Q036 are the shared summons and Tidehold briefing; no other race inherits the Human royal-case prerequisites. Do not use earlier open-plot statements to override the newer racial campaign decisions.

## Korrath levels 1–20

[The Weight of the Ancestors — approved arc](KORRATH_LEVEL_1_20_APPROVED_ARC.md)
is the recorded narrative and quest-catalogue baseline. Its supporting
[zone/NPC roster](KORRATH_LEVEL_1_20_ZONE_NPC_ROSTER.md),
[settlements and characters](KORRATH_LEVEL_1_20_SETTLEMENTS_AND_CHARACTERS.md), and
[geography and layouts](KORRATH_LEVEL_1_20_ZONE_GEOGRAPHY_LAYOUT.md) retain their
draft status. Proposed names and placements are not approved by this transfer.
K1/K2/K3 use the existing Covenant map boundaries. Creator-confirmed Covenant Terrain & Zone Atlas (planning revision 4; supplied 2026-12-02): **K1 First Highlands (levels 1–6, 3.65 km²), K2 Wardstone Uplands (levels 6–12, 4.77 km²), K3 Drom Kar / Chronicle Basin (levels 12–20, 4.39 km²)**. Shared transition levels 6 and 12 are intentional. Existing boundaries, terrain and land areas are unchanged. Chapter titles are narrative labels, not zone names. The approved 24 main and 16 optional quests retain their order and objectives; individual quest level tuning is editorial, not executable content. These documents are narrative
planning, not executable quests or authored runtime placements.

## Historical import index (not current campaign authority)

| Subject | Documents |
|---|---|
| Reading order and canon rules | [Imported documentation guide](THEIA_DOCUMENTATION_GUIDE.md), [local decisions and maintenance](DECISIONS.md) |
| World and lore | [World Bible](THEIA_WORLD_BIBLE.md), [Interwoven Chronicle](THEIA_INTERWOVEN_CHRONICLE.md) |
| Characters | [Character Arcs](THEIA_CHARACTER_ARCS.md), [Campaign character cards](Theia/Characters/Characters.md) |
| Campaign acts and revelation | [Modern Story Revelation Timeline](THEIA_MODERN_STORY_REVELATION_TIMELINE.md), [Human Act I](THEIA_HUMAN_ACT_I_STORY.md), [Canonical Human 1–80 Campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md) |
| Quests and encounters | [Human Quest Register](THEIA_HUMAN_QUEST_REGISTER.md), [Current Encounter Design](Theia/Campaigns/Human_1_80_Encounter_Barks_and_Cinematic_Timing.md), [Connected Racial Stories](Theia/Campaigns/Human_Legacy_Sidequest_Zone_Character_Archive.md) |
| Settlements and world population | [Human Heartlands Settlement Register](THEIA_HUMAN_HEARTLANDS_SETTLEMENT_REGISTER.md), [Zone Population Framework](THEIA_ZONE_POPULATION_FRAMEWORK.md) |
| Story scenes | [Memory Scenes](THEIA_MEMORY_SCENES.md) |
| Decisions and source recovery | [Source Decision Recovery and audit evidence](THEIA_SOURCE_DECISION_RECOVERY.md) |
| Campaign review | [Current Human Campaign](Theia/Campaigns/CURRENT_HUMAN_CAMPAIGN.md) (historical review retired; see Git history) |

## Approval and precedence

This is the repository-wide story authority hierarchy, confirmed by the creator
on 3 November 2026. Authority is scoped by subject; narrative authority does not
approve executable quest data or engineering changes.

1. **Creator-confirmed decisions** have highest authority. Later explicit decisions
   override earlier ones; [Story decisions](DECISIONS.md) records the current locks,
   supersession and evidence. An assistant proposal or older summary is not approval.
2. **[World Bible](THEIA_WORLD_BIBLE.md)** is the reference for established world
   facts, divine history, races, magic and institutions.
3. **[Interwoven Chronicle](THEIA_INTERWOVEN_CHRONICLE.md)** is the historical
   narrative, subject to creator decisions. Proposed connective material is not
   automatically locked canon.
4. **Racial campaign authority:** the [unified racial overview](RACIAL_1_20_OVERVIEW.md) indexes each distinct homeland campaign and its approval status. The **[Canonical Human 1–80 Campaign](Theia/Campaigns/Human_1_80_Canonical_Campaign.md)**
   governs approved Human launch progression, revelations, deaths and ending.
5. **[Quest Authoring Manifest](Theia/Campaigns/Human_1_80_Current_Quest_Authoring_Manifest.json)**
   is the single working inventory of 184 Human quest concepts. It must conform to
   the canonical narrative and is not executable Rust content.
6. **Supporting character, location, dialogue and encounter documents** are
   authoritative only within their explicitly approved scope.
7. **[Legacy Ideas Archive](Theia/Campaigns/Human_Legacy_Sidequest_Zone_Character_Archive.md)**
   preserves unapproved historical and future possibilities, not active canon.

### Canon classifications

- **LOCKED:** explicitly confirmed by the creator.
- **CANONICAL:** established by the current approved narrative, subject to later
  creator decisions. This does not imply every supporting implementation detail is locked.
- **WORKING:** a proposal being developed, not approved canon.
- **OPEN:** requires a decision; preserve the exact unresolved question.
- **SUPERSEDED:** replaced by a later decision; retain provenance, not authority.
- **ARCHIVED:** preserved for possible future use, not active canon.

Historical `CONFIRMED` and `USER LOCKED` labels mean LOCKED only where explicit
creator approval supports their stated scope. `Needs Review` denotes WORKING
material, not a conflicting approval class. Do not relabel an entire mixed-status
document as locked merely because one section contains a creator decision.

Human Act I's approved narrative foundation remains preserved. The historical
1–60 packet's 92 H-series, 24 HS-series and 12 native-side proposals were not
approved by import; they do not downgrade or replace the approved 1–80 campaign.
H/HS identifiers remain provenance, not approved runtime mappings. Keep world
truth separate from player knowledge and revelation timing. Record a fact once
in its authoritative home and link supporting documents to it.

Open questions belong with their relevant authoritative source, including the
[World Bible](THEIA_WORLD_BIBLE.md), not a second canon ledger. Interpret historical
open-question lists under later creator locks; a resolved question does not become
OPEN again merely because an older record still lists it.

## Import provenance and limits

The 19 documents were recovered from the locally available Engine `origin/main`
commit `94cc79228bc90db13d83116f76f6cdba51b72630`, which merged the campaign branch
at `d89257a9ecb270a18542eed2f9f31acef0b65a3c`. They were absent from the Engine's
checked-out rendering benchmark branch. This is a transfer from those local Git
objects; remote freshness was not checked.

[IMPORT_MANIFEST.json](IMPORT_MANIFEST.json) records every original path and both
source and destination SHA-256 hashes. At import, eighteen documents were byte-identical;
the then-imported reconciliation report's extractor link was adjusted to the source commit. Later consolidation and retirement do not rewrite that transfer baseline.
The Engine checkout and history were left unchanged.

The original 403-page story PDF and full generated question/answer audit registers
are not in this source snapshot. Historical claims about their examination have
not been independently reverified during this import. The historical extraction workflow referenced by
the guide belongs to the Engine's tools; that tool was not migrated.
Private conversation/account exports were not copied.

Historical headings referring to a custom MMO engine are retained as provenance.
The active game uses the [MMO engineering architecture](../theia-mmo/docs/engineering/README.md).
Narrative decisions do not silently override that architecture or create gameplay
implementation commitments.



## Level 20–40 continuation

See the [shared Covenant level 20–40 campaign](Theia/Campaigns/Covenant_20_40_Shared_Campaign.md). The approved structure reuses regional quest chains with racial introductions and transitions, preserves the canonical Human route, and introduces Valecrown's shared non-Human investigation. Detailed authoring and runtime implementation remain separately scoped.

The [detailed 20–40 authoring pass](Theia/Campaigns/Covenant_20_40_Authoring_Pass.md) provides racial transitions, dialogue, route prerequisites, pacing and static consistency checks. The [shared NPC and zone register](Theia/Characters/Covenant_20_40_Zone_NPC_Register.md) extends all four homeland registers. Working authoring is not runtime certification.


## Complete racial campaign reading order

[Visual campaign flowcharts — Covenant and Dominion, levels 1–80](Theia/Campaigns/Theia_Racial_Campaign_Flowcharts.md) provide an editable, derived route reference showing homeland zones, racial capital visits, shared quest chapters and faction-specific homecomings. They do not supersede the linked canonical sources or lock provisional routing and pacing.

Four racial route indexes now cover levels 1–80; shared quest definitions remain in one authoritative source. Levels 40–80 use the identical quest progression, with a racial homeland variant for Q184. [Human](Theia/Campaigns/Human_1_80_Canonical_Campaign.md) · [Dwarven](Theia/Campaigns/Dwarven_1_80_Campaign_Outline.md) · [Aelari](Theia/Campaigns/Aelari_1_80_Campaign_Outline.md) · [Korrath](Theia/Campaigns/Korrath_1_80_Campaign_Outline.md).

## Covenant dialogue and NPC navigation

[Dialogue review and conditional supplement](Theia/Campaigns/Covenant_1_80_Dialogue_Review.md) · [Consolidated NPC index](Theia/Characters/Covenant_1_80_NPC_Index.md) · [Shared finale and racial homecomings](Theia/Campaigns/Human_80_Finale_NPC_Dialogue_Scripts.md). First-pass dialogue coverage is distinct from production readiness.


### 17 December Dominion narrative review

[Dominion dialogue and travel editorial review](Theia/Campaigns/Dominion_17_December_Editorial_Review.md) indexes the new working homeland, faction and shared dialogue overlays. Creator decisions and the updated campaign govern conflict resolution; XP balancing is deferred, and physical travel/runtime remain unverified.
