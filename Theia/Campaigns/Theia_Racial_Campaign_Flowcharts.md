# Theia — racial campaign flowcharts (levels 1–80)

Derived route reference · 16 December 2026. Each alliance receives its own chart; green stages are equivalent shared narrative chapters, not necessarily the same physical route. Blue/orange nodes show alliance investigations and capital chains; purple shows Covenant's second coastal expedition; cream shows own-homeland briefings and gold the level-80 homecoming. Dotted edges indicate optional content. Quest identifiers are editorial references, not runtime IDs. Arrows show main-story sequence rather than every optional quest or travel connection.

Editable source: [Covenant Mermaid](Theia_Covenant_1-80.mmd) · [Dominion Mermaid](Theia_Dominion_1-80.mmd).

## Covenant

```mermaid
%% Theia story route index · 16 December 2026
%% Main narrative flow; chapter ranges are planning bands, not hard gates.
%% Mermaid source: paste into Mermaid Live Editor or place in a Markdown mermaid block.
flowchart TB
  subgraph homeland["LEVELS 1–20 · COVENANT HOMELANDS"]
    r0["Human"]:::race
    r00["1–5 · Millhaven"]:::homeland
    r01["5–10 · Stoneford"]:::homeland
    r02["10–20 · Valecrown"]:::homeland
    r0 --> r00 --> r01 --> r02
    r1["Dwarves"]:::race
    r10["1–7 · Orndal"]:::homeland
    r11["8–14 · Karvek"]:::homeland
    r12["15–20 · Kar Durn"]:::homeland
    r1 --> r10 --> r11 --> r12
    r2["Aelari"]:::race
    r20["1–6 · Boughstead"]:::homeland
    r21["7–13 · Ridgewatch"]:::homeland
    r22["14–20 · Sylvaren"]:::homeland
    r2 --> r20 --> r21 --> r22
    r3["Korrath"]:::race
    r30["1–6 · First Highlands"]:::homeland
    r31["6–12 · Wardstone Uplands"]:::homeland
    r32["12–20 · Drom Kar / Chronicle Basin"]:::homeland
    r3 --> r30 --> r31 --> r32
  end
  opening["20–25 · Tidehold → Northwatch<br/>Q035–047 · The Enemy Shore<br/>Minor Resonator shutdown and authenticated report"]:::faction
  r02 --> opening
  r12 --> opening
  r22 --> opening
  r32 --> opening
  subgraph investigations["25–31 · COVENANT CAPITAL ROUTES (Human spans 25–35)"]
    v0["Human"]:::race
    v0c0["25–30 · Kar Durn<br/>Q049–053"]:::capital
    v0 --> v0c0
    v0c1["25–30 · Sylvaren<br/>Q054–058"]:::capital
    v0c0 --> v0c1
    v0c2["25–30 · Second coastal expedition<br/>Q059–062"]:::expedition
    v0c1 --> v0c2
    v0c3["30–35 · Drom Kar<br/>Q063–065"]:::capital
    v0c2 --> v0c3
    v1["Dwarves"]:::race
    v1own["Kar Durn · engineering briefing<br/>DW-H"]:::briefing
    v1 --> v1own
    v1c0["Sylvaren<br/>Q054–058"]:::capital
    v1own --> v1c0
    v1c1["Second coastal expedition<br/>Q059–062"]:::expedition
    v1c0 --> v1c1
    v1c2["Valecrown<br/>VC01–06"]:::capital
    v1c1 --> v1c2
    v1c3["Drom Kar<br/>Q063–065"]:::capital
    v1c2 --> v1c3
    v2["Aelari"]:::race
    v2own["Sylvaren · ward briefing<br/>AE-H"]:::briefing
    v2 --> v2own
    v2c0["Kar Durn<br/>Q049–053"]:::capital
    v2own --> v2c0
    v2c1["Valecrown<br/>VC01–06"]:::capital
    v2c0 --> v2c1
    v2c2["Second coastal expedition<br/>Q059–062"]:::expedition
    v2c1 --> v2c2
    v2c3["Drom Kar<br/>Q063–065"]:::capital
    v2c2 --> v2c3
    v3["Korrath"]:::race
    v3own["Drom Kar · ancestral briefing<br/>KO-H"]:::briefing
    v3 --> v3own
    v3c0["Valecrown<br/>VC01–06"]:::capital
    v3own --> v3c0
    v3c1["Kar Durn<br/>Q049–053"]:::capital
    v3c0 --> v3c1
    v3c2["Sylvaren<br/>Q054–058"]:::capital
    v3c1 --> v3c2
    v3c3["Second coastal expedition<br/>Q059–062"]:::expedition
    v3c2 --> v3c3
  end
  opening -->|Human| v0
  opening -->|Dwarves| v1
  opening -->|Aelari| v2
  opening -->|Korrath| v3
  optional["20–25 · Human optional<br/>Q048 · Millhaven homecoming"]:::optional
  opening -.-> optional
  optional -.-> v0
  converge["Convergence · all 3 foreign capital chains<br/>Both coastal operations + authenticated evidence"]:::faction
  v0c3 --> converge
  v1c3 --> converge
  v2c3 --> converge
  v3c3 --> converge
  subgraph pre["BEFORE LEVEL 40 · GUARDIANS / KEL’VARI"]
    guardian["30–35 Human / 31–35 others<br/>Q066–079 · The First Inversion<br/>Guardian revelation · Regional Anchor · Oma’vira defeated<br/>Major Anchor inversion · destroyed Passage evidence"]:::shared
    gate["35–40 · The Gate They Kept · Q080–091<br/>Restricted Guardian Passage · independent Kel’vari consent<br/>Lantern Redoubt · Sixth Scholar lead"]:::shared
    guardian --> gate
  end
  converge --> guardian
  subgraph worldwide["LEVELS 40–80 · GLOBAL CAMPAIGN"]
    g0["40–45 · The Sixth Scholar<br/>Q092–103 · Oth’irun and archives · Father revealed as Oth’varen"]:::shared
    g1["45–50 · The Hand Behind the War<br/>Q104–118 · Valecrown records · contested Delegation site · hostile Dominion archive<br/>Covenant report · Su’vareth defeated"]:::shared
    g0 --> g1
    g2["50–55 · The Warden’s Approaches<br/>Q119–128 · Faction Anchor sites · original Veil tear"]:::shared
    g1 --> g2
    g3["55–60 · The Warden’s Network<br/>Q129–136 · Anchor relays, Lantern Redoubt · one branch stopped"]:::shared
    g2 --> g3
    g4["60–65 · The First Voice<br/>Q137–146 · Kel’vari archives · Nhal named · Vaer’uun defeated"]:::shared
    g3 --> g4
    g5["65–70 · The Truth of the Binding<br/>Q147–157 · Veilbreaker complex · Veil destroyed, Binding dissolves, Seven freed"]:::shared
    g4 --> g5
    g6["70–75 · The Manifestations<br/>Q158–166 · Receding Shroud, Major Anchor · coordinated inversion planned"]:::shared
    g5 --> g6
    g7["75–80 · Before the Alignment<br/>Q167–174 · Distributed Anchors · consents, teams and final preparations"]:::shared
    g6 --> g7
    g8["80 · The Shattering of Nhal<br/>Q175–183 · Thes’var defeated · Oth’varen dies after alignment · Nhal’s identity shattered · Kel’vari + Covenant reports"]:::shared
    g7 --> g8
  end
  gate --> g0
  subgraph epilogue["LEVEL 80 · Q184 THE ROAD HOME — ONE QUEST, FOUR VARIANTS"]
    h0["Human<br/>Millhaven · Elara"]:::home
    h1["Dwarves<br/>Orndal · Torven"]:::home
    h2["Aelari<br/>Boughstead · Talan"]:::home
    h3["Korrath<br/>First Highlands · Urodan"]:::home
  end
  g8 -->|Human| h0
  g8 -->|Dwarves| h1
  g8 -->|Aelari| h2
  g8 -->|Korrath| h3
  classDef race fill:#253449,stroke:#253449,color:#ffffff,stroke-width:1.5px
  classDef homeland fill:#edf2f7,stroke:#8495a9,color:#182635
  classDef faction fill:#dbeafe,stroke:#2563eb,color:#172033,stroke-width:2px
  classDef capital fill:#eaf4ff,stroke:#4183c4,color:#172033
  classDef briefing fill:#f7f3e4,stroke:#92834c,color:#2d2b20
  classDef expedition fill:#f0e7fa,stroke:#8b5ab5,color:#342145
  classDef shared fill:#e0f2e9,stroke:#27815c,color:#173a2a,stroke-width:1.5px
  classDef home fill:#f7f0d9,stroke:#a78028,color:#38311d
  classDef optional fill:#ffffff,stroke:#8a8a8a,stroke-dasharray:4 3,color:#3c3c3c
```

