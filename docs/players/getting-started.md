# Install, configure, and update the client

Use the complete Create: Skyweave distribution for your launcher. Minecraft **1.21.1**, the manifest-selected NeoForge, and **Java 21** are required. Match the server's pack release when playing multiplayer.

## Memory requirements

The stated system-memory minimum is 12 GiB. The default game heap can itself use 12 GiB, so reserve additional host memory for the operating system, rendering, distant terrain, and other applications. Running client and server together needs room beyond both heaps.

Prism exports use a 512 MiB initial and 12 GiB maximum heap. For a Modrinth import, select the 12 GiB cap in the launcher. Existing installations keep their local memory choices. [Server memory settings](server.md#set-memory-and-measure-stalls) have a separate owner.

## Client installation

1. Download a [published release](https://github.com/inherent-design/create-skyweave/releases).
2. Import the archive ending in `-prism-references.zip` into Prism Launcher, or the `.mrpack` into a compatible launcher.
3. Select Java 21 and launch. The reference bootstrap downloads and verifies its exact engine and pack files; first preparation needs network access. Keep `.empack-tools/` and the generated preparation/wrapper commands. A global empack installation is unnecessary.

Use the [server archive](server.md) for hosting rather than client installation. [Graphics settings](graphics.md) covers optional shaders and distant terrain.

### If preparation fails

Check the selected Java executable, network access, and the bootstrap's exact-version diagnostic. Missing bootstrap files or an old global empack command usually mean an incomplete or older import; reimport a complete reference distribution rather than inserting host paths into shared templates.

A `ModifiedManagedFile` conflict means a pack-owned file differs from the expected bytes. Review that local file before accepting a replacement. Do not bypass verification or discard a deliberate edit to clear the message. [Installation maintenance](../development/installations.md) explains the advanced update workflow.

## New worlds

New singleplayer and dedicated worlds use **Skyweave Islands**. Large islands have smaller companions and wide gaps between clusters. Build bounds run from Y -128 through 767, leaving space for building and flight. Ore and selected underground features follow the large island's geological height rather than one absolute mining level. Companions share that frame; a small island need not contain every resource.

Floating villages appear beside some clusters, with up to three per cluster and no village most common. Lootr gives personal loot in supported containers; it does not generate structures. Carry On excludes Lootr containers and Aeronautics/Sable objects. Survival resource access, ship storage, and complete journeys remain playtest subjects.

Use a new world to select this preset. Existing worlds are not converted. Preserve each world's generation configuration; incompatible changes to a marked generation identity are rejected. Operators can use [island and structure searches](operator-tools.md#find-islands-and-structures), whose results have different generation costs and do not prove a safe landing.

## Mod settings

Open the Skyweave: Compatibility Patches config button in the Mods menu to enter workspace Home. Navigation stays available on Home and settings pages. Local settings and **This world** edit different sources; world settings need a running world and the appropriate permission. An unavailable destination explains its missing prerequisite.

Editing changes a draft. Save writes it, and the entry's application requirement explains whether a reload, reopen, restart, or another action is needed. A saved value is not necessarily effective yet. Player-owned preferences stay local where their file policy preserves them.

## Controls

Open **Options → Controls → Key Binds** to search bindings. Existing installations retain seeded choices until deliberately updated.

| Task | Guide |
| --- | --- |
| Walk, fight, use equipment, or control the camera | [Movement and combat](movement-combat.md) |
| Sort, transfer, refill, or move in inventories | [Inventory controls](inventory.md) |
| Open quests and claim rewards | [Quests and legacy journal](journal.md) |
| Harvest crops or use the cookbook | [Harvesting and the cookbook](cooking.md) |
| Record, edit, and export footage | [Filming](filming.md) |

Ping Wheel uses **G** for location pings in the authored defaults. Pings last ten seconds at reduced volume; mouse side buttons remain available for rebinds. Operators can use **F12** for [Wayfinder](operator-tools.md#wayfinder), subject to server policy.

## Death and recovery

YiGD stores recoverable inventory, equipment, and the equipped Traveler's Backpack with its contents in an owner-controlled grave. Right-click your grave to recover them. There is no random item loss or recovery fee. Recoverable XP follows vanilla death-drop amounts; previous levels are not fully preserved. The authored defaults prefer the last grounded position and retain void graves when needed; existing installations keep their seeded settings until deliberately updated.

A grave on a supported Sable deck moves with the ship. After a void fall from a verified deck, placement prefers that ship. If it is unavailable or lacks space, placement searches near its last verified location. An unloaded ship's existing grave stays saved. If placement is blocked, recovery remains pending; ask the operator rather than assuming items fell into the void.

Traveler's Backpack does not create a competing death block. Its storage, equipment controls, and dropped-item protection remain enabled. Claim existing graves before removing YiGD or disabling construct recovery.

## Existing installations

Read the target release's notes and back up local data before updating. Stop the client/server before replacing files. Preserve saves, generation configuration, player settings, and other installation-local files. An ordinary update does not require terrain regeneration or DH cache deletion.

Install the complete selected mod set. Do not leave obsolete JARs beside replacements or update DH independently of its exact-version patch. Shader presets are separate files; replacing only a JAR does not apply them. Reference installs need the matching launcher/bootstrap assets as well as game content; see [installation maintenance](../development/installations.md#update-a-reference-installation). [Server updates](server.md#updates) additionally cover access lists, world data, and SQLite/WAL handling.

## Client garbage collection

Prism's Java 21 default is Generational ZGC. Existing instances and Modrinth imports can select it in the launcher:

```text
-XX:+UseZGC -XX:+ZGenerational
```

In Prism, use **Edit instance → Settings → Java**, enable the argument override, and enter both flags. Keep heap limits in the memory settings and restart after changing arguments. Do not combine these flags with another collector or `-XX:+DisableExplicitGC`.

Launcher arguments remain local; ordinary preparation does not replace them. ZGC does not fix rendering or chunk-generation bottlenecks, and its gameplay performance needs comparison with G1 for the same workload. The [Java 21 GC guide](https://docs.oracle.com/en/java/javase/21/gctuning/hotspot-virtual-machine-garbage-collection-tuning-guide.pdf) explains the collector; dedicated servers retain their separate baseline.

## Issue reports

Include the installed pack version, operating system, Java version, action that failed, and relevant log/crash report. Mention changed mods, settings, or shaders. Use the [LOD checks](graphics.md#missing-distant-terrain) for missing distant terrain. Include `hs_err_pid*.log` with a JVM crash as well as the Minecraft log.
