# Create: Skyweave

A Minecraft modpack about sky islands, airships, and Create engineering.

Explore floating islands, build production machinery, and move cargo by airship. Create Aeronautics, Sable, and Sky Archipelago provide the flight and island systems. Survival progression and ship interactions are under playtest; the pack does not simulate a civilization or economy.

## Install and play

| Requirement | What to use |
| --- | --- |
| Minecraft | 1.21.1 |
| Loader | The NeoForge version supplied by the chosen pack release |
| Java | 21 |
| Memory | The default game heap can use 12 GiB; leave additional memory for the operating system, graphics, and other applications |

1. Download a [published release](https://github.com/inherent-design/create-skyweave/releases).
2. Import the `-prism-references.zip` into Prism Launcher, or the `.mrpack` into a compatible launcher.
3. Select Java 21 and launch. First preparation downloads and verifies the required files, so keep the complete imported launcher layout and allow network access.
4. Create a **Skyweave Islands** world, or join a server running the same pack release.

Use the matching [server distribution](docs/server.md) to host multiplayer. A global empack installation is unnecessary for an exported reference distribution. [Client installation](docs/getting-started.md) covers launch requirements, setup failures, existing worlds, and safe updates.

Source documentation can describe work beyond a published release. The downloaded release’s notes and checksums identify its content; reading Main or building from source does not update an installed instance.

<a id="find-a-guide"></a>

## Explore, build, and configure

New island worlds leave space for flight and construction. Resources and selected structures follow the island’s terrain rather than one universal mining level. Plan outward journeys, return routes, and cargo as well as your first machine. Existing worlds are preserved; changing a preset or saving a config does not convert them.

Open **Options → Controls → Key Binds** to find or change controls. Open **Mods → Skyweave: Compatibility Patches → Config** for grouped integration settings. Editing changes a draft; saving writes it, while some changes also need a reload, world reopen, or restart. Player-owned seeded preferences survive ordinary updates.

| I want to… | Start here |
| --- | --- |
| Learn travel, combat, and equipment controls | [Movement and combat](docs/movement-combat.md) |
| Sort, transfer, or refill inventory | [Inventory controls](docs/inventory.md) |
| Follow quests and collect rewards | [Quests and journal](docs/journal.md) |
| Harvest ingredients or use the cookbook | [Harvesting and cooking](docs/cooking.md) |
| Assemble tackle and track catches | [Fishing](docs/fishing.md) |
| Use flight machinery | [Propulsion](docs/propulsion.md) |
| Choose shaders or troubleshoot distant terrain | [Graphics](docs/graphics.md) |
| Record, edit, or export footage | [Filming](docs/filming.md) |
| Host a server or use operator discovery tools | [Server guide](docs/server.md) and [operator tools](docs/operator-tools.md) |

[Included content](docs/MODLIST.md) records the source selection. The [documentation home](docs/README.md) links all player guides. Shaders are optional; use the supported choices and setup in the graphics guide.

## Updates, recovery, and help

Back up worlds and local state, stop the client or server, then follow the target release’s update instructions. Keep matching client/server content and avoid leaving replaced JARs alongside their successors. Ordinary updates do not require regenerating a world or deleting DH caches. [Client updates](docs/getting-started.md#existing-installations) and [server updates](docs/server.md#updates) explain file ownership and recovery.

On death, right-click your own YiGD grave to recover its contents. Authored defaults retain void graves and prefer the last grounded position; supported graves on Sable decks can move with the ship. If recovery remains pending, ask the operator. Existing installations retain their seeded settings until deliberately updated. [Death and recovery](docs/getting-started.md#death-and-recovery) explains the limits and equipped backpack behavior.

[Report a problem](https://github.com/inherent-design/create-skyweave/issues) with the installed pack version, Java and operating system, failed action, changed mods/settings/shaders, and relevant logs. Remove credentials and private data before sharing. [Release notes](docs/RELEASE_NOTES.md) and the [changelog](CHANGELOG.md) retain version-specific changes.

## Credits and license

Create: Skyweave is an inherent.design project by its contributors, including **mannie.exe** and **TimdoesLive**. Original project work uses [Apache-2.0](LICENSE). Third-party mods, shaders, artwork, and adaptations retain their own terms and credits in [NOTICE](NOTICE) and their source-specific notices. Personal worlds, accounts, and server lists are excluded from pack distributions.

<a id="build-or-author-the-pack"></a>

## Develop or contribute

Use the [contribution guide](CONTRIBUTING.md) and [developer index](docs/developers/README.md) for source builds, integration maintenance, testing, and publishing. The [Atlas](web/README.md) is the local recipe, progression, and resource-authoring application. These tools are separate from installing and playing a published pack.
