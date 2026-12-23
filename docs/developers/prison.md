# Prison dimension

The pack selects an alpha, shared protected spatial labyrinth through the content module bundled with Skyweave: Compatibility Patches. Operator entry and personal return-node testing remain available. Revision 3 adds experimental walk-in exits for accepted main islands. Natural entrances, seamless effects, and the complete architectural grammar remain future work.

Earlier foundation/authored generators, the weighted/WFC experiment, and template-yard capture, preview, guide, and assembly tooling are retired. Axiom remains an independent building tool; placing or editing blocks does not alter procedural generation.

## Operator return

Use `/prison enter` from a stable floor. Inside, `/prison exit` returns to your own saved position and facing after a safety check. A blocked landing preserves the return across retries and restarts. A successful return clears it. The entry record is separate from node bindings and visits. `/prison status`, `/prison visits`, and `/prison cancel` concern only the caller. All commands also work under `/skyweave prison`.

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

New review worlds select `skyweave_prison:court_network` at layout revision 3. Use a matching experimental Compat build on both sides. This branch selects a frozen local Compat candidate for that codec. Obtain the exact producer handoff, copy its verified JAR to the ignored project-relative path declared in `empack.yml`, and compare its SHA-256 with the declared digest before running `empack sync --materialize --yes`. The local file is an additional build input; Git alone does not supply it. Keep occupied worlds with their recorded profiles and matching content. Never replace a generation marker to make a different layout load.

The construction settings weight reference and monumental courts, leaving the remaining percentage for tall courts. Adjust the floor light interval from 6 to 12 blocks. DnD sheet metal trims the guard walls, and the crossing uses native Deco platforms. Construction versions 2 through 8 place Cookery oak tables and stoves, white Refurbished sanitation, and oak desks in the room bands. Version 1 retains the unfurnished court. Use a new disposable world to compare these versions.

The current source selects construction version 8. It keeps the room locations, supply rolls and crossing weights of version 7. In a new world the white toilet tanks sit against the rear walls of restroom stalls and isolation cells. The provider's direction points toward the tank. Do not rotate fixtures in a saved world or replace its profile marker.

Use a fresh construction 8 island writer and cold reader before a new restroom walk. Check that the reported `construction7Profile` matches the earlier cohort and differs from the new `profile`. Use the new value as the client's `sourceWorldProfile`. Keep archived version 7 checks with their original content, including any journey fixtures pinned to that profile.

In `construction.node_levels`, `middle_percent` selects a candidate floor at Y72 and `upper_percent` selects Y96. The remaining share uses Y48. The selected weights are 45, 35 and 20 percent respectively. Use positive whole percentages that leave a positive ground share. Short links to neighboring destinations can lower a chamber to keep walking distances within budget. The exit stands one block above its floor. Keep older worlds on their original policy.

In a new review world, list a district with `/prison courts 0 0 housing` and try nearby districts for other heights. Each exit has its own operator entry command. Click the command under the chosen exit, confirm the middle coordinate is 49, 73 or 97 and send it. Check the white block at that location, descend to the ground hall and follow the housing directions. Region-only entry selects the first chamber. Neither listing nor arrival grants discovery or an Overworld visit.

Versions 5 through 8 require `construction.cell_masonry` for the Create small andesite bricks framing cell fronts, dormitory shelves and radial observation booths. Gallery housing has three tiers of cells. Only the middle tier rolls the existing cell cache chance. The other tiers count against the bay limit and add no storage.

Versions 4 through 8 include `construction.galleries`. Create cut andesite brick piers and industrial iron beams frame the upper galleries. Oak slabs form passive benches. All three IDs are part of the saved profile. Keep earlier profiles with their matching generators.

Versions 3 through 8 require `construction.routes`. `edge_spread` sets the maximum lateral offset of a shared regional crossing in blocks (8 to 40, selected 32). `raised_percent` selects a possible parallel stair crossing where both flights fit (selected 70). `upper_crossing_percent` selects a second link between the accommodation wings at Y114 (selected 50). Both percentages accept 0 through 100. The lower Y84 link and ground routes remain present. Use `scripts/prison_spatial.py` to regenerate the profile, generator and dimension after editing. The saved geometry identity includes these settings.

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

