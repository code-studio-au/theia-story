# Migration from theia-mmo

27 November 2026 — repository separation requested by the creator.

Imported 201 Markdown documents and 5 supporting JSON files from
`theia-mmo/docs/story/` at source commit `464d29891f41fcc802dfd8df39e68c552880e890`. Their paths below that
directory are preserved at this repository's root. Zone/location briefs,
NPC/character cards, dialogue, campaign reviews, canon decisions and source
recovery records are included. The JSON files preserve editorial inventories,
dependencies, draft decisions and the original Engine import provenance.

The source is the [theia-mmo story tree at the migration revision](https://github.com/code-studio-au/theia-mmo/tree/464d29891f41fcc802dfd8df39e68c552880e890/docs/story).
[MIGRATION_MANIFEST.json](MIGRATION_MANIFEST.json) records every original path,
destination and source/destination SHA-256. Most files are byte-identical;
changes are limited to cross-repository link destinations, the README and the
new repository-location decision. No narrative or quest data was reconciled.
The original `IMPORT_MANIFEST.json` remains unchanged as historical evidence.

This repository starts with a snapshot import. Earlier commits and retired
documents remain in `theia-mmo` history, and their commit-pinned provenance
links remain intact. Historical references to the old `docs/story/` location
describe that history and are not the current checkout path.

Use sibling checkouts named `theia-story` and `theia-mmo`. Links from story
documents to implementation records point into `../theia-mmo/docs/` (with
appropriate traversal for nested documents). The game's runtime code, content
assets, zone/editor implementation notes and NPC/character system documentation
remain in the MMO repository.

Local Copilot caches, agent skill symlinks and ignored private conversations
were excluded from the initial import. In the subsequent cleanup, the obsolete
MMO story folder, cache and skill links were removed. The two conversation exports
were moved locally to `Theia/copilot/copilot-conversations/` in this checkout;
that directory remains ignored by Git and its contents are not published.

On 27 November 2026, the creator authorized committing and pushing both
repositories. This repository is published as private at
[code-studio-au/theia-story](https://github.com/code-studio-au/theia-story) on
`main`. The MMO migration was initially pushed on `feat/website-character-roster`;
the creator subsequently authorized aligning that migration with MMO `main`.

## 1 December 2026 — Korrath location correction

Four Korrath documents were mistakenly added under `theia-mmo/docs/story/`
after the repository split. At the creator's request, their latest versions at
MMO commit `81837dd820685091c8a46196b8c617184a52bdd4` move to this repository's
root, retaining their filenames and approval classifications:

- [Approved arc](KORRATH_LEVEL_1_20_APPROVED_ARC.md)
- [Zone and NPC roster](KORRATH_LEVEL_1_20_ZONE_NPC_ROSTER.md)
- [Settlements and characters](KORRATH_LEVEL_1_20_SETTLEMENTS_AND_CHARACTERS.md)
- [Geography and layouts](KORRATH_LEVEL_1_20_ZONE_GEOGRAPHY_LAYOUT.md)

[Source snapshot](https://github.com/code-studio-au/theia-mmo/tree/81837dd820685091c8a46196b8c617184a52bdd4/docs/story).
The first three files are byte-identical to that snapshot. The geography draft
only changes its MMO terrain-guide reference into a sibling-repository link.
The original migration manifest remains the immutable 27 November baseline.
The correction removes the four source files from the MMO tree. Prior commits
remain available as provenance.
