# Prison dimension

The pack selects an alpha, shared protected spatial labyrinth through the content module bundled with Skyweave: Compatibility Patches. Operator entry and personal return-node testing remain available. Revision 3 adds experimental walk-in exits for accepted main islands. Natural entrances, seamless effects, and the complete architectural grammar remain future work.

Earlier foundation/authored generators, the weighted/WFC experiment, and template-yard capture, preview, guide, and assembly tooling are retired. Axiom remains an independent building tool; placing or editing blocks does not alter procedural generation.

## Personal supplies

The standard resource build generates all 70 construction 17 resources for a fresh Skyweave Islands world. Use the matching Prison module and Lootr 1.21.1-1.11.38.128. Keep older saves on their original profile. To inspect a separate copy, run these commands.

```sh
python3 scripts/prison_spatial.py --provisions --shape-output build/prison-provisions
python3 scripts/prison_spatial.py --provisions --shape-output build/prison-provisions --check
```

[Supply tuning](../../authoring/prison-reserves.json) sets `provisions.score_permille` to 1825. Multiply the room score by 1.825 before applying condition and the 120% global scale. Cap useful finds at 100% and keep the original room tier ceiling. The hidden maintenance stash retains a 75% chance of tier 2 and 25% of tier 3 at default settings. Its attached plant room receives the boost.

| Tier | Lootr container | Contents |
| --- | --- | --- |
| 0 | Chest in staff storage, pot elsewhere | One scrap roll |
| 1 | Pot for food or medical supplies, chest for records or remaining staff storage, barrel elsewhere | One common roll. Pots have no bonus. Personal and records caches have a 10% bonus with five equal choices, including one chalk. Other caches have a 35% bonus. |
| 2 | Chest for staff storage, records, or personal supplies, barrel elsewhere | One useful stack |
| 3 | Upward-opening shulker box | Premium, common, and useful rolls, plus a 40% bonus chance or a 35% chance of cooking oil for food |

Staff storage covers guard, administration, archives, forge, workshop, and infirmary rooms. Each stack with an authored count of two or more varies by one in either direction, bounded to 1–16. Single items stay single. Reopening never rerolls a cache. The previous shared-store exclusion applies only to the old `reserves/` tables. Keep `provisions/` eligible for Lootr conversion.

## Preview the supply tiers

For a fresh world with construction 16, use the matching Prison module and the pack’s Lootr 1.21.1-1.11.38.128. Keep previous saves on their original profiles. The overlay retains the earlier tables for compatibility.

```sh
python3 scripts/prison_spatial.py --reserves --shape-output build/prison-reserves
python3 scripts/prison_spatial.py --reserves --shape-output build/prison-reserves --check
```

Overlay all 48 files under `resource-patches/`. [Supply tuning](../../authoring/prison-reserves.json) sets the useful-find multiplier to 120% and tier promotion to one in four. Room scores, condition, and tier caps still apply. A maintenance stash behind cracked stone starts at tier 2 and has a one-in-four chance of tier 3. Setting `loot_scale` to zero leaves only scrap. The placement count stays the same.

| Tier | Container | Default reward |
| --- | --- | --- |
| 0 | Shared barrel or single chest | One small scrap stack |
| 1 | Shared barrel or single chest | Room supply and a 35% bonus chance, or 25% for personal and records tables |
| 2 | Lootr decorated pot | One stack per player. Use `item*count` for stackable items. |
| 3 | Lootr barrel or single chest | One premium roll, a common room item, and a stack from the pot selection. A fourth roll adds supplies 40% of the time, or cooking oil 35% of the time in food caches. |

The low tiers use the ordinary container models. The matching Prison hook excludes their `skyweave_prison:reserves/` tables from Lootr conversion. The pot drops its contents into the world, where other players can pick them up. The opening belongs to the player. The item on the ground does not.

## Preview the braced galleries

Construction 15 keeps the expanded Abyss and moves suspension outside the rails. Inspect the warning lights, underdeck saddles, checkpoint screen, laundry rack, and upper bunks. Use the matching Compat candidate and a fresh save. Keep construction 14 for previous saves.

```sh
python3 scripts/prison_spatial.py --braced --shape-output build/prison-braced
python3 scripts/prison_spatial.py --braced --shape-output build/prison-braced --check
```

