# Host and maintain a server

Use the server distribution from the same Create: Skyweave release as your clients. Server setup, updating, pregeneration, and replacing a world are separate operations; choose the one you intend before changing saved data.

## First launch

1. Extract the archive ending in `-server-references.zip` into its own directory. Keep `.empack-tools/`, `.empack-consumer/`, and the launch/install scripts together. First preparation downloads and verifies the required engine and files; no global empack or Python is needed.
2. Set `JAVA_HOME` to Java 21 or put Java 21 on `PATH`. Run `start.sh` on macOS/Linux or `start.bat` on Windows and confirm the reported Java version.
3. Review Minecraft's EULA. Accept it in the generated EULA file only if you agree, then start again.
4. Add permitted players with `whitelist add <player>` in the server console.

The whitelist is enabled and enforced. Files live under `game/`, with the default world at `game/world`.

| Setting             | Authored default |
| ------------------- | ---------------- |
| Server port         | 25565            |
| View distance       | 16 chunks        |
| Simulation distance | 12 chunks        |
| Fresh maximum heap  | 12 GiB           |

## World generation and access

Use a fresh directory for this build. New worlds use `skyweave:islands` for the Overworld, with separate Prison and Firelands dimensions. Keep the matching Skyweave and Compat artifacts, Resource Patches, and all generation settings with the save. Changing `level-type` cannot convert an existing world.

The preset omits the Nether and the End. The server template sets `allow-nether=false`. Compat's default-on policy also prevents Nether portal activation and Nether entry in marked Skyweave worlds, including singleplayer. Fire, inert ruins, saved dimension/player data, and unmarked worlds retain their own behavior. Do not delete Nether files to apply this policy. Existing server properties remain local until the operator changes them; [dimension policy](developers/team-world-progress.md#dimension-access-policy) describes the boundaries.

<a id="garbage-collection"></a>

## Set memory and measure stalls

Fresh installs seed `game/user_jvm_args.txt` with `-Xmx12G`. Existing files survive preparation, repair, and updates; edit that file and restart to change the heap. Java chooses the initial heap unless specified. Arguments appended to `start.sh` go to Minecraft, not the JVM. Leave host memory outside the heap for native data and other applications.

Use Java 21's default G1 collector as the server baseline. Client ZGC settings do not transfer to a server. Before changing collectors, compare GC pauses, tick times, CPU, and memory under the same workload. The measured full pack needs more than 2 GiB to start; that observation is not a recommended operating heap. [Performance investigation](developers/performance.md#heap-and-collector-decisions) owns the measured policy and startup, shutdown, GC, and generation procedures.

## Terrain and distant generation

The Skylands playtest starts with distant previews and nearby real chunks. Check [both generation settings](graphics.md#distant-horizons-defaults) on a new installation. Existing hosts keep their own settings. Keep `create-sky-lod-world-id` with its world when backing up or restoring. Different saves with the same seed use separate client caches. Skyweave excludes Sable’s ship storage from distant terrain.

Authored workers are two threads at runtime ratio 0.5. To recalculate the LOW_IMPACT count for the host, run:

```text
/dh config common.threadPreset LOW_IMPACT
```

Synchronization on load and real-time updates are enabled. Defaults allow 2048 KB/s per player, 64 generation/download requests per second, and 100 sync requests per second. DH negotiates the lower endpoint limits; several players can use the sum of their allowances. Pregeneration does not override a client's display radius or make transfer immediate. [Missing distant terrain](graphics.md#missing-distant-terrain) covers client checks and optional progress display.

<a id="wayfinder"></a> <a id="finding-islands-and-structures"></a>

## Operator tools

[Wayfinder and island/structure search](operator-tools.md) provide sight-based travel and discovery commands. They require server authority and have different world-generation costs. Planning results, verified structure starts, and safe teleport destinations are distinct.

## Webmap

BlueMap is server-only. On a fresh installation, review its resource-download terms and set `accept-download: true` in `game/config/bluemap/core.conf` if you agree, then restart. Its web server listens on TCP **8100** at `http://localhost:8100/`; public access needs the owner's routing/firewall setup.

The Overworld map covers saved chunks, including unvisited pregenerated terrain, across Y -128 through 767. It does not generate terrain. One render worker limits competition with gameplay and DH. Disabling cave culling preserves island undersides but includes interiors and increases tile size. Zoom in for accurate geometry; distant tiles remain height fields.

Files under `game/config/bluemap/` are seeded, preserving operator edits. If retaining an older map's horizontal crop, remove its active `min-x`, `max-x`, `min-z`, and `max-z` only when deliberately expanding it, then restart. Console command `bluemap` shows status; newly saved chunks are picked up automatically. [BlueMap integration](developers/compatibility.md#bluemap-model-parsing) describes rendering limits.

## Updates

**Upgrading from 0.37.0 or earlier?** Keep a complete backup with the old pack. [0.38.0 removes Ultramarine](RELEASE_NOTES.md#existing-worlds), so opening an existing world can lose blocks and stored items. Start a new world for this version.

Stop the server cleanly and follow [reference-installation maintenance](developers/installations.md#update-a-reference-installation). Preserve:

- The complete world, including dimensions, Sable sublevels, and DH databases.
- The world's generator/configuration identity and presets.
- Whitelist, operators, bans, server preferences, and credentials.
- Installation-specific DH configuration, including its generated `serverId`.

Use the complete matching mod set and reconcile configuration edits. Extracting over an old installation can leave obsolete JARs; replacing the directory without retaining local files can reset settings and access lists.

The Overworld DH database is `game/world/data/DistantHorizons.sqlite`; other dimensions have their own. Do not copy a live SQLite file alone: committed data can remain in its WAL. Stop first or use SQLite's backup API for a consistent snapshot. Client-only shader presets and polygon fixes do not require a server mod update on their own.

<a id="new-world-pregeneration"></a>

## Pregenerate terrain

Pregeneration writes real chunks and LODs to the selected world and can use substantial disk space. It does not require deleting an existing world. Preserve its generation identity and verify the intended dimension and center before starting.

For native pregeneration, use the [real-chunk settings](graphics.md#distant-horizons-defaults) before startup. Run these commands in the server console without a leading slash.

```text
dh pregen start minecraft:overworld 0 0 1024
dh pregen status
```

This example covers **1,024 chunks** or **16,384 blocks** from the world origin. Choose the X/Z center in blocks and a radius of at least 32 chunks. `dh pregen stop` requests cancellation.

Only when intentionally replacing a world: stop the server, verify a complete world/configuration backup, and retire the old world at the configured `level-name` path. Leave `level-seed=` blank for a random seed. Do not carry over `level.dat`, regions, or DH databases into that new world. Retain installation identity and access lists. An ordinary release update is not authorization for this reset.
