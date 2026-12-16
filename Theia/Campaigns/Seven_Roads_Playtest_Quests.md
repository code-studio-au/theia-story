# Seven Roads • playtest quests

[Seven-zone atlas](../Atlas/Seven_Roads/README.md) · [Contact directory](../Characters/Seven_Roads_Roster.md) · [Covenant campaign baseline](Covenant_Narrative_Signoff.md) · [Q001–Q036 comparison](Seven_Roads_Progress_Review.md#human-route-comparison)

**17 December 2026 · Client 0.1.0.16 · Seven Roads R9.** The previous client (0.1.0.15) carried nine quest IDs. All nine remain, with revised titles and descriptions. **23 new IDs** bring the total to **32 quests, 61 stages and 72 objectives**. There were no removals. The 23 consist of six freight and quarry jobs, five introductions from Stoneford, ten regional follow-ups and two bounties.

This is an inventory of shipped definitions. The counts say what the journal can describe. A full playthrough from accepting each quest to receiving its reward still needs evidence. The 107 outlying stops and six new city wards added conversations. None of their 148 residents offers, receives or supplies a required interaction for a quest in this build.

## Where to begin

| Thread | Entry | What unlocks what |
| --- | --- | --- |
| Courier and watch | Alden, Bram, Elowen and Rowan in Millhaven | The post mare leads to the wolf hunt. The overlook unlocks the pelt job. Meeting Elowen unlocks her escort. The remaining jobs can start independently. |
| Freight | Brenna at Millhaven | The First Load opens both the farm circuit and the crossing. Only the crossing feeds Three Books → Room for the Next Load → The Quarry Bell. |
| Five roads from Stoneford | The correspondent, Torren, Oda, Joss and Evin | Each sends the traveller to a different hub. Each region’s first local job has **no quest prerequisite**. It can be started without the introduction. |
| Regional work | Lysa, Borin, Talan, Rhael and Merrin | Each local pair has one dependency. Check the named giver of the second job, which can differ from the person receiving the first. |
| Millers’ bounty | Vessa in Millhaven | The Yellow Trail opens A Name for the Ledger. One leader anywhere qualifies. There are 21 choices for this single quest. |

## Relationship to the campaign

Three titles match [Human campaign](Human_1_80_Canonical_Campaign.md) entries explicitly cited by the [game’s source brief](../../../theia-mmo/content/zones/covenant/README.md). Treat them as adaptations. Preserve the [Human register](../Characters/Human_1_20_Zone_NPC_Register.md) and [editorial manifest](Human_1_80_Current_Quest_Authoring_Manifest.json) when reconciling endpoints.

| Story reference | In the R9 journal | Open before campaign credit |
| --- | --- | --- |
| Q011 · [At the River Crossing](#at-the-river-crossing) | Brenna → Evin at the caravan stop → freight yard → Nera. The player makes the crossing. | The register lists Brenna at both ends and Q010 precedes the crossing in the manifest. Resolve the handoff, caravan arrival and protected route expectations. Elowen’s escort belongs to another quest. |
| Q012 · [Three Books](#three-books) | Mara’s Stoneford Correspondent opens and closes the job. Perrin, Evin and Nera supply three accounts of the quarry load. | The canonical summary and manifest use the correspondent. The Human register and scripts name Clerk Rowan Beck. Confirm whether this working name belongs to the same role. Three conversations count for R9, with no separate recorded choice of the discrepant consignment. |
| Q014 · [The Quarry Bell](#the-quarry-bell) | Joss sends the player to the outdoor pit head. The watch reports survivors. Kill two wolves, check the tally area, return to Joss. | The campaign calls for cave predators and a returned shift tally. R9 uses a location check. Its prerequisite is the yard job. Keep Q014 optional in the campaign. |

The crossing starts after The First Load, without a Q001–Q010 sequence. The correspondent’s next introduction can start independently. No assignment of the other playtest jobs to Q numbers, racial campaign IDs, shared summons or later revelations follows from a shared name. Keep [Q035 and Q036](Covenant_20_40_Shared_Campaign.md) separate. This inventory leaves authored XP and chapter boundaries in place.

## How to read the entries

All quests are once per character. **Requires** lists explicit quest prerequisites only. A numbered step is one stage. Objectives within it all count and may share a stage. The lines below follow the shipped labels. Coordinates in the atlas use X, Z in metres. XP and any quest item grants are the values recorded in this build.

The two regional hunts and Tracks in Threes share the kill target `theia.dev.training-creature`. The kill fields specify a count and target without an area constraint. The locations in the objectives give narrative direction. A separate reach step can still be mandatory. Vessa uses `theia.foe.enemy` and `theia.foe.boss`. Ordinary enemies, leaders and wolves have different credit rules.

## Previous titles

| 0.1.0.15 | 0.1.0.16 |
| --- | --- |
| Meet the guide | [The Post Mare Came Home](#the-post-mare-came-home) |
| Practice and report | [Tracks in Threes](#tracks-in-threes) |
| Survey the western overlook | [The Western Overlook](#the-western-overlook) |
| Pelts for the guide | [A Lining for the Saddle](#a-lining-for-the-saddle) |
| Read the roadside orders | [A Letter in the Grass](#a-letter-in-the-grass) |
| Report to the steward | [Another Pair of Hands](#another-pair-of-hands) |
| Meet Ranger Elowen | [The Grove Watch](#the-grove-watch) |
| Follow the NPC | [Beneath the Old Tree](#beneath-the-old-tree) |
| Rowan's lost compass | [Rowan's Lost Compass](#rowans-lost-compass) |

## Millhaven courier and watch

Bram’s two-page *Roadside Orders* asks Alden to check the seal if copies turn up. The nick leaves a white crescent above a mill wheel. The courier makes it home a day after the mare. These details belong to the local letter and Alden’s account.

### The Post Mare Came Home

`theia.dev.quest-introduction` · Revised · 25 XP

**Start and return** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Ask Alden what happened on the road · Ask Alden about supplies
2. Offer to carry Alden's report

### Tracks in Threes

`theia.dev.quest-follow-up` · Revised · 25 XP

**Start and return** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** [The Post Mare Came Home](#the-post-mare-came-home)

1. Defeat three wolves · Ask Alden which wolves to watch

### The Western Overlook

`theia.dev.quest-overlook` · Revised · 25 XP

**Start and return** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Scout the western grove about 110 metres northwest of Alden

### A Lining for the Saddle

`theia.dev.quest-wolf-pelts` · Revised · 25 XP · 3 × Road Token

**Start and return** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** [The Western Overlook](#the-western-overlook)

1. Bring three wolf pelts

### A Letter in the Grass

`theia.dev.quest-roadside-orders` · Revised · 25 XP · 2 × Road Token

**Start and return** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Read the roadside orders · Bring one copy of the orders

### Another Pair of Hands

`theia.dev.quest-steward-delivery` · Revised · 25 XP · 1 × Road Token

**Start** [Alden](../Characters/Seven_Roads_Roster.md#alden) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) → **Return** [Bram](../Characters/Seven_Roads_Roster.md#bram) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Report to the village steward

### The Grove Watch

`theia.dev.quest-meet-ranger` · Revised · 25 XP

**Start** [Bram](../Characters/Seven_Roads_Roster.md#bram) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) → **Return** [Ranger Elowen](../Characters/Seven_Roads_Roster.md#ranger-elowen) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Speak with Ranger Elowen

### Beneath the Old Tree

`theia.dev.quest-follow-ranger` · Revised · 25 XP

**Start and return** [Ranger Elowen](../Characters/Seven_Roads_Roster.md#ranger-elowen) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** [The Grove Watch](#the-grove-watch)

1. Follow Ranger Elowen and secure the meeting point (stay within 10 m of Elowen on the way to the ancient tree).

### Rowan's Lost Compass

`theia.dev.quest-lost-compass` · Revised · 25 XP

**Start and return** [Rowan](../Characters/Seven_Roads_Roster.md#rowan) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Recover the Lost Compass in the meadow southwest of Rowan

## Freight and quarry

Follow the grain out of Millhaven. At Stoneford, Evin remembers a double seal, Perrin has an added destination and Nera has a departure with no matching arrival. The quarry watch can account for two workers. The journal makes no finding about who changed the paperwork.

### The First Load

`theia.covenant.first-load` · Added · 65 XP

**Start and return** [Brenna Holt](../Characters/Seven_Roads_Roster.md#brenna-holt) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Check the village granary
2. Check the roadside store and cart turnout

### Around the Farm Lanes

`theia.covenant.farm-lanes` · Added · 70 XP

**Start and return** [Brenna Holt](../Characters/Seven_Roads_Roster.md#brenna-holt) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** [The First Load](#the-first-load)

1. Check the village well
2. Visit the Eastfield grain yard
3. Visit the Longacre threshing yard

### At the River Crossing

`theia.covenant.at-the-crossing` · Added · 110 XP

**Start** [Brenna Holt](../Characters/Seven_Roads_Roster.md#brenna-holt) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) → **Return** [Nera Holt](../Characters/Seven_Roads_Roster.md#nera-holt) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) · **Requires** [The First Load](#the-first-load)

1. Check the caravan arrivals with Evin
2. Reach the freight yard across the stone bridge

### Three Books

`theia.covenant.three-books` · Added · 105 XP

**Start and return** [Mara’s Stoneford Correspondent](../Characters/Seven_Roads_Roster.md#maras-stoneford-correspondent) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) · **Requires** [At the River Crossing](#at-the-river-crossing)

1. Compare Perrin’s stock book · Check the courier docket · Read the warehouse tally

### Room for the Next Load

`theia.covenant.work-yard` · Added · 105 XP

**Start and return** [Nera Holt](../Characters/Seven_Roads_Roster.md#nera-holt) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) · **Requires** [Three Books](#three-books)

1. Check the market well and cart space
2. Check the smithy’s freight apron

### The Quarry Bell

`theia.covenant.the-quarry-bell` · Added · 125 XP

**Start and return** [Joss Arden](../Characters/Seven_Roads_Roster.md#joss-arden) at [Greyfall Quarry](../Atlas/Seven_Roads/Stoneford.md#greyfall-quarry) · **Requires** [Room for the Next Load](#room-for-the-next-load)

1. Reach Greyfall’s pit head
2. Ask the watch about the missing workers · Defeat wolves at the quarry
3. Check the shift tally at the loading shed

## Five introductions from Stoneford

These journeys introduce the clerk, shift foreman, healer, watch captain and pass warden. The speakers give a practical reason to take each road.

### A Copy for the Witness

`theia.covenant.witness-copy` · Added · 90 XP

**Start** [Mara’s Stoneford Correspondent](../Characters/Seven_Roads_Roster.md#maras-stoneford-correspondent) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) → **Return** [Lysa](../Characters/Seven_Roads_Roster.md#lysa) at [Valecrown](../Atlas/Seven_Roads/Valecrown.md#valecrown) · **Requires** none

1. Travel east from Stoneford to Valecrown
2. Ask Lysa where to leave a witness copy

### A Place on the Shift

`theia.covenant.hands-needed` · Added · 100 XP

**Start** [Torren Vale](../Characters/Seven_Roads_Roster.md#torren-vale) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) → **Return** [Borin](../Characters/Seven_Roads_Roster.md#borin) at [Orndal](../Atlas/Seven_Roads/Orndal.md#orndal) · **Requires** none

1. Climb northwest to Orndal
2. Ask Borin what work is left in the hold

### The Inn's Empty Jars

`theia.covenant.jars-of-mint` · Added · 95 XP

**Start** [Oda Flint](../Characters/Seven_Roads_Roster.md#oda-flint) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) → **Return** [Nivelle](../Characters/Seven_Roads_Roster.md#nivelle) at [Boughstead](../Atlas/Seven_Roads/Greenward.md#boughstead) · **Requires** none

1. Travel southwest to Boughstead in the Greenward
2. Ask Nivelle whether she can take the jars

### On the High Haul

`theia.covenant.high-haul` · Added · 95 XP

**Start** [Joss Arden](../Characters/Seven_Roads_Roster.md#joss-arden) at [Greyfall Quarry](../Atlas/Seven_Roads/Stoneford.md#greyfall-quarry) → **Return** [Rhael](../Characters/Seven_Roads_Roster.md#rhael) at [Ridgewatch](../Atlas/Seven_Roads/Canopy_Marches.md#ridgewatch) · **Requires** none

1. Travel south to Ridgewatch in the Canopy Marches
2. Ask Rhael where the patrol ends

### A Light at the Pass

`theia.covenant.lamp-code` · Added · 90 XP

**Start** [Evin Reed](../Characters/Seven_Roads_Roster.md#evin-reed) at [Stoneford](../Atlas/Seven_Roads/Stoneford.md#stoneford) → **Return** [Merrin Vale](../Characters/Seven_Roads_Roster.md#merrin-vale) at [Border Pass](../Atlas/Seven_Roads/Treaty_Marches.md#border-pass) · **Requires** none

1. Head north from Stoneford to the Border Pass
2. Ask Merrin for the road to Parley Camp

## Valecrown

Netta’s family mark survives a damaged index. The watch still has forty mouths to feed and only thirty loaves.

### A Bird's Foot in Flour

`theia.covenant.flour-mark` · Added · 85 XP

**Start and return** [Lysa](../Characters/Seven_Roads_Roster.md#lysa) at [Valecrown](../Atlas/Seven_Roads/Valecrown.md#valecrown) · **Requires** none

1. Ask Lysa which names the water took
2. Visit North Stores northeast of Valecrown
3. Ask Netta Reed to show you her family's mark

### The Last Heat in the Brick

`theia.covenant.last-heat` · Added · 100 XP · 4 × Road Token

**Start and return** [Arden Pike](../Characters/Seven_Roads_Roster.md#arden-pike) at [Valecrown](../Atlas/Seven_Roads/Valecrown.md#valecrown) · **Requires** [A Bird's Foot in Flour](#a-birds-foot-in-flour)

1. Ask Netta at North Stores for ten more loaves · Agree on a delivery door with Devon

## Orndal

Paired tools and the sound of a repaired bell give the old shift two ways to find one another.

### The Empty Hooks

`theia.covenant.empty-hooks` · Added · 120 XP

**Start and return** [Borin](../Characters/Seven_Roads_Roster.md#borin) at [Orndal](../Atlas/Seven_Roads/Orndal.md#orndal) · **Requires** none

1. Learn how the crews claimed their tools · Ask Dagna which tools she can save
2. Find Torven at the Old Mine southeast of Orndal and ask for the tallies
3. Collect the Paired Tallies from the brass case by Torven

### The Second Strike

`theia.covenant.second-strike` · Added · 85 XP · 4 × Road Token

**Start and return** [Dagna](../Characters/Seven_Roads_Roster.md#dagna) at [Orndal](../Atlas/Seven_Roads/Orndal.md#orndal) · **Requires** [The Empty Hooks](#the-empty-hooks)

1. Ask Dagna what the bell needs
2. Stand outside the Old Mine
3. Check whether Torven heard the forge bell

## Greenward

Rain, bruising fruit and the healer’s rounds put a deadline on moving the carts and getting the relief crew back inside.

### Before the Fruit Turns

`theia.covenant.press-day` · Added · 85 XP

**Start** [Talan](../Characters/Seven_Roads_Roster.md#talan) at [Boughstead](../Atlas/Seven_Roads/Greenward.md#boughstead) → **Return** [Maerin](../Characters/Seven_Roads_Roster.md#maerin) at [Orchard Press](../Atlas/Seven_Roads/Greenward.md#orchard-press) · **Requires** none

1. Ask Talan about a safe path for the crew · Ask Nivelle how she makes her rounds
2. Follow the orchard lane east to the press
3. Ask Maerin which cart needs the dry bay

### The Dawn Key

`theia.covenant.before-dawn` · Added · 75 XP · 4 × Road Token

**Start** [Maerin](../Characters/Seven_Roads_Roster.md#maerin) at [Orchard Press](../Atlas/Seven_Roads/Greenward.md#orchard-press) → **Return** [Nivelle](../Characters/Seven_Roads_Roster.md#nivelle) at [Boughstead](../Atlas/Seven_Roads/Greenward.md#boughstead) · **Requires** [Before the Fruit Turns](#before-the-fruit-turns)

1. Ask Maerin for the relief crew's key
2. Collect the Press Key from the brass case by Maerin

## Canopy Marches

Six voices went up, four came down. The second job asks for a search and wolf kills. There is no separate escort objective for the haulers.

### Two Whistles

`theia.covenant.two-whistles` · Added · 90 XP

**Start** [Rhael](../Characters/Seven_Roads_Roster.md#rhael) at [Ridgewatch](../Atlas/Seven_Roads/Canopy_Marches.md#ridgewatch) → **Return** [Veyrien](../Characters/Seven_Roads_Roster.md#veyrien) at [Slate Shelf](../Atlas/Seven_Roads/Canopy_Marches.md#slate-shelf) · **Requires** none

1. Check the supply of splints with Thaelis
2. Climb northeast to the Slate Shelf
3. Ask Veyrien for a route past the washout

### Two Voices Short

`theia.covenant.two-missing` · Added · 135 XP · 4 × Road Token

**Start** [Veyrien](../Characters/Seven_Roads_Roster.md#veyrien) at [Slate Shelf](../Atlas/Seven_Roads/Canopy_Marches.md#slate-shelf) → **Return** [Rhael](../Characters/Seven_Roads_Roster.md#rhael) at [Ridgewatch](../Atlas/Seven_Roads/Canopy_Marches.md#ridgewatch) · **Requires** [Two Whistles](#two-whistles)

1. Ask Veyrien about the missing haulers
2. Check the bank 50 metres east of the Slate Shelf
3. Defeat two wolves

## Treaty Marches

A broken axle explains the paired lamps. Els owes a porter supper and needs the loan recorded at the gate.

### Two Lights Together

`theia.covenant.two-lights` · Added · 90 XP

**Start** [Merrin Vale](../Characters/Seven_Roads_Roster.md#merrin-vale) at [Border Pass](../Atlas/Seven_Roads/Treaty_Marches.md#border-pass) → **Return** [Isen Marr](../Characters/Seven_Roads_Roster.md#isen-marr) at [Parley Camp](../Atlas/Seven_Roads/Treaty_Marches.md#parley-camp) · **Requires** none

1. Follow the road northeast to Parley Camp
2. Ask Isen Marr for the evening count
3. Ask Els what happened at the bend

### One Warm Handle

`theia.covenant.one-warm-handle` · Added · 100 XP · 4 × Road Token

**Start** [Els](../Characters/Seven_Roads_Roster.md#els) at [Parley Camp](../Atlas/Seven_Roads/Treaty_Marches.md#parley-camp) → **Return** [Pell](../Characters/Seven_Roads_Roster.md#pell) at [Border Pass](../Atlas/Seven_Roads/Treaty_Marches.md#border-pass) · **Requires** [Two Lights Together](#two-lights-together)

1. Ask Isen where the lamp tallies are kept
2. Collect the Lamp Tallies from the brass case by Isen · Confirm the loan with Pell at the Border Pass · Ask Merrin who takes the second watch

## Bounties

The spilled grain points towards Crowsack Yard. Vessa accepts qualifying kills throughout the Seven Roads. The descriptions mention pooled copper. The quest item grant table lists no cash grant for these jobs.

### The Yellow Trail

`theia.covenant.split-sacks` · Added · 90 XP

**Start and return** [Vessa](../Characters/Seven_Roads_Roster.md#vessa) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** none

1. Defeat three ordinary enemies of the Seven Roads, excluding wolves

### A Name for the Ledger

`theia.covenant.camp-bounty` · Added · 150 XP

**Start and return** [Vessa](../Characters/Seven_Roads_Roster.md#vessa) at [Millhaven](../Atlas/Seven_Roads/Millhaven.md#millhaven) · **Requires** [The Yellow Trail](#the-yellow-trail)

1. Defeat one named camp boss anywhere in the seven regions

## Evidence

The comparison uses `world/gameplay/quest.json` in both Linux payloads, keyed by `id`. The current dialogue, placement, area, document, item and quest reward catalogues supply the other details. See the [source and verification notes](../Atlas/Seven_Roads/README.md#evidence-and-limits) for versions, checks and remaining limits.