Human Q048 is optional. The original Human chapter bands remain unchanged; other Covenant races target 25–31 for the foreign capital/coastal investigation and 31–35 for Q066–079. Shared transition levels (for example 6 and 12 for Korrath) are intentional. Tidehold is the Covenant shared opening hub, while Valecrown is the Human racial capital.

## Dominion

```mermaid
%% Theia story route index · 16 December 2026
%% Main narrative flow; chapter ranges are planning bands, not hard gates.
%% Mermaid source: paste into Mermaid Live Editor or place in a Markdown mermaid block.
flowchart TB
  subgraph homeland["LEVELS 1–20 · DOMINION HOMELANDS"]
    r0["Orcs"]:::race
    r00["1–7 · Drumak"]:::homeland
    r01["8–14 · Broggan"]:::homeland
    r02["15–20 · Skarn"]:::homeland
    r0 --> r00 --> r01 --> r02
    r1["Vaelari"]:::race
    r10["1–7 · Veltharis"]:::homeland
    r11["8–14 · Thalveris"]:::homeland
    r12["15–20 · Lorinthal"]:::homeland
    r1 --> r10 --> r11 --> r12
    r2["Vorrath"]:::race
    r20["1–7 · Vorak Coast"]:::homeland
    r21["8–14 · Tharok Reach"]:::homeland
    r22["15–20 · Rath Kavor"]:::homeland
    r2 --> r20 --> r21 --> r22
    r3["Halflings"]:::race
    r30["1–7 · Rivermeet Vale"]:::homeland
    r31["8–14 · Deepway Warrens"]:::homeland
    r32["15–20 · Brightwater Conflux"]:::homeland
    r3 --> r30 --> r31 --> r32
  end
  opening["20–25 · High City summons + single briefing<br/>DO-M01–08 · Own evidence + convoy → outpost<br/>Minor Resonator shutdown and authenticated report"]:::faction
  r02 --> opening
  r12 --> opening
  r22 --> opening
  r32 --> opening
  subgraph investigations["APPROX. 25–31 · DOMINION CAPITAL ROUTES (working order)"]
    v0["Orcs · working route"]:::race
    v0own["High City · Orc military evidence<br/>Own evidence"]:::briefing
    v0 --> v0own
    v0c0["Lorinthal<br/>DL-M01–08"]:::capital
    v0own --> v0c0
    v0c1["Rath Kavor<br/>DR-M01–08"]:::capital
    v0c0 --> v0c1
    v0c2["Brightwater Conflux<br/>DB-M01–08"]:::capital
    v0c1 --> v0c2
    v1["Vaelari · working route"]:::race
    v1own["High City · Vaelari research evidence<br/>Own evidence"]:::briefing
    v1 --> v1own
    v1c0["Rath Kavor<br/>DR-M01–08"]:::capital
    v1own --> v1c0
    v1c1["Brightwater Conflux<br/>DB-M01–08"]:::capital
    v1c0 --> v1c1
    v1c2["Urgath<br/>DU-M01–08"]:::capital
    v1c1 --> v1c2
    v2["Vorrath · working route"]:::race
    v2own["High City · Vorrath ancestral evidence<br/>Own evidence"]:::briefing
    v2 --> v2own
    v2c0["Brightwater Conflux<br/>DB-M01–08"]:::capital
    v2own --> v2c0
    v2c1["Urgath<br/>DU-M01–08"]:::capital
    v2c0 --> v2c1
    v2c2["Lorinthal<br/>DL-M01–08"]:::capital
    v2c1 --> v2c2
    v3["Halflings · working route"]:::race
    v3own["High City · Halfling commercial evidence<br/>Own evidence"]:::briefing
    v3 --> v3own
    v3c0["Urgath<br/>DU-M01–08"]:::capital
    v3own --> v3c0
    v3c1["Lorinthal<br/>DL-M01–08"]:::capital
    v3c0 --> v3c1
    v3c2["Rath Kavor<br/>DR-M01–08"]:::capital
    v3c1 --> v3c2
  end
  opening -->|Orcs| v0
  opening -->|Vaelari| v1
  opening -->|Vorrath| v2
  opening -->|Halflings| v3
  converge["High City return · four authenticated evidence sets<br/>DC-M01–05 · Network investigation → Father<br/>Convergence pacing and access open"]:::faction
  v0c2 --> converge
  v1c2 --> converge
  v2c2 --> converge
  v3c2 --> converge
  subgraph pre["BEFORE LEVEL 40 · GUARDIANS / KEL’VARI"]
    guardian["Before 35 · working convergence pacing<br/>Q066–079 · The First Inversion<br/>Guardian revelation · Regional Anchor · Oma’vira defeated<br/>Major Anchor inversion · destroyed Passage evidence"]:::shared
    gate["35–40 · The Gate They Kept · Q080–091<br/>Vorrath coast Guardian Passage · independent Kel’vari consent<br/>Lantern Redoubt · Sixth Scholar lead"]:::shared
    guardian --> gate
  end
  converge --> guardian
  subgraph worldwide["LEVELS 40–80 · GLOBAL CAMPAIGN"]
    g0["40–45 · The Sixth Scholar<br/>Q092–103 · Oth’irun and archives · Father revealed as Oth’varen"]:::shared
    g1["45–50 · The Hand Behind the War<br/>Q104–118 · Clandestine Edric evidence · compromised Dominion archive<br/>Draven Korr report · Su’vareth defeated"]:::shared
    g0 --> g1
    g2["50–55 · The Warden’s Approaches<br/>Q119–128 · Faction Anchor sites · original Veil tear"]:::shared
    g1 --> g2
    g3["55–60 · The Warden’s Network<br/>Q129–136 · Anchor relays, Lantern Redoubt · one branch stopped"]:::shared
    g2 --> g3
    g4["60–65 · The First Voice<br/>Q137–146 · Kel’vari archives · Nhal named · Vaer’uun defeated"]:::shared
    g3 --> g4
    g5["65–70 · The Truth of the Binding<br/>Q147–157 · Veilbreaker complex · Veil destroyed, Binding dissolves, Seven freed"]:::shared
    g4 --> g5
    g6["70–75 · The Manifestations<br/>Q158–166 · Receding Shroud, Major Anchor · coordinated inversion planned"]:::shared
    g5 --> g6
    g7["75–80 · Before the Alignment<br/>Q167–174 · Distributed Anchors · consents, teams and final preparations"]:::shared
    g6 --> g7
    g8["80 · The Shattering of Nhal<br/>Q175–183 · Thes’var defeated · Oth’varen dies after alignment · Nhal’s identity shattered · Kel’vari + Dominion reports"]:::shared
    g7 --> g8
  end
  gate --> g0
  subgraph epilogue["LEVEL 80 · Q184 THE ROAD HOME — ONE QUEST, FOUR VARIANTS"]
    h0["Orcs<br/>Goruk, Drumak · Drogun"]:::home
    h1["Vaelari<br/>Selvaris, Veltharis · Letharis"]:::home
    h2["Vorrath<br/>Vornak, Vorak Coast · Uratha"]:::home
    h3["Halflings<br/>Willowford, Rivermeet Vale · Tovin (Pippa optional)"]:::home
  end
  g8 -->|Orcs| h0
  g8 -->|Vaelari| h1
  g8 -->|Vorrath| h2
  g8 -->|Halflings| h3
  classDef race fill:#253449,stroke:#253449,color:#ffffff,stroke-width:1.5px
  classDef homeland fill:#edf2f7,stroke:#8495a9,color:#182635
  classDef faction fill:#fce4d4,stroke:#b45309,color:#172033,stroke-width:2px
  classDef capital fill:#fff1e7,stroke:#c26930,color:#172033
  classDef briefing fill:#f7f3e4,stroke:#92834c,color:#2d2b20
  classDef expedition fill:#f0e7fa,stroke:#8b5ab5,color:#342145
  classDef shared fill:#e0f2e9,stroke:#27815c,color:#173a2a,stroke-width:1.5px
  classDef home fill:#f7f0d9,stroke:#a78028,color:#38311d
  classDef optional fill:#ffffff,stroke:#8a8a8a,stroke-dasharray:4 3,color:#3c3c3c
```

