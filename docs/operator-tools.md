# Browse structures and find landing places

## Export an island survey

Level 4 operators can run `/skyweave debug atlas` from the survey center or specify the spacing in blocks, such as `/skyweave debug atlas 4`. Use `/skyweave debug atlas cancel` to stop sampling. Keep the [survey file](https://github.com/inherent-design/skyweave-compat/blob/v0.59.0/docs/configuration/operator-tools.md#island-atlas) private because it includes the seed and coordinates.

## Browse structures

Open Just Enough Structures with **F12**, grouped with the capture/debug tool shortcuts. Browse registered structures, inspect their preview, and use its EMI integration to find structure loot. A preview is generated through the structure provider; it does not locate or guarantee a particular placed structure in your world.

Its pack tools can edit loot, chest assignments, spawners, and browser notes when native permissions permit. Inspect their config output before distributing an authoring change. Ordinary browsing grants no operator permissions. A server needs matching support for server-provided browsing and tools.

The Wayfinder and travel commands below require permission level **2**. A local settings screen cannot grant access on a remote server. Discovery, terrain generation, and teleporting have separate costs and checks.

Run `/skyweave` to see the server commands available to you. Use `/islands ores` for mining bands and `/islands details` for the local reference heights. On recording clients, check `/skyweave recording status` for local issues.

## Prison travel

Stand on a safe floor and run `/prison enter`. Use `/prison exit` for a nearby discovered exit to an island you visited. Run `/prison exit entry` to return to your entry point. Entry and return require operator level 2. Use `/prison status` or `/prison cancel` to check or stop a pending trip. These commands also work under `/skyweave prison`.

## Wayfinder

Look at terrain and press **Mod+X** (Command on macOS, Control elsewhere), or use `/skyweave wayfinder warp`. Press again to retarget. Run `/skyweave wayfinder cancel` to cancel a pending query. A successful warp retains view direction; the default cooldown is off. Spectator mode, riding, and fall-flying prevent use even for operators.

You can warp while falling, moving, or fighting. Glass and partial blocks work when they provide safe footing and headroom. Loaded terrain works without DH. Distant targeting needs a compatible client and existing DH observations along the sight ray. Coarser observations can trigger refinement, but missing data remains unknown. There is no configured distance limit. The server checks footing, body space, and hazards before moving the player.

The server's `config/skyweave/skyweave_compat-wayfinder.json` controls cooldown, work budgets, and the block/tag blacklist at startup. Default placement lookup searches up to 16 blocks above the pointed block and never downward.

### Inspect a failed query

Enable the client **Debug messages** preference for private operator feedback. It applies live from `config/skyweave/skyweave_compat-wayfinder-client.toml`. A server without that protocol uses command feedback. This preference changes diagnostics, not server permission or destination eligibility.

The server parser rejects retired display fields `debugMessages` and `hideHotkeyPermissionMessage`. Remove them deliberately while preserving the other policy fields; display preferences belong to the client file. See [Compat configuration](https://github.com/inherent-design/skyweave-compat/blob/main/docs/configuration.md#wayfinder) for the current owner.

## Find islands and structures

Players can use `/islands` to check their location. [Mining levels](mining.md), cluster details, and remote searches require operator level 2.

Island search reads planning metadata without generating chunks. Structure search verifies actual starts and can save early chunk metadata. They avoid a broad synchronous `/locate`, but the structure search is not a read-only world operation.

```text
/skyweave islands search 24000
/skyweave structures search 24000 family=villages
/skyweave structures search 24000 structure=ctov:medium/village_plains
/skyweave structures search 24000 structure=#minecraft:village
/skyweave structures status
/skyweave structures page 2
/skyweave structures cancel
```

Use tab completion for filters, families, IDs, and tags. Searches continue within their limits. Clicking result coordinates prepares a teleport suggestion; it does not execute one automatically or certify the structure's altitude as a safe landing.

### Interpret results and limits

The structure candidate count measures placement work, not discovered settlements. The 65,536 setting is a membership batch size, not a total-search cap; manual searches continue beyond it using temporary membership storage. Progress distinguishes planning, metadata, and actual start checks. Island searches count metadata cells instead, so their totals are not comparable.

A cancelled, failed, or partial zero-result search is inconclusive. Manual searches have no whole-job wall-time deadline; use Cancel when a finite search is no longer useful. Unsupported placements and omitted IDs are reported. Historical starts outside the current placement grids are not covered by the structure command.

Search settings live in `game/config/skyweave/skyweave_compat-search.json` on a dedicated server. After editing, an operator at level 3 or higher can run `/skyweave settings search reload-live`; only a valid complete policy is published. Installation settings are defaults, separate from a running server. During singleplayer play, **This world → Edit world policies** edits the integrated server’s policy with operator permission. Use native operator commands for a remote server. [Generation policy](developers/worldgen.md#structure-discoveries) explains the accepted legacy fields and operational limits; these do not change terrain identity. [Compat command details](https://github.com/inherent-design/skyweave-compat/blob/main/docs/configuration/operator-tools.md#structure-search) own the implementation reference.

### Respawn, disconnect, and cancellation

A same-connection, same-dimension respawn retains search progress/results at the original center. The replacement player can inspect status/pages and cancel. Disconnect, dimension change, or lost operator permission retires the search. A pending Wayfinder teleport cancels on respawn because its original sight ray is no longer valid.