Package all 26 files as for construction 14. Workstation access follows the original generated block and its saved claim. See the [Prison guide](https://github.com/inherent-design/skyweave-compat/blob/main/docs/prison.md) for survival use.

## Preview the expanded Abyss

Use a separate empty directory for each preview. Construction 14 includes the dimension type in addition to the regional profile, generator, dimension, and loot tables. Keep all 26 generated resources together on both sides and use a fresh save.

```sh
python3 scripts/prison_spatial.py --abyss --shape-output build/prison-abyss
python3 scripts/prison_spatial.py --abyss --shape-output build/prison-abyss --check
```

Overlay the result on the current Resource Patches inputs. Verify that the delivered archive contains `assets/skyweave_prison/textures/block/night_ceiling.png` and that the ceiling model references `skyweave_prison:block/night_ceiling`. The ordinary block atlas discovers this sprite. Loading a construction 14 profile with the old 256-block dimension type will fail.

## Preview backed interiors

Generate the construction 13 overlay outside the pack tree and check it before staging.

```sh
python3 scripts/prison_spatial.py --interiors --shape-output /tmp/prison-interiors
python3 scripts/prison_spatial.py --interiors --shape-output /tmp/prison-interiors --check
```

Use the overlay on a separate copy of the matching Resource Patches with a fresh save and a Compat build that supports construction 13. The base resources provide the mirror assets and the dimension type. Keep the existing construction 12 preview on its own resources. The overlay selects backed rooms, directional Create Deco lamps, and usable beds or gray Traveler’s Backpack bags in communal housing. Check that rest preserves the previous spawn and the time of day.

## DEV walkthrough

Use the matching [Prism and server exports](build.md#local-island-build) in separate, fresh instances. Create a Skyweave Islands world with seed `42`. Compare the installed Skyweave and Compat JARs on each side with the digests in `empack.yml`. Keep existing saves with their original builds and profiles.

1. As an operator, run `/prison guide courts -1 0 housing`. Choose the exit at `-222 73 194`. The listed Overworld center at `-1773 329 1559` locates the island. Check the terrain before landing. Land on clear, solid ground on its listed Overworld main island outside spectator mode. Wait a moment for the server to record your visit. `/prison visits` shows personal totals.
2. Send the suggested entry command for that court. Use `/prison status` beside the white block to check this destination. Stay clear of the block until you want to leave.
3. Open the room directory and follow **Entry to hall** down to Y49. Compare the enclosed night ceiling with shaders off and on. Walk through housing, find a communal room, and follow the return directions. Check the stairs for missing steps, blind turns, and unexpected falls.
4. In survival, mark a turn with Chalk and press **G** to ping a landmark. Check the marker from another angle. On a shared channel, have a second player confirm whether they see it.
5. Walk into the white block and stay there while the island loads. Check that you arrive on safe ground. Have a second operator who has never visited that island enter the same court from safe ground elsewhere. They should discover the exit and stay in Prison. Compare both players’ records after reconnecting.

## Preview shape changes

Use the construction 8 base recipe for historical comparisons. Edit `authoring/prison-shape.json` to try construction 9 against the same island anchors. Run these commands from the pack root to write and check a separate resource tree.

```sh
python3 scripts/prison_spatial.py --shape-output build/prison-preview
python3 scripts/prison_spatial.py --shape-output build/prison-preview --check
```

Start with seed 42 and district 0 2. Compare the same court at Y55 before changing the number of floors. Change one setting at a time. Check the realized counts before comparing screenshots. Rooms include housing, but exclude scenery and circulation. The court height setting accepts 0 for weighted selection or 27, 65, 97, 129, and 153 blocks. A crowded site can force a smaller court.

Use 10–32 rooms, 1–5 wings, and 2–6 floors spaced 12–36 blocks apart. The last floor must fit within 150 blocks of the base. Main corridors provide 3–9 blocks of clear width and 3–13 of height. Leave two blocks between that height and the floor spacing. Try 0–4 extra crossings, 0–3 service passages, 0–2 annex courts, and 0–4 layers of distant scenery. Link reach is 336–448 blocks. None of these preview settings changes an installed world.

### Trace a preview control to pack data

For a control such as `shape.wings`, edit `wings` in `authoring/prison-shape.json`. For `rooms.communal_percent`, edit `construction.rooms.communal_percent` in `authoring/prison-spatial.json`. Rebuild and check the separate output above. The producer combines both inputs for construction 9. Review the profile, generator, and dimension together before using them in a fresh world. Preview edits do not write those files.

A room envelope shows the result of a choice. For example, changing the wing count can move a stacked gallery to another floor. The setting applies across complexes. Room family dimensions, openings, and interior patterns still come from Prison code. Adding arbitrary rooms or replacing a functional block requires implementation and placement checks. Keep the saved world's generation identity intact.

### Furnished preview

For construction 10, use the separate compatible module on both sides. The normal pack build selects construction 17. Run both commands from the pack root.

```sh
python3 scripts/prison_spatial.py --shape-output build/prison-dressed --dressed
python3 scripts/prison_spatial.py --shape-output build/prison-dressed --dressed --check
```

The producer reads `authoring/prison-dressing.json` into `construction.shape.dressing` and combines it with the existing shape and spatial inputs. Keep the resulting three resource files together. This command only writes the requested preview tree.

| Key | Range | Effect |
| --- | --- | --- |
| `detail_percent` | 0–100 | Chance per optional wall course or ceiling light |
| `furniture_percent` | 0–100 | Chance per table opportunity, dining bay, or bunk accent |
| `variant` | 0–65535 | Change optional rolls without moving rooms or rerolling loot |
| `detail_blocks` | 0–2048 | Cap optional trim and lighting blocks per complex |
| `extra_fittings` | 0–8 | Limit extra tables to the remaining fitting allowance |
| `lamps` | 0–16 | Cap additional lights within the detail allowance |

Try setting both percentages to zero, then raise one at a time. Compare the same island, floor, room, and entrance. Structural and work surfaces remain in place even at zero. In particular, check the sightline from a serving hatch to the mess, the tank side of a toilet, and the access lane to a workshop. Keep the archive's tier 2 supplies in a barrel. Chest variants await the storage pass.

### Occupied wings

Use construction 11 on a fresh test world with the matching Compat build. From the pack checkout, generate and verify a separate resource tree.

```sh
python3 scripts/prison_spatial.py --occupied --shape-output build/prison-occupied
python3 scripts/prison_spatial.py --occupied --shape-output build/prison-occupied --check
```

Overlay the contents of `build/prison-occupied/resource-patches/` on the current Resource Patches inputs in an isolated export. Keep the profile, generator, dimension, and 22 store tables together. The normal pack selects construction 17. Never swap construction settings on an existing save. Store items belong to loot data. Editing a pool can affect unopened caches even if geography stays fixed.

The [room program](../../authoring/prison-program.json) extends the shape and dressing files. Test one change at a time in the same district. Start with seed 42 at district 0,2 and the neighboring 0,3. At Y85 inspect the kitchen hatch and pantry. Compare the lower textile loading bay at Y55 and the administrative area at Y115.

| Program field | Range | Meaning |
| --- | --- | --- |
| `institution` | 0–100 | Chance of a marked doorway |
| `occupation` | 0–100 | Chance of a maintained room. Attached spaces inherit the host condition. |
| `decay` | 0–100 | Chance that a remaining room is abandoned instead of worn |
| `annex` | 0–100 | Chance of a support room on a compatible host |
| `rupture` | 0–100 | Chance of compressed sections along a circulation band |
| `exposure` | 0–100 | Chance of overlooks and upper glazed spans |
| `repeat_limit` | 1–6 | Maximum copies of a family during infill |
| `loot_scale` | 0–200 | Percentage multiplier on useful finds. Zero leaves only debris. |
| `falloff` | 2–16 | Each further tier has a one-in-this-many chance, up to the room ceiling. |

Each entry under `rooms` has an infill `weight` from 0 to 100, a baseline `score` from 0 to 100, a `top` tier from 0 to 3, and a `pool` in [the store list](../../authoring/prison-stores.json). Give zero-score rooms a zero ceiling. Weight applies to eligible infill, not reserved housing, the paired kitchen and mess, or attachments. Execution remains gated by the execution roll. A score never creates a storage position. Cell caches keep the existing eligibility interval and four-cache limit.

For example, a score of 40 with default scale gives an eligible cache an 18% chance of useful contents when abandoned, 40% when worn, and 66% when maintained. Chance saturates at 100%. With falloff 5 and a ceiling of 3, one fifth of successful finds advance to at least tier 2 and one in 25 reach tier 3. A miss uses the debris table, which often returns nothing. Tier 1 gives useful basics, tier 2 workshop materials, and tier 3 early brass or uncommon vanilla items. Only the top personal pool has a chance of a heart of the sea. Each table rolls once. Check progression and actual item IDs before adding entries.

## Spectator alpha

Use a new save with construction 12. From the pack checkout run the following commands.

```sh
python3 scripts/prison_spatial.py --alpha --shape-output build/prison-alpha
python3 scripts/prison_spatial.py --alpha --shape-output build/prison-alpha --check
```

Overlay the output as for construction 11. Verify both exports use the same embedded Prison module and Resource Patches archive. Check the staged mod list against the approved pack, including the removal of Ultramarine. Keep the established generator on earlier saves.

The [alpha settings](../../authoring/prison-alpha.json) add `region_pitch` in Prison blocks (512–2048, default 768). The nearest displaced site selects one shared treatment per court. Set `court_height` to zero to see regional heights. A manual height overrides that request. A tight reservation can still reduce the fitted court. On seed 42 start in district 0,2 for the abyss. Compare districts -3,1 for housing, -1,1 for the institution, and -3,3 for machinery.

Each find names a store table and pairs a percentage with equally likely bundles of one to three items. A miss uses the existing pool. The pantry can now reach tier 3. Keep Cookery ingredients in food tiers 2 and 3. Generated racks and cookware are scenery. Use the adjacent furnace for processing.

## Operator return

Use `/skyweave prison enter` from a stable floor. Inside, `/skyweave prison exit entry` returns to your own saved position and facing after a safety check. A blocked landing preserves the return across retries and restarts. A successful return clears it. The entry record is separate from visits and discoveries. `/prison status`, `/prison visits`, and `/prison cancel` concern only the caller. Use `/prison` as a short alias for `/skyweave prison`.

## Source ownership

| Surface | Owner |
| --- | --- |
| Profile, palette, salt, and layout revision | `authoring/prison-spatial.json` |
| Profile, generator envelope, and dimension defaults | `scripts/prison_spatial.py` |
| Live visit margins and return search | `resource-patches/data/skyweave_prison/prison_policy/` |
| Native room loot | `resource-patches/data/skyweave_prison/loot_table/rooms/` |
| Shared resource archive and preparation | `scripts/build-resource-patches.py` |
| Native generation, nodes, transport, and protection | Compat's bundled `prison/` module |
| Optional moving-machinery and carried-entity bridges | Compat's individually gated adapters |

The room plan starts with vanilla crafting tables. The managed `overrides/common/config/visualworkbench-server.toml` enables first-use conversion with the Visual Workbench 21.1.2 selection in `empack.lock`. Keep the provider block and its inventory out of the generation palette. Keep Visual Workbench and Puzzles Lib in the common layer on both sides.

To check the forge against the current recipe set, use the [shared furnace test](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#shared-forge-furnace) in a separate disposable world. Leave the generated furnace empty and unfueled. The visitor supplies one cobblestone and one coal. Check for one stone after restart and let the other player collect it. Compare the furnace input, fuel and output slots with the two players' inventory records before and after collection. Record any recipe or provider conflict before changing the pack.

For a maintenance review use the matching Compat action fixture with `"expectedWorkbench":"21.1.2"`, `"expectedStorage":"lootr:lootr_barrel"` and the construction version of the matching fixture. Each player must open a separate menu to use the shared grid. Check ingredient costs, closed menus, replacement refusal and the smithing table transfer.

Keep Lootr conversion enabled. Compare the second player's personal supply barrel with paid Chalk selected before and after restart. Check for an unchanged tool and a clear barrel face. Count both mined bricks across the players and loose drops. Either player can pick them up, so choose an empty slot for mark removal after checking the barrel. Confirm that the wall and floor survive.

At a second intact table check the saved ingredient and peer withdrawal. In this separate room the disposable fixture replaces the lower panel block with identical bricks. Check that it stays protected after restart and the upper block retains its original permission.

Run `python3 scripts/prison_spatial.py` to regenerate, or add `--check` to inspect freshness without writes. Normal resource preparation invokes the same producer. Describe configuration rationale at the authored input; generated resources have no duplicate rationale ledger. Preserve the ordinary dimension ID/type `skyweave_prison:labyrinth` and the distinct generator type `skyweave_prison:spatial_labyrinth`.

New review worlds use the `skyweave_prison:spatial_labyrinth` generator with the `skyweave_prison:court_network` profile at layout revision 3 and construction version 17. Use a matching experimental Compat build on both sides. This branch selects a frozen local Compat candidate for that profile. Obtain the exact producer handoff, copy its verified JAR to the ignored project-relative path declared in `empack.yml`, and compare its SHA-256 with the declared digest before running `empack sync --materialize --yes`. The local file is an additional build input; Git alone does not supply it. Keep occupied worlds with their recorded profiles and matching content. Never replace a generation marker to make a different layout load.

The construction settings weight reference and monumental courts, leaving the remaining percentage for tall courts. Adjust the floor light interval from 6 to 12 blocks. DnD sheet metal trims the guard walls, and the crossing uses native Deco platforms. Construction versions 2 through 11 place Cookery oak tables and stoves, white Refurbished sanitation, and oak desks in the room bands. Version 1 retains the unfurnished court. Use a new disposable world to compare these versions.

The earlier construction 8 profile introduced a restroom change. It keeps the room locations, supply rolls and crossing weights of version 7. In a new world the white toilet tanks sit against the rear walls of restroom stalls and isolation cells. The provider's direction points toward the tank. Do not rotate fixtures in a saved world or replace its profile marker.

Use a fresh construction 8 island writer and cold reader before a new restroom walk. Check that the reported `construction7Profile` matches the earlier cohort and differs from the new `profile`. Use the new value as the client's `sourceWorldProfile`. Keep archived version 7 checks with their original content, including any journey fixtures pinned to that profile.

In `construction.node_levels`, `middle_percent` selects a candidate floor at Y72 and `upper_percent` selects Y96. The remaining share uses Y48. The selected weights are 45, 35 and 20 percent respectively. Use positive whole percentages that leave a positive ground share. Short links to neighboring destinations can lower a chamber to keep walking distances within budget. The exit stands one block above its floor. Keep older worlds on their original policy.

In a new review world, list a district with `/prison guide courts 0 0 housing` and try nearby districts for other heights. Before entry, land on clear, solid ground on the selected main island outside spectator mode. Wait a moment for visit sampling. Check personal totals with `/prison visits` and the selected exit with `/prison status` after entry. Each exit has its own operator entry command. Click the command under the chosen exit, confirm the middle coordinate is 49, 73 or 97 and send it. Check the white block at that location, descend to the ground hall and follow the housing directions. Region-only entry selects the first chamber. Neither listing nor arrival grants discovery or an Overworld visit.

Versions 5 through 11 require `construction.cell_masonry` for the Create small andesite bricks framing cell fronts, dormitory shelves and radial observation booths. Gallery housing has three tiers of cells. Only the middle tier rolls the existing cell cache chance. The other tiers count against the bay limit and add no storage.

Versions 4 through 11 include `construction.galleries`. Create cut andesite brick piers and industrial iron beams frame the upper galleries. Oak slabs form passive benches. All three IDs are part of the saved profile. Keep earlier profiles with their matching generators.

Versions 3 through 11 require `construction.routes`. `edge_spread` sets the maximum lateral offset of a shared regional crossing in blocks (8 to 40, selected 32). `raised_percent` selects a possible parallel stair crossing where both flights fit (selected 70). `upper_crossing_percent` selects a second link between the accommodation wings at Y114 (selected 50). Both percentages accept 0 through 100. The lower Y84 link and ground routes remain present. Use `scripts/prison_spatial.py` to regenerate the profile, generator and dimension after editing. The saved geometry identity includes these settings.

Construction 7 and 8 require `paired_percent` in `construction.routes`. Use a whole percentage from 0 to 100. The selected 65 gives eligible raised routes a chance to gain a second gallery and a connecting stair over a glass light well. Both sides must fit. Zero keeps single crossings on this profile. Omit this field on earlier versions. Change geometry only for a fresh world.

`construction.rooms` weights communal and controlled housing. The remaining percentage selects segmented housing. Adjust the third wing and rare execution suite independently. The cell cache interval has a minimum of 12, with at most four successful cell caches in one complex.

Maintain the five native chest tables in `resource-patches/data/skyweave_prison/loot_table/rooms/`. Food rooms and occasional cell caches share the ration table. Service, laundry, and infirmary stores have separate tables. Staff, administration, archives, and labor workshops share the staff table. Only the medical table can add a Healing I potion, and only the staff table can add shears. Rebuild with the normal Resource Patches producer. Check actual Lootr conversion, opening, and persistence before relying on the tables in a full pack.

The spatial tests apply both furniture and construction retirements to the shared resource entries. Keep room blocks out of the resulting disabled block tag and every room reward out of the disabled item tag. The dedicated maintenance observer samples bread, a Cookery dumpling and the medical potion through native loot rolls. Keep it paired with the current tables when changing rewards. Component behavior and returned containers need a server check.

Check the maintenance writer with `tools/prison_rations.py` in the paired Compat checkout. The report identifies the loot table and roll seed for each sampled reward. The observer supplies its own water bottle and temporary candle to check protection at impact independently of the loot rolls.

For client input, use the paired [Survival ration walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#use-food-and-potions-against-protected-masonry) in a fresh disposable world. It supplies bread, Fire Resistance and splash Water Breathing directly after discovery. Keep this input check separate from the medical table's Healing I roll. Compare the returned bottle, offhand use and refusal to place stone against the generated pier.

Use the service cache inside the maintenance recess for the [dedicated action check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#maintenance-actions-and-cold-storage). Keep sticks, string, coal and iron nuggets in that table. If the supply budget changes, review the native observer and spatial tests together. The observer consumes the actual menu contents and checks both players' saved inventories.

Keep Chalk 2.0.6 and its Compat symbol guard enabled for the mark check. The common `defaultconfigs/chalk-server.toml` disables eating chalk. Check the effective settings on the disposable world. Compare two paid faces in one cell before and after a restart. Record whole-block mining, empty-hand block use and the native face removal handler separately. Use the paired Compat checker `tools/prison_breaks.py` with `--require-packet-erasure` to verify that removing the wall dot preserves the paid floor dot and both supports. Check actual input and client updates separately.

For a fresh client input check, follow the [Compat landing walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#draw-and-erase-two-chalk-marks-at-the-landing). The fixture supplies one piece of Chalk after exit discovery. Review the four action frames against the client and server face data. Check that the floor dot survives the first Attack and both supports survive the second.

For a save check with the same player, enable `chalkReopen` on that fresh Chalk walk and use `--require-reopen`. Compare the additional restored view to the second draw and first erasure. White Chalk can be hard to see on the generated quartz pier. Check the mark on the darker andesite floor separately. Require both paid faces to return before any attack, with discovery retained and no visit granted. Keep the dedicated two-player restart check separate.

### Check navigation with two players

For a fresh integrated [Ping Wheel walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#point-out-the-landing-with-ping-wheel), compare the effective location binding and both staged configuration files with the pack. Check the centered quartz target before G. Compare each side of the pier before and after the same single press, then check expiry at the original angle. Keep all six images and the client send and server receipt observations. Local receipt alone cannot establish delivery to another player.

For the audience check, use two survival clients with Ping Wheel 1.12.2 and no operator grants. Start in the same Prison chamber and check the effective channel on both clients. The pack seeds **G** for location pings, ten seconds of display, a 1,024-block raycast and a 2,048-block ping distance. Preserve local bindings and channel choices. Verify the actual mapping and any active conflicts before using it.

The managed `config/pingwheel.server.json` selects `AUTO`, player tracking, a rate limit of five and a 1,000 ms regeneration interval. Compare the intended recipient with a player outside the channel, then try opposite sides of a dimension transition. Record tracking, visibility at the distance boundaries, rapid pings and recovery under the native settings. Repeat after reconnecting. The player seed and key inventory alone cannot establish delivery.

Compare visits, discovery and mappings before and after each navigation action away from exits. A mark or ping must never supply travel progress. Keep native client controls, packet handling and server policy in their existing owners.

### Night ceiling assets

Keep the shader program, vertex stage and fragment stage together under `resource-patches/assets/skyweave_prison/shaders/core/night_ceiling.*`. The bundled Prison client supplies a camera-relative position, the view and projection matrices and the inverse viewport dimensions in `SkyPixel`. The vertex stage moves only clip depth. It allows up to half a pixel of backing jitter per axis with a maximum extra bias of 0.000002 in normalized device coordinates. The fragment stage keeps the horizon and moon fixed while a subset of the fine stars briefly brightens with a small color split.

Check that the moon picks up the selected full moon texture after reload. Look through a catwalk and check both the holes and the edges for a missing sprite. Verify the final Resource Patches JAR contains `assets/minecraft/atlases/blocks.json` even when assembling a Prison-only overlay. The Visual Patches catwalk aliases alone cannot supply the End sky sprite.

Use the shader recipe in `overrides/client/config/skyweave/shaders/recipes/complementary-euphoria-skyweave.json` for the enabled control. Keep the distributed setting unchanged. Compare the winning program and both stage hashes to the raw Resource Patches entries on every sky view. The static block model remains available if the program cannot load. The environment stays at time 18000 without skylight. Changing these assets requires a matched client check with the pack's shader selection on and off, including a resource reload.

The model at `assets/skyweave_prison/models/block/night_ceiling.json` needs the sprite declaration in `assets/minecraft/atlases/blocks.json` under Resource Patches. Minecraft reads the stack of atlas definitions. Keep this addition alongside the existing Visual Patches aliases for catwalks. Only the underside has the cool tint and level 13 baked block light. That vertex value leaves world lighting unchanged. Use the shared Resource Patches builder for the model, atlas and shader files.

## Current travel and personal state

Set the automatic visit detector in `resource-patches/data/skyweave_prison/prison_policy/visits.json`. Schema 1 accepts a boolean `enabled` and integer `horizontal_margin` and `above_margin` values from 0 through 128 blocks. The pack selects 64 blocks for each, with no additional range below the island. The server samples every ten ticks. Rebuild through Resource Patches. A server data pack can override this file on reload.

Use `/prison status` from the side of a generated white exit to check the issuing player's saved facts. When visit detection is off, a player missing a visit sees the pause. A player with a saved visit keeps it. Check both players separately. Native spawn can already lie inside an accepted island's bounds, even when its center is unloaded.

For an attachment check, use an island the player has already visited. Check personal status near its exit while holding a lead attached to a boat. First contact should discover the exit and refuse travel without detaching the boat. Release the lead and check again. Step clear before attempting a new crossing. Check the same sequence with a leashed animal and with the other player holding the lead. Only the holder should get the lead warning. Compat owns these checks independently of the visit settings.

Missing or malformed policy stops new automatic visits. Disabling or changing the detector discards pending samples. Previously recorded visits and discoveries remain valid. Keep this policy outside the saved generation profile so tuning it never requests a terrain rewrite.

To check a policy change, use a disposable world and a player missing the island visit. Discover the exit, step clear, reload the changed policy and walk back in. With detection paused the player should see a prompt to ask an operator. After detection resumes, fresh contact should explain the required Overworld visit. Only the first contact announces discovery. Check `/prison status` after each step.

With the paired Compat client, check the exit before discovery and again after stepping clear. Closed chat should show the discovery message and the new answer. Open chat to confirm that both answers remain in the history. During a return attempt, check that the instruction to stay disappears when the attempt ends. If it times out, a fresh approach and crossing request should replace the instruction to step out. Use the [exit chat walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#check-exit-replies-in-closed-and-open-chat) to compare wrapped lines. Compat owns this display behavior. The pack supplies the visit policy.

Each approved crossing belongs to one player and one native transfer. If another mod tries to repeat that transfer from a travel listener, check that the second call fails and the original player reaches the intended block once. For the dedicated check, use the Compat discovery fixture with `roomDirectory` and `crossingControl` enabled on both launches. Keep the ordinary visit and discovery rules in force. The observer settings belong only in the disposable fixture.

For a late arrival conflict, also enable `lateOccupant` on both launches. The second player steps onto the clear landing during the native travel event. The first player should stay at spawn with their gear, receive an occupied reply and enter once the other player moves. On construction 8, match the two spatial proofs to the discovery run using the [Compat discovery check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#discovery-before-a-visit).

### Tune the landing search

When a cold crossing expires, stay in the exit and check `/prison status`. Confirm that the timeout preserved the visit and discovery. Step clear and check again before making a fresh attempt. For a dedicated investigation, use the [native spawn observer](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#native-spawn-and-personal-status) with `arrivalTrace` on both launches. Keep the visit margins, reach and chunk allowance unchanged for the comparison.

The reach and chunk allowance control where the server can search. Compat manages the loaded area around each candidate separately. A personal return that fits in one chunk retains one surrounding ring. Keep the main island unloaded for the cold test and check for live terrain and saved entities at the selected destination before accepting the result.

Rebuild Resource Patches after editing `resource-patches/data/skyweave_prison/prison_policy/landings.json`. Schema 1 selects a horizontal reach of 64 blocks per axis and up to three additional chunks. An eligible crossing normally begins at the main center. If that chunk is unloaded and the traveller fits one chunk, the provider can identify a dry area on the same main island to try first. This requires a positive additional chunk allowance. If that area has no safe landing, the search tries the center next.

The first choice on profiled islands uses the island exterior. Later water cuts and floor edits can change what the player finds there. For a cold return check the first requested area against the predicted column, then compare the approved location with the actual landing. A dry prediction alone gives no permission to cross.

On a fresh contact shortly after a timeout, Compat can move a previously delayed area to the front of the same prediction sweep. The current reach and chunk allowance still apply. Reloading the policy clears that preference. Test both the initial crossing and an explicit step out and back in when reviewing cold loads.

With the selected settings, check the center prediction and up to three offsets at 16, 32 and 64 blocks. They share the 24-preview limit. A personal crossing has 600 ticks when the island center starts unloaded and 100 ticks when it starts loaded. Operator trips have 100 ticks. The deadline includes provider work, queue time, and all terrain requests. On builds that defer predictions, a cancellation may retire the search before the first ticket. Check that no later result moves the player. In the server observer, compare the pending ticks in `preparation` with the first requested chunk. Keep the same deadline across provider work and all additional areas. Keep the [native spawn test](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#native-spawn-and-personal-status) separate from checks that load the island before entry. Only live support, clearance and occupant checks can confirm a landing.

Use the paired Compat spawn checker with `--require-on-miss --require-exterior --require-drainage-window --require-sink-climate --require-timeout-advice` on a fresh arrival trace with sink observations enabled. Check private replies during the hold and after stepping clear. A retry reminder only describes a preference for the next search. Omit the advice flag for earlier pairs that lack these observations. When a prediction misses and another candidate remains, the server can queue that candidate on the same tick. Compare both reports and the original marker with the same landing policy. Set `preparationTicks` in the spawn fixture to match the initial center state. Verify the first pending sample and every countdown step, including area changes. Slow terrain generation never resets the timer.

For construction 8, pass the verified seed 42 spatial pair to the spawn checker with `--wall-tanks SPATIAL_WRITE SPATIAL_READ`. Use the same profile in both journey fixtures. Add `--require-octaves` to check the [native comparisons](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#checking-octave-decisions) inside structure fits. Retain any missed return even if the comparison reports fewer samples.

In the [drainage comparison](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#drainage-during-a-family-fit), keep Dynamic Waters and the island settings fixed on both launches. Check the 512-cell window in both processes and retain both gains and losses against the previous 256-cell layout. Count final sink readings once by task and fit number. A single structure task can still be fitting portals at the first deadline and reach mineshafts by the second. Use `--require-drainage` in place of `--require-drainage-window` for the earlier 256-cell observer. Compare climate sampler calls separately from exterior reads. Look for native mouth queries, repeated climate inputs, and zero differences on the fresh comparisons. Omit `--require-sink-climate` for earlier reports without that measurement. Keep both failed contacts even if the worker later finishes. Check the landing against the loaded world before crediting travel.

For a traced island return, the paired check includes `--require-plans`. Compare requests and completed family steps for the same island cell before and after a fresh contact. Compat can serve earlier families while another worker fits later ones. The pack keeps the same landing policy and still requires a safe live destination.

For older traces without drainage counters, use `--require-collisions --require-provider-steps`. It includes the plan checks and compares sampled interior decisions with fresh calculations while fitting structures. Inspect both active and finished families. Compare `avoided` with `computed` to see how many extra height evaluations a single column per slot would have required. Preserve any differences and leave the terrain and landing settings unchanged across both launches. Even a clean comparison needs a separate successful crossing.

Set `reach` in steps of 16 from 0 through 96. A positive value allows the rest of the center chunk. Set `additional_chunks` from 0 through 3. Use zero for both fields to keep only the original center samples. Missing or malformed input also keeps that original search. Neither field changes the visit detector, saved profile or personal facts.

Use Compat's [operator guide](https://github.com/inherent-design/skyweave-compat/blob/main/docs/prison.md) and [runtime contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/prison.md) for actual commands and authority.

Layout and collision are shared. Generated exits require a personal Overworld visit and discovery by walking into the exit. Old authored nodes are inert. Operators can use `/prison exit` at a nearby generated exit with the same personal requirements.

Only players and their carried/equipped gear cross. Set down carried entities and dismount first. No airships, vehicles, companions, or other entities are transported. Normal inventory/grave owners remain authoritative. Current travel may show ordinary loading; there is no seamless-transport acceptance.

## Architectural direction and future scope

Retain the study's compressed prison circulation contrasted with monumental enclosed interiors, repeated local logic, abrupt larger changes, and meaningful vertical exposure. Future routes, closures, contextual nodes, and recoverable fall risk need owner walking review and measured cost. A return trip should become a short learned journey without replacing the airship travel loop.

The main prison must not grant a first island visit. The candidate reads accepted main plans and effective bounds from the active provider. A locator query grants no credit. Missing detection preserves existing records while granting no new visits. Satellite warp ideas remain separate proposals.

Building/village authoring remains independent. Preserve the full-pack test settings when those tests are selected: 12 GiB heap, Generational ZGC, the actual renderer cohort, and GUI scale 5. Personal worlds, LODs, and credentials remain installation-local.

## Verification and delivery

For a construction 8 review, use the [island court fixture](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#island-courts) with the exact Resource Patches JAR from the shared builder. The profile, generator, and dimension inside the archive must agree. Keep the same server configuration and artifact set for a cold reader. Compare the selected upper walks, both faces of the serving counter, all three housing tiers and the radial crossing. In `pairedSurvey`, compare the selected glass ceiling and walk both routes between the Y49 branches. Check the Y55 to Y61 stair and Deco deck against the saved bodies on restart.

For a [connected gallery walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-between-the-galleries), compare the client’s paired crossing coordinates, axis and lower side with `pairedSurvey` from the same profile. Start on the lower gallery, climb six steps, cross the glass floor and industrial iron platform, and return without jumping. Check the DnD finish on the Deco deck and the sight line through both glass faces. Keep missing sprites and movement failures separate in the results.

For the [three-lane review](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-all-three-gallery-lanes), keep both dedicated spatial reports with the same profile. The client walks the center lane and both edge lanes separately. Inspect the stair and deck edges from each approach, then check the two personal replies and the saved corridor on reopen. Use the separate court tour for sky, shader and room coverage.

Use `/prison guide courts <region_x> <region_z> housing` as an operator for local door coordinates. The observer searches accepted island plans for both housing forms and records each exit and its rotation in `housingSurvey`. Walk from each listed exit to the door and follow the rear corridor back to the entrance. Keep the authored room weights unchanged when a small sample lacks a family.

To check the selected room mix, follow the `/prison guide rooms` suggestion for one exit. Use its original X, Y and Z on all three pages. After exact court entry, follow **Entry to hall** to the start of the room routes at Y49. Check six lower doors at Y55, six middle doors at Y85 and five upper doors at Y115.

From the ground hall, take the left stair to maintenance or the right stair to the kitchen. Both routes need the long climb from Y55 to Y85. Select an underlined room and send the suggested command to see every turn. At the doorway, use **Show return route** to retrace the stairs to the ground hall. Use **Hall to entry** on the room page to get back to the arrival spot two blocks from the white exit.

Check both directions and reopen the same save before comparing the directory again. The Compat spatial fixture checks all 17 room paths and one arrival at each exit height with `--prison-spatial-doors` on both processes. Use `--require-hints` with the Compat room evidence checker for the hall walks and each move's hover text. The command reads the saved room policy. Keep occupied worlds on their matching profile and use a new world for changes to room weights.

For the [upper entrance walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-from-the-upper-exit-to-the-ground-hall), compare the seed 42 Survival route with `/prison guide rooms 213 97 726 lower hall` and `/prison guide rooms 213 97 726 lower hall back`. Look for a clear first step down, a visible crossing at Y73 and a recognizable return path from Y49. The walk ends at the original approach, two blocks east of the white exit.

Check the lower room page in the same run. With the player facing south into this court, the left stair starts at 233 49 758 and the right stair at 193 49 758. Look for **Entry to hall**, **Hall to entry**, **Middle** and **Upper** above all six doors in closed chat. Read paired moves from left to right across the vertical bar. Both starting positions and all four stair flights must remain visible in their respective guides. Compare the page and both guides with the dedicated writer and reader for this entrance. Room names in another court can differ.

For the [lower restroom walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-from-the-ground-hall-to-the-lower-restroom), follow the second door on that page. Open the return guide and close chat. Check that the heading reads **Restroom to ground hall** and that the outward page’s **Show return route** link has disappeared. Open chat again to check that both pages and their links are still available.

Check that the left stair leads onto the gallery, the doorway at 249 55 742 opens onto a clear aisle and the bowls face the aisle behind separate partitions. Both tanks should stand against the north wall. Turn around at the first stall and look for two water cauldrons in one continuous quartz counter. Its far end crosses the district boundary at X256. Compare the stall checks at X252 and X256 with the room view. Both approaches need clear headroom, dry footing and a direct sightline from the aisle. The walk checks the far stall from the loaded blocks without moving the player into it. Follow the return directions back up to the white exit. Record the first obstruction or missing model before changing any pack setting.

Open chat on the Y85 landing. Hover over each half of the row that ends the descent at 209 85 710 and turns east. The second hint should start where the first stops. Check that a route link fills the input box and that Escape leaves the command unsent. Compat supplies the chat components. Keep the pack's chat settings unchanged during review.

For a separate [two-player return check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#two-player-prison-return), use a fresh seed 42 fixture and the same construction 7 artifacts. Preserve both 64-block visit margins, the 64-block return search and three additional chunks. The Y97 chamber at `213, 97, 726` must appear in `/prison guide courts 0 2 housing`. The two actors start above its main island at Y918 and Y998. Check that the lower actor earns the visit and the upper actor gains only discovery on contact. On cold reopen, require independent records before either player moves. The second actor must earn a personal visit and land clear of the occupied column. Preserve failures with the original profile and native watchdog settings.

For a separate [discovery check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#discovery-before-a-visit), leave both actors at normal spawn before entry. Use the same visit and landing policies. Check personal discovery across restart and operator recovery to spawn without a visit to the remote island. Keep this result separate from the visit and return test.

Before either player joins, the Y97 journey fixture requests the Overworld center at chunk `106, 363` on a worker. Record the loaded terrain providers, `setup.samples` and the earliest worker exception if generation stalls. The center must complete and the surrounding three-by-three area must be visible before login. Compare the live observations with the saved chunk status after shutdown. Keep this setup check separate from the travel deadline.

The separate Y73 landing race starts at exit `-140, 73, -171` and targets Overworld chunk `-70, -86`. Use the same landing and visit policies, providers and deadlines. Before login check that the center's entity data has loaded and the position actually ticks on both ready samples. If the center request succeeds but login stalls, compare the three holder futures and the five-by-five visibility mask in the Compat setup trace.

In the cold reader another player moves onto the approved landing during the return event. Check the specific island refusal and require a new contact before searching again. Preserve the occupied entry refusal as a separate command check. Compare both reports and the original marker with the Compat `prison_landing_race.py --require-readiness` checker. Every observed entry and return approval requires visible terrain and loaded entity data at its target. A pass here leaves the remote Y97 journey open.

If the center stays at structure starts, keep the same seed, provider set and watchdog. The dedicated journey probe supports `-Dneighbors.probe.prisonJourney.stageTrace=true`. Preserve `setup.generation`, the server log and the complete report for the Compat journey checker with `--require-generation`. A saved radius of two chunks only shows part of the area used for structure references. The trace compares live neighboring holders with native generation tasks. It cannot establish player travel, saved discovery or client behavior on a failed setup.

Earlier dedicated spatial writer/reader checks compared 36 complete chunks, collision, base queries, stair routes, and saved reuse without new noise generation. A prior full DEV reader checked the seven then-existing reference masters, entry/return, and arranged frames. An earlier DEV candidate also reopened the existing spatial review world and completed five arranged views with shaders on and off. The retired yard workflow is not a current feature.

For a construction 7 or 8 generation cost comparison, use the Compat spatial fixture with `--prison-spatial-costs` on both the initial survey and its cold reader. Keep the same preset, resource archive, provider cohort, memory settings and seed. Check the actual selected chunks, lighting and block entity counts on both runs. Retain slow request coordinates and compare them with the route and room samples. The dedicated server measurements leave client meshing and frame times open.

Root currently selects the local candidate declared in its manifest and lock. Replay Studio and Shader Lab retain the separate intake selections. Check their own manifests before use. For a Root client/server review, verify the actual exported Compat and Resource Patches hashes against the candidate handoff. Keep the client’s shader recipes and their compiler identity with that same reviewed export. Use the candidate pair only in an authorized review setup. Public pack delivery follows the normal [release procedure](releasing.md). A source cleanup, build, or successful export does not authorize publication, installation, world changes, or owner acceptance.

## Reflective surfaces

Pair construction 14 with the matching Compat build containing re:flection with its bundled shaders at `assets/reflection/shaders/core/mirror.*`. Keep the mirror block in the Prison namespace. Veil 4.6.0 supplies the alternate camera. Use the server configuration `config/reflection-server.toml` to choose `mirrorVisibility` (REFLECTED, SCREEN, or SOLID). Each player can restrict visibility further and adjust depth, refresh rate, resolution, and frame-dependent backoff in **re:flection → Mirrors**. Save to apply immediately. The client setting `reflectionDepth` counts the first reflection (1–16, default 8). Deeper images update in stages. Red and blue fade to zero at the configured final reflection. With Iris, the main view retains the shader pack while the reflected camera uses Minecraft lighting. SCREEN uses visible pixels only. SOLID leaves the opaque block in place. No chunk or entity tracking ranges change.