The High City opening, three distinct foreign visits per race, own evidence certified at the initial High City audience (no homeland detour), four evidence types and return to High City for DC-M01–05 are approved. The capital order remains working; the creator-approved pacing direction targets completion around level 31, with exact convergence timing and XP subject to validation. Retain all approved quest concepts. Father is one canonical character with two homeland placements. The High City's exact name/location and physical access beyond Father are not assumed. Dominion uses faction-accessible locations and contacts in the shared chapters, including the locked Q106/Q108 alternatives. The exact later-stage substitutions remain working authoring. No friendly access to hostile faction rulers is implied.

## Shared campaign contract

- Every race completes its own homeland campaign, faction opening, three other racial capital inquiries and equivalent authenticated evidence prerequisites (not a repeat of its own starter campaign).
- Major events and revelations occur once canonically; faction-specific contacts and permissions may differ. Q066–091 shared content follows the distinct faction convergence. Q092–183 is the global campaign with faction-specific access and dialogue variants; Q184 is one shared quest with eight homeland variants after both Q183 reports.
- Optional quests are not main-story gates; regional content supplies levelling opportunities. Exact quest XP, travel and implementation remain open. The level-80 finale requires cap.
- At Q156 the Veil is destroyed; the Binding immediately dissolves, the Seven are freed and the Shroud begins dissipating. At Q181 Oth’varen physically dies after alignment holds, then coordinated inversion shatters Nhal’s coherent identity; essence persists, the Seven survive, and the war continues.

## Sources (Theia-Story, main)

- [Racial homeland overview](../../RACIAL_1_20_OVERVIEW.md)
- [Covenant 20–40 framework](Covenant_20_40_Shared_Campaign.md) and [authoring pass](Covenant_20_40_Authoring_Pass.md)
- [Dominion 20–40 framework](Dominion_20_40_Shared_Campaign.md) and [Dominion 40–80 adaptation](Dominion_40_80_Shared_Campaign.md)
- [Canonical quest chapters](Human_1_80_Canonical_Campaign.md)
- [Covenant homecomings](Human_80_Finale_NPC_Dialogue_Scripts.md) and [Dominion homecomings](Dominion_70_80_Finale_NPC_Dialogue_Scripts.md)
- [Creator decisions](../../DECISIONS.md)
