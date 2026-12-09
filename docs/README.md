# Create: Skyweave documentation

Player guides explain installation and operation. Development documents describe pack authoring, compatibility constraints and verification. Historical decisions record what was tested at the time; they do not define current defaults.

## Play or operate a server

| I want to… | Start here |
| --- | --- |
| Install the client, make a world, or update safely | [Client setup](players/getting-started.md) |
| Host, back up, update, or pregenerate a server | [Server maintenance](players/server.md) |
| Find islands/structures or use operator travel | [Operator tools](players/operator-tools.md) |
| Change graphics, shaders, or distant terrain | [Graphics](players/graphics.md) |
| Learn movement, combat, and equipment controls | [Movement and combat](players/movement-combat.md) |
| Sort, transfer, refill, or inspect inventory | [Inventory controls](players/inventory.md) |
| Harvest crops or plan Cookery ingredients | [Harvesting and the cookbook](players/cooking.md) |
| Assemble fishing tackle or track catches | [Fishing](players/fishing.md) |
| Follow quests and claim rewards | [Quests and legacy journal](players/journal.md) |
| Use flight machinery | [Propulsion](players/propulsion.md) |
| Record gameplay, edit cameras, or export footage | [Filming](players/filming.md) |

[Included content](MODLIST.md) identifies source selections. [Release notes](RELEASE_NOTES.md) describe their named release; neither page proves which files an existing installation is running.

## Development and maintenance

The [development index](development/README.md) groups the maintained technical guides by responsibility: builds and compatibility, gameplay and progression, world/building authoring, rendering and filming, and the authoring application.

Start with [new-content triage](development/content-triage.md) for additions, [animation and model compatibility](development/animation-compatibility.md) for visual or interaction changes, and [build and release](development/build.md) for producing artifacts. Player instructions stay in the guides above; source findings and incomplete qualification stay in the owning development guide.

## Source and releases

Current defaults live in `overrides/` and `templates/`. Building source does not update a downloaded release or an installed instance. Release notes describe their named release, even when Main contains later uncommitted work. The manifest, lock, and source diff identify that work; they do not update published assets or an installed instance.

[Archived release notes](releases/) retain version-specific changes and verification. The [changelog](../CHANGELOG.md) records repository history.
