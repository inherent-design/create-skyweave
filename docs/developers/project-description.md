# Create: Skyweave

Explore sky islands, build Create machinery, and carry cargo by airship. Create: Skyweave combines Create Aeronautics, Sable, and Skyweave Islands with tools for construction, cooking, fishing, and travel.

The pack is under playtest. Survival progression, production balance, and ship interactions still need player feedback; the separate Skyweave civilization mod and a simulated economy are not included.

## Explore, build, and bring it home

Large islands have smaller companions and wide gaps between clusters. Resources follow the islands' geological height, so a small island need not contain everything you need.

Build a workshop, prepare transport, and plan the return journey as well as the destination. Cargo space, fuel, machinery, and access to resources all matter when working between islands.

| Activity | What to expect |
| --- | --- |
| Explore the islands | Floating villages, structures, and personal loot in supported Lootr containers |
| Build and transport | Create machinery, airships, construction tools, and storage for your projects |
| Grow and cook | Crop harvesting, Kaleidoscope Cookery, and Cooking: The Book suggestions for wok and stockpot recipes |
| Fish and collect | Hands-On Fishing's rod interaction with Starcatcher and Tide collection content |
| Follow a project | Quest chapters covering equipment and capabilities, with rewards you claim deliberately |
| Adjust the view | Distant Horizons terrain, optional shaders, resource packs, and filming tools |

Use the loaded recipe viewer to check ingredients and quantities. A listed recipe or completed equipment objective does not establish a working production chain or a tested aircraft.

## Requirements

Install a complete pack release and use the same release as your multiplayer server. The distribution supplies the selected mods and loader; you do not need to assemble the mod list yourself.

| Component | Requirement |
| --- | --- |
| Minecraft | 1.21.1 |
| Mod loader | NeoForge, supplied by the chosen pack release |
| Java | 21 |
| Memory | The default game heap can use 12 GiB; allow additional system memory for the operating system, graphics, and other applications |
| First preparation | Network access to download and verify the release's required files |

Running a client and server on the same computer needs room beyond both game heaps. Existing installations retain their local memory settings; [client setup](https://github.com/inherent-design/create-skyweave/blob/main/docs/getting-started.md#memory-requirements) and [server setup](https://github.com/inherent-design/create-skyweave/blob/main/docs/server.md) explain those choices.

## Install and start playing

1. Download a [published release](https://github.com/inherent-design/create-skyweave/releases), read its notes, and verify the download against its checksums.
2. Import the archive ending in `-prism-references.zip` into Prism Launcher, or import the `.mrpack` into a compatible launcher.
3. Select Java 21 and launch. First preparation downloads and verifies the required files; keep the imported launcher layout and preparation commands intact.
4. Create a **Skyweave Islands** world, or join a server using the same pack release.

The reference distribution includes its preparation tools, so no global empack installation is needed. If preparation fails, keep the complete instance and read the first failed action; [troubleshooting](https://github.com/inherent-design/create-skyweave/blob/main/docs/troubleshooting.md) distinguishes download failures, managed-file conflicts, and game crashes.

Choosing the preset does not convert an existing world. Preserve an existing world's generation configuration; ordinary pack updates do not require regenerating terrain or deleting distant-terrain data.

## Find controls and settings

Open **Options → Controls → Key Binds** to find or change controls. Existing installations keep their saved bindings, so a changed pack default does not automatically replace your choices.

Open **Mods → Skyweave: Compatibility Patches → Config** for grouped integration settings. Editing changes a draft, saving writes it, and each setting explains any reload or restart needed to apply it.

Shaders are optional and start disabled. The pack prepares its supported shader combinations for selection in Iris; [graphics settings](https://github.com/inherent-design/create-skyweave/blob/main/docs/graphics.md) explains the choices, distant terrain, and hardware limits.

## Choose your next task

The [player guide](https://github.com/inherent-design/create-skyweave/blob/main/docs/README.md) groups setup and gameplay instructions. Start with the activity you want to try:

- [Movement and combat](https://github.com/inherent-design/create-skyweave/blob/main/docs/movement-combat.md), [inventory controls](https://github.com/inherent-design/create-skyweave/blob/main/docs/inventory.md), and [flight machinery](https://github.com/inherent-design/create-skyweave/blob/main/docs/propulsion.md)
- [Harvesting and cooking](https://github.com/inherent-design/create-skyweave/blob/main/docs/cooking.md), [fishing](https://github.com/inherent-design/create-skyweave/blob/main/docs/fishing.md), and [quests and rewards](https://github.com/inherent-design/create-skyweave/blob/main/docs/journal.md)
- [Graphics](https://github.com/inherent-design/create-skyweave/blob/main/docs/graphics.md), [filming](https://github.com/inherent-design/create-skyweave/blob/main/docs/filming.md), and [operator tools](https://github.com/inherent-design/create-skyweave/blob/main/docs/operator-tools.md)

The [included-content list](https://github.com/inherent-design/create-skyweave/blob/main/docs/MODLIST.md) records the current source selection. Main can contain later development work; your downloaded release's notes describe what it ships.

## Host, update, or recover

Use the [server guide](https://github.com/inherent-design/create-skyweave/blob/main/docs/server.md) to host multiplayer. Before an update, read the target release's instructions, back up local data, and stop the client or server before replacing files.

Keep worlds, player settings, and the complete launcher/bootstrap layout. A managed-file conflict asks you to reconcile a local edit; inspect the difference rather than deleting the file or bypassing preparation.

Right-click your own YiGD grave to recover its contents. The authored defaults retain void graves and prefer the last grounded position; supported graves on Sable decks can move with the ship. [Death and recovery](https://github.com/inherent-design/create-skyweave/blob/main/docs/getting-started.md#death-and-recovery) explains equipped backpacks, blocked placement, and when to ask the operator.

## Feedback and contributions

Report bugs and feature requests through [GitHub issues](https://github.com/inherent-design/create-skyweave/issues). Include the installed pack version, operating system, Java version, failed action, relevant logs, and any changed mods, settings, or shaders; remove credentials and private data before sharing.

If you want to build or change the pack, start with [Contributing](https://github.com/inherent-design/create-skyweave/blob/main/CONTRIBUTING.md) and the [developer index](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/README.md). The [Atlas](https://github.com/inherent-design/create-skyweave/blob/main/atlas-extraction.md) is the local recipe, progression, and resource-authoring application.

The following references cover maintenance and delivery:

- [Building](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/build.md) and [pack authoring](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/authoring.md) for source preparation and maintained inputs
- [Dependency and patch maintenance](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/patches.md) and [new-content triage](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/content-triage.md) for proposed additions and compatibility work
- [Verification](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/verification.md) for executed checks and remaining limits
- [Installation maintenance](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/installations.md) and [release preparation](https://github.com/inherent-design/create-skyweave/blob/main/docs/developers/releasing.md) for preserving local state and publishing qualified distributions

## Licensing and attribution

Create: Skyweave is an inherent.design project by its contributors, including **mannie.exe** and **TimdoesLive**. Original project work uses [Apache-2.0](https://github.com/inherent-design/create-skyweave/blob/main/LICENSE).

Third-party mods, shaders, artwork, and adaptations retain their own terms. [NOTICE](https://github.com/inherent-design/create-skyweave/blob/main/NOTICE) and the source-specific notices record their credits and permissions; the project license does not replace those terms.