Keep the shader program, vertex stage and fragment stage together under `resource-patches/assets/skyweave_prison/shaders/core/night_ceiling.*`. The bundled Prison client supplies a camera-relative position, the view and projection matrices and the inverse viewport dimensions in `SkyPixel`. The vertex stage moves only clip depth. It allows up to half a pixel of backing jitter per axis with a maximum extra bias of 0.000002 in normalized device coordinates. The fragment stage draws a fixed night sky across the received ceiling area.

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

With the selected settings, check the center prediction and up to three offsets at 16, 32 and 64 blocks. They share the 24-preview limit. The 100-tick deadline includes provider work, time in the queue and all terrain requests. On builds that defer predictions, a cancellation may retire the search before the first ticket. Check that no later result moves the player. In the server observer, compare the pending ticks in `preparation` with the first requested chunk. Keep the same deadline across provider work and all additional areas. Keep the [native spawn test](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#native-spawn-and-personal-status) separate from checks that load the island before entry. Only live support, clearance and occupant checks can confirm a landing.

Use the paired Compat spawn checker with `--require-on-miss --require-exterior --require-drainage-window --require-sink-climate --require-timeout-advice` on a fresh arrival trace with sink observations enabled. Check private replies during the hold and after stepping clear. A retry reminder only describes a preference for the next search. Omit the advice flag for earlier pairs that lack these observations. When a prediction misses and another candidate remains, the server can queue that candidate on the same tick. Compare both reports and the original marker with the same landing policy. Keep the 100-tick deadline even when terrain generation is slow.

For construction 8, pass the verified seed 42 spatial pair to the spawn checker with `--wall-tanks SPATIAL_WRITE SPATIAL_READ`. Use the same profile in both journey fixtures. Add `--require-octaves` to check the [native comparisons](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#checking-octave-decisions) inside structure fits. Retain any missed return even if the comparison reports fewer samples.

In the [drainage comparison](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#drainage-during-a-family-fit), keep Dynamic Waters and the island settings fixed on both launches. Check the 512-cell window in both processes and retain both gains and losses against the previous 256-cell layout. Count final sink readings once by task and fit number. A single structure task can still be fitting portals at the first deadline and reach mineshafts by the second. Use `--require-drainage` in place of `--require-drainage-window` for the earlier 256-cell observer. Compare climate sampler calls separately from exterior reads. Look for native mouth queries, repeated climate inputs, and zero differences on the fresh comparisons. Omit `--require-sink-climate` for earlier reports without that measurement. Keep both failed contacts even if the worker later finishes. Check the landing against the loaded world before crediting travel.

For a traced island return, the paired check includes `--require-plans`. Compare requests and completed family steps for the same island cell before and after a fresh contact. Compat can serve earlier families while another worker fits later ones. The pack keeps the same landing policy and still requires a safe live destination.

For older traces without drainage counters, use `--require-collisions --require-provider-steps`. It includes the plan checks and compares sampled interior decisions with fresh calculations while fitting structures. Inspect both active and finished families. Compare `avoided` with `computed` to see how many extra height evaluations a single column per slot would have required. Preserve any differences and leave the terrain and landing settings unchanged across both launches. Even a clean comparison needs a separate successful crossing.

Set `reach` in steps of 16 from 0 through 96. A positive value allows the rest of the center chunk. Set `additional_chunks` from 0 through 3. Use zero for both fields to keep only the original center samples. Missing or malformed input also keeps that original search. Neither field changes the visit detector, saved profile or personal facts.

Use Compat's [operator guide](https://github.com/inherent-design/skyweave-compat/blob/main/docs/prison.md) and [runtime contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/prison.md) for actual commands and authority.

Layout and collision are shared. Generated exits require a personal Overworld visit and discovery by walking into the exit. The older operator-authored nodes retain their separate test flags and landing-based visit checks.

Only players and their carried/equipped gear cross. Set down carried entities and dismount first. No airships, vehicles, companions, or other entities are transported. Normal inventory/grave owners remain authoritative. Current travel may show ordinary loading; there is no seamless-transport acceptance.

## Architectural direction and future scope

Retain the study's compressed prison circulation contrasted with monumental enclosed interiors, repeated local logic, abrupt larger changes, and meaningful vertical exposure. Future routes, closures, contextual nodes, and recoverable fall risk need owner walking review and measured cost. A return trip should become a short learned journey without replacing the airship travel loop.

The main prison must not grant a first island visit. The candidate reads accepted main plans and effective bounds from the active provider. A locator query grants no credit. Missing detection preserves existing records while granting no new visits. Satellite warp ideas remain separate proposals.

Building/village authoring remains independent. Preserve the full-pack test settings when those tests are selected: 12 GiB heap, Generational ZGC, the actual renderer cohort, and GUI scale 5. Personal worlds, LODs, and credentials remain installation-local.

## Verification and delivery

For a construction 8 review, use the [island court fixture](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#island-courts) with the exact Resource Patches JAR from the shared builder. The profile, generator, and dimension inside the archive must agree. Keep the same server configuration and artifact set for a cold reader. Compare the selected upper walks, both faces of the serving counter, all three housing tiers and the radial crossing. In `pairedSurvey`, compare the selected glass ceiling and walk both routes between the Y49 branches. Check the Y55 to Y61 stair and Deco deck against the saved bodies on restart.

For a [connected gallery walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-between-the-galleries), compare the client’s paired crossing coordinates, axis and lower side with `pairedSurvey` from the same profile. Start on the lower gallery, climb six steps, cross the glass floor and industrial iron platform, and return without jumping. Check the DnD finish on the Deco deck and the sight line through both glass faces. Keep missing sprites and movement failures separate in the results.

For the [three-lane review](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-all-three-gallery-lanes), keep both dedicated spatial reports with the same profile. The client walks the center lane and both edge lanes separately. Inspect the stair and deck edges from each approach, then check the two personal replies and the saved corridor on reopen. Use the separate court tour for sky, shader and room coverage.

Use `/prison courts <region_x> <region_z> housing` as an operator for local door coordinates. The observer searches accepted island plans for both housing forms and records each exit and its rotation in `housingSurvey`. Walk from each listed exit to the door and follow the rear corridor back to the entrance. Keep the authored room weights unchanged when a small sample lacks a family.

To check the selected room mix, follow the `/prison rooms` suggestion for one exit. Use its original X, Y and Z on all three pages. After exact court entry, follow **Entry to hall** to the start of the room routes at Y49. Check six lower doors at Y55, six middle doors at Y85 and five upper doors at Y115.

From the ground hall, take the left stair to maintenance or the right stair to the kitchen. Both routes need the long climb from Y55 to Y85. Select an underlined room and send the suggested command to see every turn. At the doorway, use **Show return route** to retrace the stairs to the ground hall. Use **Hall to entry** on the room page to get back to the arrival spot two blocks from the white exit.

Check both directions and reopen the same save before comparing the directory again. The Compat spatial fixture checks all 17 room paths and one arrival at each exit height with `--prison-spatial-doors` on both processes. Use `--require-hints` with the Compat room evidence checker for the hall walks and each move's hover text. The command reads the saved room policy. Keep occupied worlds on their matching profile and use a new world for changes to room weights.

For the [upper entrance walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-from-the-upper-exit-to-the-ground-hall), compare the seed 42 Survival route with `/prison rooms 213 97 726 lower hall` and `/prison rooms 213 97 726 lower hall back`. Look for a clear first step down, a visible crossing at Y73 and a recognizable return path from Y49. The walk ends at the original approach, two blocks east of the white exit.

Check the lower room page in the same run. With the player facing south into this court, the left stair starts at 233 49 758 and the right stair at 193 49 758. Look for **Entry to hall**, **Hall to entry**, **Middle** and **Upper** above all six doors in closed chat. Read paired moves from left to right across the vertical bar. Both starting positions and all four stair flights must remain visible in their respective guides. Compare the page and both guides with the dedicated writer and reader for this entrance. Room names in another court can differ.

For the [lower restroom walk](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/packaged-client.md#walk-from-the-ground-hall-to-the-lower-restroom), follow the second door on that page. Open the return guide and close chat. Check that the heading reads **Restroom to ground hall** and that the outward page’s **Show return route** link has disappeared. Open chat again to check that both pages and their links are still available.

Check that the left stair leads onto the gallery, the doorway at 249 55 742 opens onto a clear aisle and the bowls face the aisle behind separate partitions. Both tanks should stand against the north wall. Turn around at the first stall and look for two water cauldrons in one continuous quartz counter. Its far end crosses the district boundary at X256. Compare the stall checks at X252 and X256 with the room view. Both approaches need clear headroom, dry footing and a direct sightline from the aisle. The walk checks the far stall from the loaded blocks without moving the player into it. Follow the return directions back up to the white exit. Record the first obstruction or missing model before changing any pack setting.

Open chat on the Y85 landing. Hover over each half of the row that ends the descent at 209 85 710 and turns east. The second hint should start where the first stops. Check that a route link fills the input box and that Escape leaves the command unsent. Compat supplies the chat components. Keep the pack's chat settings unchanged during review.

For a separate [two-player return check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#two-player-prison-return), use a fresh seed 42 fixture and the same construction 7 artifacts. Preserve both 64-block visit margins, the 64-block return search and three additional chunks. The Y97 chamber at `213, 97, 726` must appear in `/prison courts 0 2 housing`. The two actors start above its main island at Y918 and Y998. Check that the lower actor earns the visit and the upper actor gains only discovery on contact. On cold reopen, require independent records before either player moves. The second actor must earn a personal visit and land clear of the occupied column. Preserve failures with the original profile and native watchdog settings.

For a separate [discovery check](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/testing/world-generation.md#discovery-before-a-visit), leave both actors at normal spawn before entry. Use the same visit and landing policies. Check personal discovery across restart and operator recovery to spawn without a visit to the remote island. Keep this result separate from the visit and return test.

Before either player joins, the Y97 journey fixture requests the Overworld center at chunk `106, 363` on a worker. Record the loaded terrain providers, `setup.samples` and the earliest worker exception if generation stalls. The center must complete and the surrounding three-by-three area must be visible before login. Compare the live observations with the saved chunk status after shutdown. Keep this setup check separate from the 100-tick travel deadline.

The separate Y73 landing race starts at exit `-140, 73, -171` and targets Overworld chunk `-70, -86`. Use the same landing and visit policies, providers and deadlines. Before login check that the center's entity data has loaded and the position actually ticks on both ready samples. If the center request succeeds but login stalls, compare the three holder futures and the five-by-five visibility mask in the Compat setup trace.

In the cold reader another player moves onto the approved landing during the return event. Check the specific island refusal and require a new contact before searching again. Preserve the occupied entry refusal as a separate command check. Compare both reports and the original marker with the Compat `prison_landing_race.py --require-readiness` checker. Every observed entry and return approval requires visible terrain and loaded entity data at its target. A pass here leaves the remote Y97 journey open.

If the center stays at structure starts, keep the same seed, provider set and watchdog. The dedicated journey probe supports `-Dneighbors.probe.prisonJourney.stageTrace=true`. Preserve `setup.generation`, the server log and the complete report for the Compat journey checker with `--require-generation`. A saved radius of two chunks only shows part of the area used for structure references. The trace compares live neighboring holders with native generation tasks. It cannot establish player travel, saved discovery or client behavior on a failed setup.

Earlier dedicated spatial writer/reader checks compared 36 complete chunks, collision, base queries, stair routes, and saved reuse without new noise generation. A prior full DEV reader checked the seven then-existing reference masters, entry/return, and arranged frames. An earlier DEV candidate also reopened the existing spatial review world and completed five arranged views with shaders on and off. The retired yard workflow is not a current feature.

For a construction 7 or 8 generation cost comparison, use the Compat spatial fixture with `--prison-spatial-costs` on both the initial survey and its cold reader. Keep the same preset, resource archive, provider cohort, memory settings and seed. Check the actual selected chunks, lighting and block entity counts on both runs. Retain slow request coordinates and compare them with the route and room samples. The dedicated server measurements leave client meshing and frame times open.

Root currently selects the local candidate declared in its manifest and lock. Replay Studio and Shader Lab retain their own public Compat selections; this Prison branch does not update those side tools implicitly. For a Root client/server review, verify the actual exported Compat and Resource Patches hashes against the candidate handoff. Keep the client’s shader recipes and their compiler identity with that same reviewed export. Use the candidate pair only in an authorized review setup. Public pack delivery follows the normal [release procedure](releasing.md). A source cleanup, build, or successful export does not authorize publication, installation, world changes, or owner acceptance.
