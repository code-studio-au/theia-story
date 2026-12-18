# Human Alpha NPC reconciliation — 18 December 2026

## Current Alpha decisions

On 18 December the [creator approved](../../DECISIONS.md) the names, roles and locations of every linked card in the table below. Millhaven has Elara Fenwick, Darian Cole, Sister Anwen, Brenna Holt, Martin Hale, Tomas Greymere and Heddan Pike. Stoneford has Rowan Beck, Joss Arden and Agnes Holt. Valecrown has Mara Thorne, Lysa Marden, King Aldren Vaelmont, Garrick Ashford and Edwin Shaw. Tidehold has Amabel Cross and Corven Vaelmont. This confirms all **15 homeland and two transition profiles**. Martin supports the farm work. The distinct journal endpoint count remains 16.

Apply these corrections to the dated source snapshot below.

- Q021 starts with Garrick and ends with Mara, who offers Q022.
- The petition witness supplies the required Q022 account only. The approved [petition writer Halden](Seven_Roads_Roster.md#halden) supplies Q025 practice testimony only. In the [R16 candidate](https://github.com/code-studio-au/theia-mmo/pull/82) he is `theia.covenant.hal` at 10325 east, 9754 south in Valecrown. This brings the runtime contact count to **44**. He is separate from Halden Marr and outside the 17-card register.

The [runtime checks](https://github.com/code-studio-au/theia-mmo/tree/5fa6697da9c45e7c5d3b00c7c2abb5b58eddc2e8/docs/gameplay/evidence/covenant-alpha-2026-12-18) cover placements and selected interactions. Full NPC interaction acceptance remains open.

## Earlier source review

**Status: source-level role and placement review, not exhaustive runtime or creator name ratification.** Follow [canonical Human campaign](../Campaigns/Human_1_80_Canonical_Campaign.md), [manifest](../Campaigns/Human_1_80_Current_Quest_Authoring_Manifest.json), [Human NPC register](Human_1_20_Zone_NPC_Register.md), [shared NPC register](Covenant_20_40_Zone_NPC_Register.md), and [Alpha narrative review](../Campaigns/Human_Alpha_Narrative_Evidence_Review_2026-12-18.md). This is a derived evidence record. No game assets, dialogue outcomes, XP, IDs, quest rules, approved character details or placements were changed.

## Results

- 36 distinct Alpha quests, 72 giver/turn-in assignments, 16 distinct journal endpoint actor aliases (14 Human homeland + Amabel and Corven), and 27 distinct supporting-only aliases, for **43 source contact aliases**. All 43 match one distinct actor ID and source placement. Repeated quest/stage references do not create new persons.
- The previous 11 / 15 homeland profile coverage measured the 15 named planning identities, including Martin as supporting-only. Four missing homeland cards are now written and source-reconciled: Martin Hale, Rowan Beck, Agnes Holt and Edwin Shaw. The separate Alpha handoff has Corven’s existing card and Amabel Cross’s new card. **15 / 15 planned homeland profiles documented**, not 15 distinct journal endpoints. All 16 Alpha journal endpoints have a card; names and biography approval limits stay as recorded.
- Canonical Q005 and Q013 both offer and return through Elara. Earlier register assigned Martin and Rowan as journal givers; their local scene roles remain intact. Q020 uses Aldren at both endpoints and Cassian as supporting speaker. Q010 Heddan is the implemented offer/return contact after Elara’s contextual referral. No authority to change canonical outcomes.
- Compare source positions to committed [R16 full-realm review](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/REVIEW.md): movement controller reached all 584 speaking posts within dialogue range and line of sight; earlier website Alpha coverage records 43/43 contacts. Source lookup and prior reported accessibility establish placement cross-check evidence, not a fresh interaction test or proof of every dialogue branch. Owner’s editor walkthrough corroborates traversability. Exact final exported actor positions, persistent state and runtime interactions require native verification.

## Sources and coordinates

MMO revision `ffbb85fe3bc6b609994911f93208b7cb70c7d46b`: [four campaign scripts and campaign contacts](https://github.com/code-studio-au/theia-mmo/tree/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/campaign), [inherited contacts](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/content/zones/covenant/contacts.json), [compiler](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/covenant_campaign.py), [continent transform](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/prepare_covenant_continent.py), [coordinate frame](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/covenant_continent.py), [port positions](https://github.com/code-studio-au/theia-mmo/blob/ffbb85fe3bc6b609994911f93208b7cb70c7d46b/tools/covenant_port_city.py), [R9 roster](Seven_Roads_Roster.md). Full realm east/south metres are derived by adding 4442/4886 to the old placements; three Tidehold contacts use the port offsets instead. These are **source-derived** values, not fresh exported position measurements. Preserve distinct legacy IDs; aliases and appearances do not establish identity merging.

## All speaking actor aliases

| Character / role | Source actor ID | Location band | Derived east, south m | Quest endpoints | Speaking-objective references | Individual card |
|---|---|---|---|---|---|---|
| Elara Fenwick | `theia.people.elara` | Millhaven | 5767, 8521 | Give: Q001, Q005, Q009, Q013, Q017, Q032, Q035; return: Q001, Q005, Q009, Q013, Q017, Q031, Q032 | Q001, Q009, Q013, Q017, Q031, Q032, Q035 | [Card](Campaign%20Cast/Elara%20Fenwick.md) |
| Darian Cole | `theia.people.darian` | Millhaven | 5724, 8521 | Give: Q002, Q033; return: Q002, Q033 | Q001, Q002, Q033 | [Card](Campaign%20Cast/Darian%20Cole.md) |
| Sister Anwen | `theia.people.anwen` | Millhaven | 5738, 8492 | Give: Q003, Q008; return: Q003, Q008 | Q001, Q003, Q008 | [Card](Campaign%20Cast/Sister%20Anwen.md) |
| Brenna Holt | `theia.covenant.brenna` | Millhaven | 5759, 8512 | Give: Q004, Q011, Q016, Q034; return: Q004, Q011, Q016, Q034 | Q001, Q004, Q034 | [Card](Campaign%20Cast/Brenna%20Holt.md) |
| Late field hand | `theia.people.worker` | Millhaven | 5691, 8536 | Supporting only | Q002 | Supporting/role record |
| Healing house porter | `theia.people.porter` | Millhaven | 5714, 8508 | Supporting only | Q003, Q008 | Supporting/role record |
| Caravan outrider | `theia.people.survivor` | Millhaven | 5687, 8516 | Supporting only | Q004, Q007 | Supporting/role record |
| Martin Hale | `theia.people.martin` | Millhaven | 5709, 8615 | Supporting only | Q005 | [Card](Campaign%20Cast/Martin%20Hale.md) |
| Tomas Greymere | `theia.people.tomas` | Millhaven | 5724, 8554 | Give: Q006; return: Q006 | Q006, Q032 | [Card](Campaign%20Cast/Tomas%20Greymere.md) |
| Heddan Pike | `theia.people.heddan` | Millhaven | 5758, 8495 | Give: Q007, Q010; return: Q007, Q010 | Q007, Q010 | [Card](Campaign%20Cast/Heddan%20Pike.md) |
| Villager | `theia.dev.villager` | Millhaven | 5788, 8561 | Supporting only | Q008 | Supporting/role record |
| Millhaven miller | `theia.people.miller` | Millhaven | 5791, 8567 | Supporting only | Q008, Q032 | Supporting/role record |
| Freight scout | `theia.people.rusk-scout` | Millhaven | 5658, 8308 | Supporting only | Q009 | Supporting/role record |
| Caravan factor | `theia.people.courier` | Millhaven | 5756, 8513 | Supporting only | Q011, Q034 | Supporting/role record |
| Nera Holt | `theia.covenant.nera` | Stoneford / Greyfall | 7926, 9568 | Supporting only | Q011, Q012, Q016 | Supporting/role record |
| Rowan Beck | `theia.covenant.correspondent` | Stoneford / Greyfall | 7953, 9545 | Give: Q012; return: Q012 | Q012 | [Card](Campaign%20Cast/Rowan%20Beck.md) |
| Perrin Vale | `theia.covenant.perrin` | Stoneford / Greyfall | 7914, 9540 | Supporting only | Q012, Q013 | Supporting/role record |
| Evin Reed | `theia.covenant.evin` | Stoneford / Greyfall | 7863, 9562 | Supporting only | Q012, Q017 | Supporting/role record |
| Joss Arden | `theia.covenant.joss` | Stoneford / Greyfall | 8022, 9604 | Give: Q014; return: Q014 | Q014 | [Card](Campaign%20Cast/Joss%20Arden.md) |
| Greyfall shift leader | `theia.people.miner` | Stoneford / Greyfall | 8052, 9613 | Supporting only | Q014 | Supporting/role record |
| Agnes Holt | `theia.people.agnes` | Stoneford / Greyfall | 7933, 9542 | Give: Q015; return: Q015 | Q015 | [Card](Campaign%20Cast/Agnes%20Holt.md) |
| Stoneford miller | `theia.people.milling-agent` | Stoneford / Greyfall | 7866, 9551 | Supporting only | Q015 | Supporting/role record |
| Oda Flint | `theia.covenant.oda` | Stoneford / Greyfall | 7937, 9542 | Supporting only | Q015 | Supporting/role record |
| Mara Thorne | `theia.people.mara` | Valecrown | 10329, 9772 | Give: Q018, Q022, Q025, Q027, Q029, Q030; return: Q018, Q022, Q025, Q027, Q029, Q030 | Q018, Q021, Q022, Q025, Q027, Q028, Q029, Q030 | [Card](Campaign%20Cast/Mara%20Thorne.md) |
| Archive examiner | `theia.covenant.city-talia` | Valecrown | 10430, 9650 | Supporting only | Q018, Q029 | Supporting/role record |
| Ration clerk | `theia.covenant.city-peter` | Valecrown | 10305, 9863 | Supporting only | Q018, Q027 | Supporting/role record |
| Lysa Marden | `theia.covenant.lysa` | Valecrown | 10335, 9766 | Give: Q019, Q023; return: Q019, Q023 | Q019, Q022, Q023 | [Card](Campaign%20Cast/Lysa%20Marden.md) |
| Copyist | `theia.covenant.city-basil` | Valecrown | 10393.5, 9640 | Supporting only | Q019, Q023, Q029 | Supporting/role record |
| King Aldren Vaelmont | `theia.people.aldren` | Valecrown | 10335, 9832 | Give: Q020, Q028, Q031; return: Q020, Q028 | Q020, Q028, Q031 | [Card](Campaign%20Cast/King%20Aldren%20Vaelmont.md) |
| Court usher | `theia.covenant.city-dane` | Valecrown | 10270, 9632 | Supporting only | Q020, Q025, Q028, Q029 | Supporting/role record |
| Cassian - Royal office | `theia.people.cassian` | Valecrown | 10329, 9829 | Supporting only | Q020 | Supporting/role record |
| Garrick Ashford | `theia.people.garrick` | Valecrown | 10440, 9713 | Give: Q021, Q026; return: Q021, Q026 | Q021, Q026 | [Card](Campaign%20Cast/Garrick%20Ashford.md) |
| Drill leader | `theia.covenant.city-kelda` | Valecrown | 10445, 9712 | Supporting only | Q021 | Supporting/role record |
| Warrant clerk | `theia.covenant.city-elsin` | Valecrown | 10302, 9660 | Supporting only | Q021, Q022 | Supporting/role record |
| Petition witness | `theia.people.witness` | Valecrown | 10273, 9633 | Supporting only | Q022, Q025 | Supporting/role record |
| Edwin Shaw | `theia.people.edwin` | Valecrown | 10308, 9865 | Give: Q024; return: Q024 | Q024 | [Card](Campaign%20Cast/Edwin%20Shaw.md) |
| Mess clerk | `theia.covenant.city-alwin` | Valecrown | 10434, 9807 | Supporting only | Q024 | Supporting/role record |
| Night baker | `theia.covenant.netta` | Valecrown | 10555, 9486 | Supporting only | Q024 | Supporting/role record |
| Dispatch runner | `theia.people.intermediary` | Valecrown | 10219, 9752 | Supporting only | Q027 | Supporting/role record |
| Royal marshal | `theia.people.gaoler` | Valecrown | 10335, 9608 | Supporting only | Q030 | Supporting/role record |
| Amabel Cross | `theia.people.amabel` | Tidehold | 12922, 8518 | Give: —; return: Q035 | Q035 | [Card](Campaign%20Cast/Amabel%20Cross.md) |
| Corven Vaelmont | `theia.people.corven` | Tidehold | 12936, 8503 | Give: Q036; return: Q036 | Q036 | [Card](Campaign%20Cast/Corven%20Vaelmont.md) |
| Covenant delegates | `theia.people.delegates` | Tidehold | 12956, 8518 | Supporting only | Q036 | Supporting/role record |

## Quest journal endpoints

| Ref | Offer | Turn-in |
|---|---|---|
| Q001 | Elara Fenwick | Elara Fenwick |
| Q002 | Darian Cole | Darian Cole |
| Q003 | Sister Anwen | Sister Anwen |
| Q004 | Brenna Holt | Brenna Holt |
| Q005 | Elara Fenwick | Elara Fenwick |
| Q006 | Tomas Greymere | Tomas Greymere |
| Q007 | Heddan Pike | Heddan Pike |
| Q008 | Sister Anwen | Sister Anwen |
| Q009 | Elara Fenwick | Elara Fenwick |
| Q010 | Heddan Pike | Heddan Pike |
| Q011 | Brenna Holt | Brenna Holt |
| Q012 | Rowan Beck | Rowan Beck |
| Q013 | Elara Fenwick | Elara Fenwick |
| Q014 | Joss Arden | Joss Arden |
| Q015 | Agnes Holt | Agnes Holt |
| Q016 | Brenna Holt | Brenna Holt |
| Q017 | Elara Fenwick | Elara Fenwick |
| Q018 | Mara Thorne | Mara Thorne |
| Q019 | Lysa Marden | Lysa Marden |
| Q020 | King Aldren Vaelmont | King Aldren Vaelmont |
| Q021 | Garrick Ashford | Garrick Ashford |
| Q022 | Mara Thorne | Mara Thorne |
| Q023 | Lysa Marden | Lysa Marden |
| Q024 | Edwin Shaw | Edwin Shaw |
| Q025 | Mara Thorne | Mara Thorne |
| Q026 | Garrick Ashford | Garrick Ashford |
| Q027 | Mara Thorne | Mara Thorne |
| Q028 | King Aldren Vaelmont | King Aldren Vaelmont |
| Q029 | Mara Thorne | Mara Thorne |
| Q030 | Mara Thorne | Mara Thorne |
| Q031 | King Aldren Vaelmont | Elara Fenwick |
| Q032 | Elara Fenwick | Elara Fenwick |
| Q033 | Darian Cole | Darian Cole |
| Q034 | Brenna Holt | Brenna Holt |
| Q035 | Elara Fenwick | Amabel Cross |
| Q036 | Corven Vaelmont | Corven Vaelmont |

## Review boundaries and next actions

- Preserve similarly named but distinct NPCs: Rowan field hand vs Rowan Beck; Mara merchant vs investigator; Alden vs Aldren; Edwin resident vs quartermaster; Martin vs Bram; Agnes, Brenna and Nera Holt without inferred kinship; local porter Lysa vs archive clerk. Supporting aliases may be role labels, not names or family relationships. No exhaustive cross-faction name collision certification or biography approval inferred.
- Native acceptance still needs to check that the player sees the correct contact and conversation at each quest state, especially recurring contacts and the Tidehold handoff, with no blocker on the critical path. Q030 adaptation and source binding limitations from the prior review remain.
- Recommend recording "Alpha NPC roles cross-checked against runtime placements" as provisional evidence (source crosswalk + R16 accessibility qualification). Profile documentation coverage rises to 15/15; "Required Alpha contact profiles confirmed individually" remains pending creator ratification of the existing working identity cards and scope, not an assertion that every personality or appearance is final. The final all-required NPC interaction check remains pending. Do not silently mark any gate accepted.

## Approved Q021 endpoint supersession — 18 December 2026

The source snapshot above retains Garrick → Garrick as the observed journal binding. The creator subsequently locked **Garrick Ashford → Mara Thorne** for Q021. The current story manifest and Human NPC register now record the approved target; Mara is the receiving contact and next Q022 giver. Both already exist in the 43 source contacts, so no new actor, placement or contact-count change is required. The observed runtime source remains unchanged until the consolidated implementation pass; verify actual journal turn-in and Q022 availability then.
