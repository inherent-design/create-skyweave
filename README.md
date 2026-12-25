# Create: Skyweave

Explore sky islands, build Create machinery, and carry cargo by airship. Create: Skyweave combines Create Aeronautics, Sable, and Skyweave with tools for construction, cooking, fishing, and travel.

This branch tests [Skyweave Islands revision 81](docs/developers/worldgen.md) and Dynamic Waters 14.1 in **fresh worlds only**. It requires [local build inputs](docs/developers/build.md#local-island-build). Keep worlds made with previous releases in their original installations.

## Play the published pack

| Requirement | Selection |
| --- | --- |
| Minecraft | 1.21.1 |
| Loader | NeoForge, supplied by the chosen pack release |
| Java | 21 |
| Memory | The default game heap can use 12 GiB; allow additional system memory for the operating system, graphics, and other applications |

1. Download a [published release](https://github.com/inherent-design/create-skyweave/releases). Use its notes to check changes and its checksums to verify the download.
2. Import the archive ending in `-prism-references.zip` into Prism Launcher, or import the `.mrpack` into a compatible launcher.
3. Select Java 21 and launch. First preparation downloads and verifies the required files. Keep the imported launcher layout intact and allow network access; no global empack installation is needed.
4. Create a **Skyweave Islands** world, or join a server using the same pack release.

Islands leave space for flight and building, and resources follow their terrain rather than a universal mining level. Plan a return journey and cargo capacity as well as your first machine. Choosing a preset does not convert an existing world.

Use [client setup](docs/getting-started.md) for launcher settings and preparation failures, or the [server guide](docs/server.md) to host multiplayer.

<a id="find-a-guide"></a>

## Find your next task

Open **Options → Controls → Key Binds** to find or change controls. **Mods → Skyweave: Compatibility Patches → Config** opens the grouped integration settings; editing, saving, and applying a setting are separate steps, and each entry explains any reload or restart it needs.

- **Explore and build:** [movement and combat](docs/movement-combat.md), [inventory controls](docs/inventory.md), and [flight machinery](docs/propulsion.md).
- **Gather and progress:** [quests and rewards](docs/journal.md), [harvesting and cooking](docs/cooking.md), and [fishing](docs/fishing.md).
- **Configure and create:** [graphics and distant terrain](docs/graphics.md), [filming](docs/filming.md), and [operator tools](docs/operator-tools.md).

The [documentation home](docs/README.md) links all player guides. [Included content](docs/MODLIST.md) records the source selection; a downloaded release can differ from Main, and neither page identifies what an existing installation is actually running.

## Update or recover

**Upgrading from 0.37.0 or earlier?** Keep a complete backup with the old pack. [0.38.0 removes Ultramarine](docs/RELEASE_NOTES.md#existing-worlds), so opening an existing world can lose blocks and stored items. Start a new world for this version.

Read the target release's instructions, back up local data, and stop the client or server before updating. Keep matching client/server content, preserve worlds and preferences, and use the complete launcher/bootstrap payload with its game files. Follow [client updates](docs/getting-started.md#existing-installations) or [server updates](docs/server.md#updates); ordinary updates do not require world regeneration or deleting DH data.

Right-click your own YiGD grave to recover its contents. Authored defaults retain void graves and prefer the last grounded position, while supported graves on Sable decks can move with the ship. If recovery remains pending, ask the operator; [death and recovery](docs/getting-started.md#death-and-recovery) explains the limits and equipped backpack behavior.

[Report a problem](https://github.com/inherent-design/create-skyweave/issues) with the installed pack version, operating system, Java version, failed action, changed mods/settings/shaders, and relevant logs. Remove credentials and private data before sharing. [Release notes](docs/RELEASE_NOTES.md) and the [changelog](CHANGELOG.md) retain version-specific changes.

## Credits and license

Create: Skyweave is an inherent.design project by its contributors, including **mannie.exe** and **TimdoesLive**. Original project work uses [Apache-2.0](LICENSE); third-party mods, shaders, artwork, and adaptations retain their own terms and credits in [NOTICE](NOTICE) and their source-specific notices. Pack distributions exclude personal worlds, accounts, and server lists.

<a id="build-or-author-the-pack"></a>

## Develop or contribute

Start with [contributing](CONTRIBUTING.md), then choose a task in the [developer index](docs/developers/README.md). Atlas is a separate, optional authoring application; [pack builds and maintenance](docs/developers/build.md) work without it. Source builds and authoring tools are separate from installing and playing a published pack.
