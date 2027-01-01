# Compatibility constraints

Use this reference to identify the contract affected by an integration change. [Patch maintenance](patches.md) owns update/retirement procedures, the [content inventory](../MODLIST.md) owns selected releases, and [retained observations](verification/integrations.md) keep exact older fixture results.

## Current scope

This branch selects Skyweave Islands revision 95, Dynamic Waters 15.0.1, and a matched local Compat build. The [build guide](build.md#local-island-build) explains which artifacts a clean checkout needs. Keep the public re:form, Lootr: Styled, and Cooking: The Book inputs in the lock. FTB capabilities, construction adapters, and fractional Hoofprint zoom remain available. Loconautics and the general in-world workstation UI remain separate work.

| Integration | Review boundary | Primary owner |
| --- | --- | --- |
| Skyweave / Dynamic Waters / Sable | Generation identity, frames, water queries, and force ownership | [World runtime](world-runtime.md) |
| Iris / Colorwheel / Sodium / Veil | Exact renderer tuple, materials, passes, and shader inputs | [Dependency selection](patches.md#dependency-selection) and [Shader Lab](../../tools/shader-lab/README.md) |
| Cookery / Tavern / Stock-Aid | Recipe policy, inventory custody, actual stations, and shared settings | [Culinary integration](culinary.md) |
| FTB Quests / Teams / Questlog | Authored capability checks, progress, rewards, and legacy content | [Quest authoring](authoring.md) and [team policy](team-world-progress.md) |
| Resource Patches / Visual Patches / Compat | Data/assets versus runtime rendering, culling, and collision | [Resource maintenance](patches.md#visual-patch-boundaries) |
| Input and animation mods | Action eligibility, focus, hands, pose, and renderer authority | [Input ownership](keybinds.md) and [animation compatibility](animation-compatibility.md) |

Player controls and operating procedures stay in the [player guides](../README.md). The sections below preserve integration requirements and known limits; historical pass counts do not qualify the entire selected pack.

## World generation and saved data

### Island water and environment

[World runtime authoring](world-runtime.md) separates the generator, pack data, and integration settings. The [current preset](worldgen.md#skylands-preset) requires a fresh world. Keep the earlier generator and configuration with any existing Sky Archipelago save.

Skyweave adapts Dynamic Waters to island terrain. Lowlands use `DYNAMIC`. An eligible body needs solid support for the channel and banks. A planned route alone cannot establish that a boat will meet water. Check the realized blocks, current, and landing in the same world, including after reopening. See [rivers and ships](worldgen.md#rivers-and-ships) for the available commands.

Skyweave publishes island-relative climate to the client. Check which layer owns a position before interpreting temperature. Block positions, collision, and light stay in world space. Compat maps clouds to about Y469.3 and supplies island sky effects. Shader recipes can handle caves and the void differently. See Compat's [configuration](https://github.com/inherent-design/skyweave-compat/blob/main/docs/configuration.md) and [verification](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/verification.md).

### World generation

Fresh installs pair DH 3.5.0 `SURFACE_THEN_CHUNKS` and `INTERNAL_SERVER` with Turbo 1.7.1, real chunks nearby, two workers, and a 50% duty cycle. Check the effective values on both sides. See [Distant Horizons defaults](../graphics.md#distant-horizons-defaults).

At 12 chunks the automatic DH clip distance differs between the ordinary renderer and an active shader. The current preset selects 0.2 for both. Test first arrival and a fast return separately. Keep the same camera path, resolution, and shader when comparing clip settings. Measure the applied near plane and near mesh readiness on the same frame.

Compare saved chunks against the actual Skyweave generator. A column may contain several islands, water, or a cave. Preserve air gaps and vertical biome changes. SeedGen’s vanilla noise reconstruction cannot supply this terrain.

The [Turbo experiment](../graphics.md#distant-horizons-defaults) pairs DH 3.5.0 with Turbo 1.7.1. Turbo normally delegates Skylands to DH because Skyweave overrides `fillFromNoise`. Skyweave handles only the distant samples of that fallback when both switches select it. Verify that the deployed generator advertises detail 4, that a cancelled tile has no output, and that a saved edit wins at detail zero. Check Prison separately. Leave the native defaults in place during qualification.

Compat compares materials using the destination palette when DH combines sections. With `distant_horizons.parent_material_updates` enabled, an unchanged numeric ID can still signal a changed block. Keep `distant_horizons.sqlite_long_paths` off unless the target Windows files, locking, and reopening have been verified.

The renderer uses a 256-chunk radius with cave culling disabled so island undersides remain visible. Compat supplies per-world cache identities; retain the saved world identity when diagnosing LODs.

### DH multiplayer cache filling

Server LOD availability, client cache coverage and renderer visibility are separate states. DH can retrieve generated server sections without a prior player visit; movement changes nearest-first request priority and native chunks also contribute LODs. Incomplete client coverage is not evidence of a missing server world. Check the handshake, dimension/cache identity, negotiated limits and errors before clearing caches or regenerating terrain. [Player graphics](../graphics.md) owns the troubleshooting sequence.

#### Transfer tuning

Authored endpoints use 2048 KB/s per-player bandwidth, 64 generation/download requests and 100 sync-on-load requests. DH uses the lower negotiated client/server limits. Two workers at 50% duty time, TWO_BLOCKS maximum horizontal detail, a 256-chunk render radius, and progressive refinement are the current playtest profile. This preserves horizon reach while trading detail and completion speed; no equivalent-performance or lower-heap claim is established. The progress overlay is a local preference. A world reset or shader change does not justify silently deleting caches. [Server operation](../server.md) owns pregen.

Island-aware request ordering remains a proposal. It would need conservative occupancy and fairness without changing generated terrain or starving empty-sky requests; no such DH scheduler is claimed here.

### Snow and ground cover

Snow Under Trees 1.21.1-v1.7 is the native NeoForge selection for single-layer snow beneath cold-biome tree canopies, both during generation and snowfall. Simple Snowy Fix 2.2.1 repairs missing snow caps when neighboring chunks' tree leaves are placed later. Its optional `placeSnowOnLeavesUnderLeaves` expansion remains false. These are physical snow placement paths, not leaf-whitening shaders. Common configuration is managed pack policy on both distributions; native client config screens do not make these player-only preferences.

Snow! Real Magic! 12.2.7 with Kiwi 15.8.7 is selected for snowlogging. Both `accumulation.accumulatesDuringSnowfall` and `accumulation.accumulatesDuringSnowstorm` are false. Snow gravity is also disabled. The owner retains falling-snow ice conversion, fall cushioning, and the eight-layer covered-block spawning limit; other native QoL, collision, step, grass-preservation, melting, and overlay defaults remain. Disabling gravity makes falling-snow conversion normally inactive without another falling-snow producer. Its complete native-writer YAML is managed pack gameplay policy, with no added client-preference override.

| Feature | Current selection | Review consequence |
| --- | --- | --- |
| Snowlogging and natural covered-block generation | On | Requested core behavior; plants/fences/slabs/stairs can share snow according to native conversion rules and tags. |
| Snow accumulation in ordinary snowfall / thunderstorms | Off / off | Prevents extra weather-driven layer growth; ordinary single-layer cover and manual placement remain. |
| Blizzard gamerules | Native strength 0 | Off by default; frequency is inert until an operator sets positive strength. No world gamerules are edited. |
| Snow gravity / falling snow turns water sources into ice | Off / on | Falling-snow physics is disabled; ice conversion remains selected for any falling snow produced elsewhere. |
| Fall cushioning / thinner collision | On / on | Retained by the owner for cushioning and easier movement. |
| Step multiplier / maximum increase | 1 / 1 | Native step assistance; retains the mod's movement rules rather than claiming vanilla equivalence. |
| Grass preservation beneath deeper snow | On | Prevents snow cover from killing underlying grass. |
| Snow replacement / scraping / overlay toggle | On | Building and snowball/visual interaction conveniences. |
| Natural melting / warm-biome snow-and-ice melting / never melt | On / off / off | Retains native SRM layer melting and vanilla-style light thresholds, without globally enforcing permanent snow. |
| Covered-block mob spawn layer limit | Maximum 8 | Explicit owner selection; underlying support still has to permit spawning. This does not raise mob caps or spawn-attempt rates. |

Retain the existing island climate authority when adding snow consumers. Compat's optional `snow_real_magic.island_climate` and `snow_under_trees.island_climate` adapters cover the selected providers' direct cold/precipitation consumers, including SRM extra feature placement and cold/melting helpers. They default on for their exact admitted versions and require active `terrain.climate` in an admitted world. Explicit false and foreign-world controls retain native behavior. Simple Snowy Fix uses the existing `Biome.shouldSnow` path and needs no separate adapter. The qualified native controls include warm/cold outcomes, optional-provider and world isolation, and saved reopening; they do not establish every modded tree, stacked surface, or rendered snow scene. Existing misplaced snow is not removed automatically. See [Compat's snow-consumer maintenance](https://github.com/mannie-exe/skyweave-compat/blob/v0.43.3/docs/development/adapters.md#optional-snow-consumers) before updating providers.

On updates, inspect the native feature stage and tree mixin injection points, config writers, optional SRM `Hooks.convert` signature, climate scope, and resource/model owners together. Recheck the source guard against snowing on player-grown trees before widening leaf coverage. SnowyLeavesPlus is not selected: the recorded review found Fabric-only 1.21.1 releases and an author report of fundamental client/server state issues and abandonment. The separate Fabric Snow project is also not selected; its then-current feature list did not describe its older 1.21.1 artifact. These are prior selection findings, not a fresh review of either project's maintenance status.

## Gameplay and machinery

### Omnidirectional Movement

Omnidirectional Movement is client-only in the pack. The selected 1.2-OVERHAUL NeoForge artifact's `omni.mixins.json:LivingEntityMixin` references `net.minecraft.client.player.LocalPlayer::input` in a common mixin, which fails dedicated-server startup when the JAR is installed there. Its movement methods guard for the local client player; the released class inventory and initialization expose no required custom gameplay packet protocol. Client-local `/omni` commands remain available. Provider metadata declares both sides required, so keep the explicit client placement override when updating the dependency and verify the server export.

### Throwable rope connector ranges

Compat's optional `throwable_rope_connector.range_limits` adaptation separates the selected addon’s COMMON preferences from Simulated's loaded SERVER ceiling. It preserves the configured 16/64/128 values during startup and applies the effective ceiling at range reads. An independently observed full-pack server check retains those authored values under ceilings 255, 40, and 0, with unchanged config bytes. This qualifies configuration and native range readers, not projectile flight, multiplayer movement, or distant tracking.

The selected adaptation admits throwable connector 0.4.3 and Simulated 1.3.3. Recheck the original range readers before upgrading either side; disabled behavior remains upstream. Restoring an already-clamped saved preference requires a deliberate owner action. [Historical range controls](verification/integrations.md#throwable-rope-connector-ranges) retain their older lower-ceiling attribution.

### Redstone control

Redstone Link GUI keeps Create's ghost frequencies and personal presets. Open it with an empty hand and Shift + right-click on a frequency slot. The native range remains 24 blocks. Compat checks server permissions and menu identity, projects Sable coordinates and limits relocation to ordinary links within one coordinate frame. Vector-thruster frequency menus remain available; machinery relocation is intentionally refused.

Redstone Additions 1.0.6 owns the gate, wrench, scraping, drop and cutout repairs. Compat scopes the remaining Crossroad feedback read by level and thread. The Redstone Link GUI interaction and relocation guards still apply.

The journal introduces copper scraping and acquiring signal components without claiming a completed circuit or making them mandatory for flight. Existing remote control guidance explains the frequency UI. Recipes remain upstream-owned; scarce materials are not granted through these entries. Recheck the exact dependency pins, resource overrides and [adapter contract](https://github.com/mannie-exe/skyweave-compat/blob/v0.14.0/docs/development/redstone.md) together when upgrading. Remove overlapping repairs after native verification.

<a id="audio-and-death-recovery"></a>

### Analog Audio

Analog Audio's server-owned radio and speaker ranges are 128 blocks. Existing volume, filtering, spatial modes and attenuation remain unchanged; this extends the quieter tail rather than adding a new falloff. Compat's independently gated client timeline adaptation joins the current media position after loading and reconciles standby resumes. It uses the AnalogLib bundled in the selected Analog Audio release, independently of the existing Create registration repair. [Audio acquisition](patches.md#analog-audio-acquisition) owns the exact tuple and update conditions.

### Death recovery

YiGD 2.0.13 owns recoverable inventory and XP, including the Accessories-equipped Traveler's Backpack and nested contents. Owner-only recovery has no random item loss, key/cost requirement, expiry or teleport feature. XP uses `VANILLA`, with no kept percentage. The Overworld minimum is -127, leaving support space above the pack's -128 build floor; other dimension minima retain their native defaults. Native last-ground placement is enabled while void grave generation stays enabled. This changes the native starting position for airborne deaths, not just void deaths. Existing seeded configurations require deliberate reconciliation during an authorized update; changing the authored default does not change a running installation.

`backpackDeathPlace=false` disables competing backpack placement. Retain `voidProtection=true`: it also protects loose backpack item entities, and YiGD captures the equipped item through Accessories. The backpack's native grave-mod detection avoids separate death placement; disabling item protections is unnecessary. Carry On's existing `yigd:*` exclusion keeps graves out of its pickup path.

Compat's optional Sable/YiGD adapter stores construct-placement metadata in the same YiGD record. It refreshes the player’s verified deck anchor while grounded on a construct, places graves in real plots, and projects tracking through the current construct pose. Its bounded fallback uses that deck point’s saved world position, not the player’s first non-construct embark position or the construct’s assembly location. No contents are duplicated. Temporary unloading differs from construct removal. Spawn protection and the adapter's cancellable placement event are checked; compatibility with every external claims mod is not established. See the maintained [recovery contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/recovery.md) and [audio boundary](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/audio.md) before upgrading their dependencies.

### Create Radars

The selected Radars release owns the reviewed connected-sublevel behavior; no parallel Compat implementation was added for that upstream migration. The [joined/removed body observation](verification/integrations.md#create-radars-connected-sublevels) records the exact RWR/chaff/large-body subjects and renderer context. Recheck those consumers with their actual Sable and renderer inputs on an update rather than inferring them from startup.

### Conditional block drops

Resource Patches guards 273 reviewed block self-drop tables with NeoForge's native `item_exists` condition: 256 Design n' Decor Dye Depot palette tables, 16 Create Connected Dye Depot catalysts, and Analog Audio's stale `speaker` table. The selected artifacts ship these tables even when their referenced items are unregistered. Missing items now skip table decoding; no new item, block, dependency, drop, or saved-data conversion is introduced.

`authoring/conditional-block-loot.json` owns the exact item families. The resource builder independently generates their original self-drop payloads, preserving rolls, explosion conditions, and random-sequence IDs, and adds only the registration gate. It refuses to replace a separately authored table. Resource Patches loads after the affected providers so its conditions win. Reconcile this catalogue with exact upstream resources when those providers change; do not extend it to unrelated loot failures.

### Carry On machinery

Carry On 2.2.6.13 handles empty-hand pickup before native block use. A successful pickup removes the block entity and block; it does not run Sable's assembly-move callbacks. Coordinate-bearing links and native sneak interactions therefore need separate review from ordinary inventories.

The common blacklist references `#create_skyweave:carry_on_restricted`, owned by the Skyweave: Resource Patches JAR. Carry On supports [tag-based exclusions](https://github.com/Tschipp/CarryOn/wiki/Black---and-Whitelist-Config). Its optional block IDs cover these reviewed families:

| Content | Restricted parts |
| --- | --- |
| Simulated | Assembler, swivel bearing and plate, merging glue, rope winch/connector, docking connector, torsion spring and spring |
| Absolute Kinematics | Hinges, ball joints and their paired parts |
| Transmission & Linkage | All eight linked machinery/auxiliary blocks, including heads, regulator and conversion bearing |
| Linear Bearing | Bearing/carriage, magnetic port, torsional anchor and gyroscopic gearbox |
| Aerocables | The two cable endpoint blocks |
| Aeroworks | Control Desk, Control Stand, both Copycat variants and Joystick |

Carry On configuration is managed in `empack.bindings.yml`. Its authored `blacklist.forbiddenTiles` includes `#create_skyweave:carry_on_restricted`; an edited installation must reconcile that reference deliberately while preserving other settings. Replacing only the resource JAR cannot add a missing config reference. Restart after a reconciled configuration change; managed ownership does not authorize silent replacement of edited files.

Keep the upstream Create/Copycats, protected-container, grave and entity exclusions. Backpacks were already excluded by the loaded rules; no duplicate namespace rule was needed. Ordinary chests, barrels and furnaces remain carryable. The Linear Bearing redstone converter also remains eligible. Other Simulated controls, Aeroworks' gyroscope and servos, Power Grid networks and modded inventories need individual evidence before changing their rules; a block entity alone is not a reason for exclusion.

Aeroworks 1.5.0's five excluded controls share `ConsoleBlock`, including its Shift-right-click configuration and active-user handling. Joystick and both Copycat variants inherit that same interaction boundary. The added exclusions are source-reviewed; they have not had a new native pickup comparison.

On Carry On updates, review event priority, list/tag matching and block-entity serialization/removal order. On machinery updates, review assembly callbacks, paired block cleanup and native sneak-use before changing this tag. Check both native refusal and an unaffected carryable object; do not infer safety solely from a blacklist string or a registry ID.

### Transmission & Linkage

Transmission & Linkage uses Compat's optional interaction and Jade adapters. Visible rods disconnect by sneak-using a Create wrench, rather than ordinary attacks. Server checks protect endpoint/settings edits and resolved binding selections; Jade reports actual link, actuator and extra kinetic output state. The [adapter reference](https://github.com/mannie-exe/skyweave-compat/blob/v0.11.1/docs/development/transmission-linkage.md) owns exact pins, protection limits and update/removal procedures.

Both upstream actuator types can move without an external supply; the pack applies no recipe, power-limit, or mass change. Stock link lengths avoid the known enlarged-range visual cap. [The retained controls](verification/integrations.md#transmission--linkage) do not establish a balanced self-powered loop or arbitrary articulated craft.

### Linear Bearing

Linear Bearing and Linear Bearings Fix use Compat's optional carriage, transmission, and gyro adapters. The companion owns dedicated startup and bubble-gum loot; Compat suppresses its overlapping bootstrap repair. Keep the companion while the provider declares it required.

The guide remains passive, with a redstone brake capturing its current relative pose. Magnetic and spring links are native Create network edges, including real load and stalling. The gyro is an angular-rate signal with zero stress capacity. Checked assembly and aligned empty-hand recovery preserve cargo and refuse occupied destinations. No recipes, weights or hidden actuator are added.

[Machinery evidence](verification/integrations.md#linear-bearing) retains the tested assembly, motion, recovery, and reload subjects. Old injected-source network saves and arbitrary foreign assembly failures are not qualified by that record.

### Articulated joints and machinery guidance

Absolute Kinematics 1.0.1 adds hinges and ball joints on both sides. Its exact CurseForge CDN URL is digest-pinned because a CurseForge API key is not configured; its JAR metadata omits Create, Sable and Simulated requirements. Keep its Create, Sable, and Aeronautics/Simulated providers together; the selected Aeronautics bundle is 1.3.3. Both joints retain native mass 1.0, with no pack recipe or weight adjustment. The retained physical fixture used the earlier Simulated 1.3.2 assembly; it does not requalify the successor bundle or large articulated craft.

Compat's `linear_bearing.ponder` and `linear_bearing.jade` switches add machinery tutorials and server-backed inspection. The shared Resource Patches assets supply English names for internal carriage blocks and corrects the gyro acquisition advancement's old stabilization claim. Guidance does not add another drive or progression gate. The mod's [machinery reference](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/linear-bearing.md#ponder-and-jade) owns registration, optional loading and update procedures.

### Sable Beyond and Kaleidoscope

The selected NeoForge integrations are Sable Beyond 0.5.0, Kaleidoscope Cookery 1.7.0, and Kaleidoscope Tavern 1.2.0. empack pins the exact runtime releases on both sides. Explicit primary-file bindings omit Cookery/Tavern source JARs from runtime and exports. Sable 2.0.6 and Create 6.0.10 remain unchanged. Cookery and Tavern require no additional gameplay mod; KubeJS is an optional Cookery integration and is not added.

[Culinary integration](culinary.md) owns ordinary wheat flour/dough interoperability, preferred Cookery dough outputs, recipe discovery, the disabled one-flesh drying shortcut, and new Screwdriver effect grants. The managed Tavern `tavern.InfiniteLavaFromTap=false` prevents renewable cauldron lava filling while retaining Molotov production and other native taps. Cookery's Satiated Shield and the other food/drink effects remain available for gameplay testing. The culinary guide owns the disabled animal millstone acquisition/routes, their two Create replacements, and the retained tray policies. Honey yield, dragon-head tapping, and existing serialized Upside Down effects remain separate runtime questions; recipe data does not reset those states. The selected Cookery custody adapters retain their own scope in the culinary guide.

Sable Beyond's default-on features include cross-sublevel fire/lava behavior, flowing-fluid forces, encased-fan forces, mechanical-arm target handling and powered-water-wheel propulsion. Entity mass, dynamic stored-content mass and optional inverted-basin behaviors are off by default. These switches do not disable its separately authored per-position mass overrides; do not assume disabling automatic stored-fluid mass clears previously saved custom masses. Ordinary Copycats remain facades with native base mass and the pack's existing classifications.

#### Sable ownership and release checks

Prefer Beyond for equivalent or better functionality. Retire only the replaced Compat producer after comparing the exact versions and behavior; retain independent island/frame repairs. The current ownership comparison is:

| Behavior | Owner and adoption boundary |
| --- | --- |
| Cross-sublevel arms, fan forces, fire/lava interaction and powered-wheel propulsion | Beyond supplies these; no corresponding Compat implementation was found to retire. Review other native Create/Sable/addon hooks on the same action before adding a repair. |
| Fluid forces on constructs | Beyond and Compat/Dynamic Waters have overlapping inputs. Beyond calls `FluidState.getFlow`, which reaches Dynamic Waters' flow mixin and Compat's island-flow context. A hydrology current can therefore feed Beyond's point-force producer and Compat's `IslandWaterShips` impulse producer. Separate callbacks do not establish separate currents. |
| Dedicated-server water-container lookup and sublevel/global projections | Compat repairs these independently of its current impulse. Removing the whole `dynamic_waters.sable_currents` adaptation also removes those repairs and can restore the upstream dedicated-server reflection failure. Split producer ownership from these bridges before retiring the impulse. |
| Island temperature, altitude pressure, lighting, distant rendering, grave recovery and static material classifications | Existing owners remain. Beyond's automatic mass and fluid-force features do not replace these contracts. |

The proposed force handoff is to let Beyond supply the physical force and suppress the competing Dynamic Waters/Compat producer, retaining needed flow queries and frame/server bridges. This is a design direction, not implemented retirement or proof of equivalent motion. Qualify both producers separately and together on actual wet constructs, then verify the handoff, explicit disable/absence, ordinary worlds and marked island worlds. Include yaw/tilt, saved/reopened constructs, dry/unloaded water, native flow overrides, genuine hull contact versus fluid inside a hollow envelope, current direction/magnitude and force cost. Check the actual consumer's frame convention: Beyond's queued point forces and Compat's rigid-body impulse use different APIs, so copying an inverse rotation between them is not a valid repair by itself.

Beyond samples a transformed plot AABB rather than exact hull contact. Its `MAX_SAMPLES_PER_SUBLEVEL=512` chooses a stride; mandatory endpoint sampling and uneven dimensions mean it is not a hard sample-count cap. Each sample can also invoke the Dynamic Waters/Compat flow path. Measure actual callback counts and cost before advertising a bound or assuming void-heavy worlds make this negligible. Upstream reports water-wheel breakage against opposing flow and incomplete cross-sublevel cannon-arm interaction remain separate from this source-confirmed producer overlap.

Cookery adds its own stove/pot/stockpot, chopping, drying, steaming, tea and animal-driven millstone systems, food effects, crops, equipment and placed food. Tavern adds grapes/pressing, staged fermentation, drinks, shaker recipes, taps, display storage, signs and seating. Their block interfaces are already largely in-world; neither requires a general GUI replacement to use its workstations. Acquisition/production review remains with the Atlas and [equipment register](equipment.md). New crop/vine availability depends on actual native features/biomes; their presence does not prove useful island acquisition or moving-craft operation.

The selected Cookery millstone exposes a confirmed source contract defect: simulated insertion reports the whole matching stack accepted, whereas commit takes at most eight and mutates its caller-owned stack. Upstream reports AE2 duplication; that is not reproduction in this pack. The insertion repair was shipped in [Compat 0.42.1](https://github.com/mannie-exe/skyweave-compat/releases/tag/v0.42.1), and remains in the selected Compat release. The selected optional `kaleidoscope_cookery.millstone_insertion` repair defaults on for exactly `1.7.0-neoforge+mc1.21.1`; the original 1.6.0 record is historical rather than its current guard. No extra pack switch is needed. The original capability/helper and processing controls recorded the older defects, acceptance limits, caller/component retention, occupied/invalid refusal, and wheat-to-flour processing. Keep their original artifact attribution; they do not establish AE2 behavior or whole-pack exploit freedom for every successor. Recheck exact native capacity, recipe/output/busy controls, caller immutability and item conservation when updating either side. Rice/container loss, reported table culling, oil-pot behavior and moving-seat issues remain separate; the millstone adaptation must not silently claim to repair them.

#### In-world presentation adapters

Diegesis is installed for Stock-Aid's cookbook. Hands-On Vanilla and a general Cookery/Tavern station presentation remain candidates; this does not make their custom block inventories menu-backed automatically. Hands-On Vanilla's menu-backed stations present existing native menu slots; Cookery's pots and Tavern's barrels primarily use custom block-entity actions instead. Merely listing their blocks under a vanilla station would give the wrong slots, actions or authority. A useful first trial is an optional camera/hover presentation that retains their normal server block-use path. A fuller Diegesis station needs a server-authoritative adapter to the existing `IPot`, `IStockpot`, `IMillstone`, `IBarrel` or `IPressingTub` authority, with original recipes/custody and one backing inventory, rather than a duplicate scene inventory.

Diegesis distinguishes client-only visual state, menu-backed authority and server-backed stations. Client-only visuals cannot safely become an alternative inventory or fluid authority. A future bridge must verify actual item quantities/components, reach, ownership, target removal/unload, concurrent users and native rejection; keep native use as a fallback. Moving Sable stations additionally need frame-correct camera, rays, distance and attachments. Both Kaleidoscope projects have upstream reports of seats losing riders on moving constructs; a presentation adapter does not fix riding physics.

Their inspected player-render hooks only hide the player for specific gameplay states (Cookery trash-can hiding and Tavern grass-stealth effect); they do not replace the player animation skeleton. Native player rendering and individual item fitting remain separate concerns; the Punchy/Moves stack is preserved on punched-3D. Follow the [animation contract](animation-compatibility.md) for native hands, both display contexts, special item use and shader checks; no blanket blacklist or animation bridge is installed by this trial. Cookery also observes the existing crouch key during its Flatulence effect, consumes a click and adds upward motion. Treat this as a contextual gameplay overlap to qualify, not a new keymapping or a modifier repair already supplied by Compat.

When updating these mods, review their exact mixins, Sable/Create APIs, default configs, common/client separation, tags/recipes, registry-driven acquisition and upstream issues together. Keep the native resources intact and retire only adaptations that upstream actually replaces. Source code and resource licenses differ for Kaleidoscope; do not treat source redistribution terms as permission for extracted artwork.

## Menus and map tools

### Recipe-viewer configuration

JEI 19.76.1.484 uses MezzConfig for its settings and the separate MezzConfig GUI for its configuration screen. The core library's standalone JAR does not contain that screen. Keep the GUI as an explicit client dependency: otherwise recipe pages can work while JEI has no configuration entry. The GUI's optional provider metadata does not establish that the desired settings interface is present.

### Shader search and creative flight

The client includes Iris & Oculus Search and Flyspeed. The [content inventory](../MODLIST.md) records selected versions; their resource and input responsibilities remain separate.

Iris Search adds shader-option and shader-pack filtering to Iris's existing screens. It complements Controlling/Searchables, which serve keybindings and other supported interfaces; it does not replace shader generation, the Compat configuration search, or replay/environment controls. The exact JAR targets Iris menu/list/navigation widgets, preserves search state across screen rebuilds, and clears incompatible preserved state when the shader pack changes. Its inspected option-list constructor and shadow fields match the pinned Iris 1.8.14-beta.1 API. No new gameplay key mapping is registered. Actual filtering, focus, translated labels, resize/reload behavior, and interaction with other screen hooks still need a native client check; source/API inspection is not that check.

Flyspeed is the exact public Fabric artifact loaded through the existing Connector/FFAPI stack, selected by URL and content digests because this pack uses NeoForge. Connector's packaged Fabric Loader version is 0.19.3, satisfying Flyspeed's declared minimum 0.16.14. Do not add the Fabric loader or a second Fabric API. Its client initializer registers only `/flyspeed <multiplier>` with an accepted range of **0–500**, writes `multiplier * 0.05` to the local player's flying-speed ability, and calls the native abilities update. The released JAR has no Ctrl+scroll or P-reset implementation despite the project description; no keyboard remap is needed. `/flyspeed 1` restores the vanilla base value. No persistence or new configuration is implemented in this artifact; reconnects or ability updates may replace the value.

This is a creative/spectator movement utility, not survival flight, wingsuit physics, or a server permission/speed-limit bypass. No matching `/flyspeed` command or vanilla flying-speed writer was found in the reviewed Compat source. Flashback can independently replace replay-camera flight speed through its enhanced-flight settings, and CMDCam paths have their own movement owner. Flyspeed therefore does not replace those camera controls or change keyframed export speed. High multipliers can outrun chunk delivery or trigger server movement corrections. Both artifacts are absent from dedicated-server deliveries. Exact bytes, metadata, source/API inspection, and packaging checks are retained privately; Connector client loading, command execution, movement, and GUI behavior are not yet natively qualified by this addition.

### Hoofprint zoom

Compat's default-on `hoofprint.zoom` provides a separate positive fractional scale for the admitted Hoofprint/Surveyor/Connector stack. It changes map projection and controls, not terrain generation or discovery. Do not try to extend upstream scrolling by forcing `defaultScale` below its declared -1..10 range.

**Maps → Hoofprint → Map zoom** edits `config/skyweave/skyweave_compat-hoofprint.json`. Defaults are 1/8..32 display pixels per block, initial 1/8, and a 1.25 multiplicative scroll step. Initial zero uses Hoofprint's original opening scale. Endpoints must be finite, positive, and within 1/64..128; initial must be zero or within the interval, and step must be within 1.01..2.

Save or explicit Reload updates an open map's bounds/step without recentering; initial zoom affects a new view. Invalid external files retain the last valid settings. Scrolling anchors the world point under the pointer. Resize/reopen retain a view within the same connection; a new connection uses opening defaults. Wider views can draw more stored region textures and markers and need representative performance checks.

[The adapter reference](https://github.com/mannie-exe/skyweave-compat/blob/v0.48.0/docs/development/hoofprint.md) owns mapped methods, version guards, pointer math, dimension ratios, and verification requirements. The [earlier upstream inspection](verification/integrations.md#hoofprint-upstream-zoom) explains why the original integer preference alone could not extend range. It is not the status of the implemented adapter.

### Controls and resource packs

Better Climbing, Ping Wheel, Easy Anvils, Easy Magic and Inventory Totem ship on both sides. Camera/UI/rendering mods and resource packs are client-only. EMF/ETF support Fresh Animations; Puzzles Lib, Collective and Searchables satisfy the corresponding dependencies. Exact selections are in [MODLIST](../MODLIST.md).

| Domain | Authored choice |
| --- | --- |
| Flight camera | Elytra retain vanilla steering and firework propulsion. Better Third Person's independent elytra camera stays off. |
| Inventory movement | Preserve sneaking and prevent dismounting. Text focus disables movement. Unknown screens default off; books, advancements and all Ponder browsing views also disable movement. EMI/JEI compatibility modules remain enabled. |
| Communication | Ping Wheel keeps its range, channel and rate-limit defaults, with ten-second markers and 50% volume. Chat Heads retains its defaults. |
| Tooltips | Keep durability/enchantment information, omit extra blank-line spacing. Shulker Box Tooltip retains its native preview defaults. |
| Workstations | Easy Anvils selects a 25% matching-item durability bonus, zero repair fees, and free renaming. Enchantment charges remain separate; see the repair adapter below. Easy Magic shows all enchantments while retaining paid rerolls. Do not disable old vanilla workstations. |
| Visual resources | Use the current selection and ordering in [Graphics](../graphics.md#resource-packs). Retain EMF/ETF defaults. Existing options remain seed-managed; explicit syncs update only the reviewed selection. |

Easy Anvils' matching-item bonus adds 25% of maximum durability to the two inputs' remaining durability, capped at full, and consumes the donor. Material repair amount and enchantment pricing remain unchanged. Both repair fee settings are zero, `free_renames` remains `ALL_ITEMS`, and pure maintenance ignores prior-work penalties. In the selected Easy Anvils version, the zero-total-cost result guard can clear a valid repair unless the name also changed. The selected Compat's optional `easyanvils.zero_cost_repairs` correction retains valid repairs only when durability improves; invalid/no-op inputs, consumption, native renames, and paid enchantment transfers retain their rules. Arranged native server-menu controls passed; physical full-pack review remains separate. Dedicated-server settings govern multiplayer rules; source choices alone do not update existing installations.

Creative-flight inventory sneaking uses InvMove's `MaintainWhilePressed`: descent already active when the screen opens continues until the sneak key is released. A fresh Shift press inside the screen does not start descent, so Shift-clicking items does not move the flying player down. Ordinary inventory sneaking remains `Maintain` for edge protection. This policy is source-reviewed for held sneak; toggle-sneak behavior and a new native flight check remain separate verification. Existing installations retain their seeded config until explicitly updated.

InvMove 0.9.3 applies this flight policy in its held-sneak path. Toggle crouch uses a separate path, so it needs its own native check before claiming the same protection. Its key polling refreshes keyboard key-symbol bindings, not mouse or scan-code bindings. Text-focus protection covers vanilla edit boxes, recipe-book search and supported integrations; arbitrary nested mod widgets are not covered by that inspection alone. Ctrl/sprint, Space/jump and passenger dismount behavior also need separate checks when changing bindings or adding interactive screens.

Better Climbing and Inventory Totem expose no generated tuning file in this version. Their native behavior is retained. InvMoveCompats and Ping Wheel are published as beta builds; InvMoveCompats' `1.21.8` filename covers 1.21.1 according to both its version metadata and native loader range.

[Control observations](verification/integrations.md#controls-and-resource-packs) keep their original dependency and world fixtures. They do not establish all future screens, toggled sneak paths, moving-ship cameras, or input layouts.

### Lootr: Styled

Lootr: Styled owns runtime Lootr model/artwork adaptation. Visual Patches retains the selected vanilla Fresh Objects + 3D Default composition and emits no Lootr-specific CEM, barrel leaf or texture. Its vanilla composition preserves its donor attribution. The Atlas and relighting editor remain here; `build-lootr-styled-profile.py` exports their permission-pending local profile separately. Runtime adaptation preserves effective source geometry and UVs, with explicit Lootr profile slots above inherited presentation.

The selected public Styled, Compat, and Stock-Aid consumers share one stable re:form installation and admit >=0.6.0 and <0.7.0. The [content inventory](../MODLIST.md) owns exact releases; this admission is not a claim that every later patch was tested. Update the provider/consumers as one coherent assembly. Styled preserves settings format 1, defaults, profile IDs, resource assets, and saved player choices; no reset or migration is required. Its Appearance preview reflects the complete draft, while Profiles auditions remain read-only until explicitly staged. Repeat affected native checks when changing the library or either consumer. Styled's public release qualification covers its four supported initial client front doors. Earlier library integration controls also covered an exact production title-menu cohort and recorded intermittent NeoForge world-unload stalls in isolated fixtures. Those older observations do not establish a cause or fix, and neither set of checks establishes a whole-world or shader matrix.

Settings are explicitly seeded client preferences; local profiles are not distributed. Do not reactivate the old `storage.lootr` visual-pack option or author Lootr profile recipes into the shipping ZIP. Update the addon’s native dependency/ABI checks and repeat its native resource/reload/container tests when changing Lootr, EMF/ETF or Minecraft. Artwork permission and native rendering qualification remain separate.

## Rendering and resources

### Rain audio

Cool Rain Reforged 1.0.2 and Sable Cool Rain 1.0.1 are client-only. They add surface-dependent rain audio and copied-material/Sable surface handling, without recipes, weights or a progression gate. Base rain sounds use the existing Weather volume category. No separate gameplay configuration is registered. The exact release JARs matter: the base mod's current source branch targets a newer weather renderer than the selected Minecraft 1.21.1 release.

Sable already projects plot-coordinate sound distances. Do not add a second conversion based only on a source-space position. The [rain hook observation](verification/integrations.md#rain-audio) is not an audio-balance or moving-ship positioning test.

### Colorwheel

The client selects Colorwheel with Compat's optional rendering adaptations. Explicit placements keep Colorwheel, Iris, Sodium, and generated shader content out of server exports. [Dependency selection](patches.md#dependency-selection) owns the beta renderer tuple, standalone Veil/ImGuiMC constraints, and Iris/Colorwheel/IrisSearch direct-source exception; the [content inventory](../MODLIST.md) records exact selections.

Compat supplies terrain/emission metadata on Sable's direct non-AO model path and releases unused OIT sampler slots when Colorwheel's own renderer guard disables OIT. On the tested Apple driver, the unadapted embedded translucent program failed at `shadowtex0`; the adapted selection renders with the current Complementary/Euphoria configuration unchanged. Do not replace supported OIT allocation or disable shaders to mask that failure.

Review Colorwheel admission against the selected Compat artifact rather than assuming an older adapter accepts a newer release. The playable pack and shader-lab runner use the same verified engine. Keep their exact pins aligned when its shared implementation or recipe schema changes; qualify generated outputs against the playable runtime. Colorwheel's sampler, material and buffer adapters remain separate from the offline shader engine. [Patch maintenance](patches.md) owns their individual update/removal checks.

#### Shader patching

The [shader lab](../../tools/shader-lab/README.md) owns exact inputs, recipe and payload versions, update checks and distribution requirements. It invokes Compat's file-only Java engine for deterministic author builds. Recipients use that same engine before Iris opens the selected shader. empack manages original inputs under `shader-inputs/` and the recipes; finished cached ZIPs are generated locally. Neither plain BSL nor an intermediate Complementary/Euphoria result belongs in the selectable list alongside its final Skyweave result.

The BSL chain combines its shader input, Colorwheel Patcher payload, and Skyweave environment edits. Colorwheel's runtime remains installed; the patcher archive is build input. Complementary/Euphoria combines independently versioned Skyweave Glass material corrections and environment edits. Exact input/output versions belong to the recipe declarations. The glass policy uses texture alpha to distinguish cutout frames from partial-alpha glazing, preserving custom PBR and Create's connected-texture ownership. It does not fix coincident backfaces or pane intersections; those belong to Compat's renderer.

BSL and Complementary consume the world, void, and open-sky signals. The [Photon recipe](../../tools/shader-lab/README.md#island-environment) reads the shared world and Deep Dark uniforms. Foreign worlds, real enclosed rooms, underwater rendering and status effects retain their own paths. Unknown shaderpacks and Photon on unsupported Apple GPUs remain outside native qualification. Review exact historical captures through [verification](verification.md); shader compilation alone does not prove visible materials, occlusion, weather behavior or cross-platform performance.

Compat groups configuration by gameplay system and mod page, with setting anchors and localized search. Rendering → Iris exposes independent text-display/nametag lighting and cast-shadow options; these stable adaptations default on when Iris qualifies. Neutral lighting uses Iris fallback programs for selected text batches; later color grading/exposure can still affect color. Entity-body shading, signs, item/block displays and other text keep their native paths. Custom nametags that bypass Minecraft's base renderer are outside coverage. Review the [rendering contracts](https://github.com/mannie-exe/skyweave-compat/blob/v0.19.0/docs/development/rendering.md#world-text-lighting) when updating Minecraft, Iris or shaders.

The selected Complementary, Euphoria, and Photon sources support Colorwheel directly. The patcher's older Photon 1.3a patch must not be forced onto 1.4. Select the official Photon release rather than an older compatibility fork. Photon also provides DH shaders, but its author does not support Apple GPUs. Its stock settings exceeded this Mac's 16-sampler limit in `deferred4`; that is not evidence of a failure on supported GPUs. Keep the stock GPU limit separate from the GLA and Slipstream path. Check the exact selected archive, sampler bindings, and rendered result after reload on each supported stack.

The Photon preset retains native High lighting, adds block-entity shadows, uses 128-block shadows at 2048 resolution, and disables depth of field/motion blur. It does not override SH Skylight, colored shadows or colored-lighting controls to accommodate macOS. The options were checked against the exact 1.4 sources; the preset has not been GPU-tested on a supported platform. Complementary/Euphoria remains the default. The Skylands recipe raises Photon cloud layers by 286 blocks while retaining the selected cloud type. Compare the [sky and atmospheric passes](../../tools/shader-lab/README.md#island-environment) with the same view in BSL and Complementary.

The lab README owns acquisition, generation and dependency-update procedures. Recheck exact patch contents, output/preset names, Iris/Colorwheel startup, moving geometry and DH when updating either input. Euphoria retains its independent client-side generator; the lab does not replace it.

Sources: [Colorwheel](https://modrinth.com/mod/colorwheel), [Patcher](https://modrinth.com/mod/colorwheel-patcher), [Photon](https://modrinth.com/shader/photon-shader).

### Moving lights

Lamb Lanterns 1.2.0 adds a dedicated Curios `lantern` slot for vanilla and soul lanterns. Install it on both sides; the existing LambDynamicLights owns client illumination. Its equipped renderer uses the active hanging block model, so Luminous Lanterns remains the resource owner. Keep native position defaults; no extra client config is distributed. Source review identifies render-driven pendulum updates, missing pendulum-state cleanup, and an Iris offhand-light substitution that need separate qualification. Addition does not claim those issues repaired or every player pose/shader combination verified. A disposable minimum dedicated-server boot passes with the selected Curios/Accessories stack, frozen Compat candidate, and the pack's existing Curios-binding adaptation enabled. This establishes server loading, not client geometry or equipped interactions. Portable light does not replace authoritative placed lighting for spawning or block mechanics.

The pack includes client-only Sable Dynamic Lights 2.0.1 (`vjb0hAWB`) and LambDynamicLights 4.8.11+1.21.1 (`ksaGCvSu`) with Compat's `lighting.lifecycle` and `lighting.sodium` adaptations explicitly enabled. SDL owns moving Create/Sable sources; Compat repairs the selected Sodium lookup, keeps their light client-local and clears source owners across unload/disconnect. No server mod or authoritative lighting change is required. The default-on `c2me.client_light_updates` adaptation separately orders initial light checks after native section-data publication for C2ME/NoTick 0.4.0-alpha.0.124. `lighting.sodium` also preserves opaque zero-light sentinels. The native `ensureChunkCorrectness` default and executor tuning remain unchanged. Qualify the production bootstrap separately from ModDev: their bytecode layouts can differ, and the adapter must preserve one native call, its result and its exception. Requalify packet overlap/replacement, unload, respawn, reconnect, disabled controls and ordinary block/sky values on provider updates; the bounded controls are not sustained wholepack performance evidence.

Lamb's exact universal JAR is URL-pinned because its catalog requires Fabric API even though the artifact bundles a native NeoForge runtime and its supporting libraries. The two retained artifacts match the SHA-256 hashes used in the earlier [Compat lighting checks](https://github.com/mannie-exe/skyweave-compat/blob/v0.8.0/docs/development/lighting.md#artifacts-and-updates). Keep that pair aligned with Compat's exact version guards. Do not add another Fabric API or a competing dynamic-light engine for this integration.

### Distant Sable rendering

Compat supplies independent client distance, opaque-occlusion, and terrain-coverage adaptations for the admitted SSRD/Sable renderer tuple. The selected DH family is stable 3.4.x; its projection bridge adapts SSRD 1.8.8 to the changed DH render-definition argument. Keep each adaptation’s optional dependencies, startup switch, and version checks intact. These hooks do not raise server tracking distance, activate dormant ships, or change terrain generation. [DH maintenance](patches.md#distant-horizons-lifecycle) owns the update checks.

The [distant-construct controls](verification/integrations.md#distant-sable-rendering) cover their named shaders and lifecycle events. Translucent composition, distant block entities/Flywheel, other shaderpacks, and multiplayer visuals remain outside that evidence.

### DH Polygon Fix

DH 3.4 includes the upstream two-integer polygon-mode query. The old exact-3.3.3 DH Polygon Fix addon is removed from this selection and must not be installed beside it. Its [original crash controls](verification/integrations.md#dh-polygon-fix) remain historical evidence; Compat owns the separate supported DH lifecycle and macOS generic-rendering adaptations.

### DH luminous columns

To avoid a glow-lichen tint being extended down a distant terrain column, the authored DH configuration adds `minecraft:glow_lichen` to `ignoredRenderBlockCsv`. Reopening the same fixture and cache removed the stripe and preserved the original stone/fluid materials. This omits lichen from LODs; native lichen, fluids and ordinary foliage tinting remain enabled. It does not delete cached terrain or require a fluid-rendering Mixin.

### Resource interactions

The [construction and marking guide](construction.md) owns the selected Offgrid/Chalk defaults, construction-system candidates, and qualification limits.

Skyweave: Visual Patches composes selected models, textures and animation resources above the retained source packs. Skyweave: Resource Patches owns shared data and supporting translations. Runtime renderer and collision fixes belong to Compat. [Patch maintenance](patches.md) owns exact inputs, generators and coupled update checks; [resource authoring](visual-resources.md) owns browser editing and preview limits. A resource reload or correct browser model alone does not verify in-game collision, block-entity animation, connected textures or shader behavior.

#### Category review world

Use the generated [Debug World](debug-world.md) for native comparisons. It replaces the old hand-reviewed Resource Review fixture. The generator, placement manifest and native probes own coverage; labels and screenshots do not prove every expected state was placed. Keep personal worlds separate from disposable comparisons.

#### Selective model comparisons

Accepted selections and pending resource comparisons live in Atlas authoring and its source manifests. Preserve the chosen per-object resources and explicit review decisions when upgrading a broad source pack. Do not enable an entire candidate pack merely because selected objects passed review.

#### Visual compatibility pass

Review resource inheritance, UVs, render type, animation ownership and resource priority together. Inspect both unchanged controls and touched objects in game. The [historical visual evidence](https://github.com/mannie-exe/create-skyweave/blob/v0.10.0/docs/development/compatibility.md#visual-compatibility-pass) retains the tested objects and exact earlier artifacts.

#### Configurable models

Current defaults use Nautilus for both torch views, file on and pencil off. Native resource-option controls retain the stable file preference and add an independent pencil preference. Five real save/reload combinations exercise unconverted, crafted/placed and interaction-converted crafting tables, retained workbench contents and 64 baked-model coordinate seeds per delivered block state. The default authoring projection matches the native winning blockstate bytes. Accessory presence is deterministic; unrelated base/drawer variants retain their weights and rotations. Existing saved opt-outs remain authoritative. [Patch maintenance](patches.md#workstation-models-and-resource-options) owns the generation and update contract.

The [configurable-model observations](verification/integrations.md#resource-interactions) retain exact ZIPs, controls, and save/reload subjects. They do not qualify every modded state, player preference, or renderer.

### BlueMap model parsing

The optional Skyweave: Compatibility Patches viewer adapter targets BlueMap 5.7 on dedicated servers; see [server webmap](../server.md#webmap). Browser checks on saved tiles confirmed bounded detailed rendering, reduced empty-edge stretching, disable and re-enable behavior, and camera movement across the floating-origin boundary. Coarse sheets remained visible from beneath the islands after the detailed-memory budget was reached; this is a remaining height-field limitation, not fixed 3D LODs.

BlueMap catches up to saved terrain rather than predicting the final pregen area.

The [startup scan](verification/integrations.md#bluemap-model-parsing) records provider model errors from its inspected log; clearing tiles does not repair model JSON and that sample is not every block's visual acceptance.

## Dependency changes and verification

### Dependency update constraints

Minecraft remains 1.21.1. The current preset targets Sky Archipelago 1.4 and its saved generation identity. Keep old saves with their matching generator/config; a provider update is not a terrain migration. [World generation](worldgen.md) owns the preset boundary and [patch maintenance](patches.md) owns coupled updates.

FTB Quests and Teams own the authored capability chapters and shared progress; Questlog retains its legacy content. Update Library, Teams, Quests, Architectury, and the existing authoring pipeline together. This implemented authoring does not establish the deferred team/home policy; [team and world progress](team-world-progress.md) separates those boundaries.

JEI, Reliable EMI, MezzConfig and Aeronautics Covers need joint provider/runtime review: Covers' provider metadata can force an older JEI although its native requirement is optional. Use the exact file-source exceptions and procedure in [patch maintenance](patches.md#file-source-exceptions), then inspect the resolved lock for unintended downgrades before materializing.

### Dependency constraints

[Dependency selection](patches.md#dependency-selection) owns author overrides and their removal conditions. Keep Connector/FFAPI for the selected Fabric interfaces; do not satisfy provider metadata by adding a second loader/API or downgrading a compatible runtime blindly. Published URL projects retain content digests.

Compat owns the former standalone Veil Iris Fix and the selected island/structure adapters. Do not install the retired Veil Iris Fix or Sky Village Neighbors beside it. The resource-only JAR contains no runtime hooks. Carry On Animation Fix and Fresh Details rig repairs retain their independent owners in [animation compatibility](animation-compatibility.md) and [resource maintenance](patches.md#fresh-details-animation-rigs).

[The terrain-color sample](verification/integrations.md#distant-terrain-content) covers ten observed modded blocks, not every structure, machine, ship, or specialized renderer. DH's natural-terrain scope does not require reproducing those detailed renderers.

### Shader verification

The [sampler experiment](verification/integrations.md#shader-sampler-controls) records its exact older shader inputs and hardware. Use [Shader Lab](../../tools/shader-lab/README.md) for current recipe/input declarations and [graphics](../graphics.md#shader-selection) for supported choices. Compile/link success is separate from visible materials, occlusion, dimension behavior, and performance.

### Verification scope

Use [pack verification](verification.md) for tested subjects and [integration observations](verification/integrations.md) for older native fixtures. Their dates, artifacts, disabled/absence controls, and limitations matter: a passing older snapshot is not current whole-pack acceptance.

Choose checks for the change: documentation needs source/command/link checks; configuration needs intended-key and ownership review; dependency/placement changes need all affected exports; rendering changes need supported-shader and lifecycle scenes; generation/physics need disposable saved-world and construct controls. Releases additionally need CI and actual downloaded-asset checks. Record the exact revision, inputs, commands, environment, and outcome.

Survival resource access, structure distributions, moving machinery, acoustics, and complete shader/GPU behavior retain their individual gaps. Keep the unrelated Apple Metal/IOGPU crash report separate from the confirmed polygon-query defect.

### Progression and integration

Hostile Skies automatic raids and departure explosions are disabled; capture is enabled. Delivery Quests uses village destinations, four offers and 120-minute deadlines. It samples search offsets from 500 to 6,000 blocks; the installed mod can select a farther structure. These are structure destinations, not a simulated economy. Parachutist equipment and vanilla Elytra have separate acquisition/repair rules; phantom membranes are not Canopy Assembly or wingsuit ingredients. [Progression](progression.md) owns production/travel policy and remaining checks.

The [patch maintenance guide](patches.md) owns recipe, loot, tag and generation overrides and their update/removal procedures. Almost Unified retains geological ore identity while preferring interchangeable manufactured materials. Questlog mechanics and client integration are owned by [journal definitions](journal.md) and [journal integrations](journal-integrations.md).

## Tracked vehicles and physics elevators

Bits ’n’ Tracks Community Edition 3.1.0 is selected on both client and server, with Create 6.0.10, Sable 2.0.7, Aeronautics Bundle 1.3.3, and Bits n’ Bobs 2.3.5. SubElevators 1.0.0 is selected on both sides with public Compat 0.59.0, carrying its loaded-control guard from the scoped full-pack trial. Its CurseForge relationship list omits native Create/Sable requirements, so provider resolution alone is insufficient. [Executed addon checks](verification/integrations.md#tracked-vehicles-and-physics-elevators) separate those results from wider gameplay and multiplayer coverage.

Bits ’n’ Tracks extends Bits n’ Bobs' flanged-cogwheel chain system with ground-contact tracks, suspension, grip, braking, and load-related stress. Keep Bits n’ Bobs and native force/stress defaults. Its native common configuration disables optional team heads, joke recipes, and their advancements; existing head blocks remain registered. The explicit provider file-role binding installs only the primary runtime JAR, not the published sources JAR. The newer 3.2 alpha's Apple Silicon rendering and physics changes are not part of this stable selection.

The twelve usable flanged cogwheels join the existing Cogwheels REMI family. Industrial belts and tank treads form Vehicle tracks; grousers, suspension pieces, specialist tools, and the single zinc elevator pulley remain individual. Hidden legacy cogwheel blocks are not admitted as ordinary items. These catalog choices change browsing, not acquisition or machinery behavior.

SubElevators creates a real Sable cabin instead of a normal moving Create contraption. Multiple zinc pulleys support its cabin; its physical constraints, contact geometry, and marked-cabin split suppression remain native. This is an alternative machine, not a qualified fix for ordinary rope-pulley rider jitter or bottom-stop disassembly. The implemented Compat loaded-control guard prevents an unloaded floor packet from requesting a chunk while retaining native floor and projected-reach checks. The optional repair admits exactly SubElevators 1.0.0; absent, Off, and unsupported providers retain native behavior. The earlier native trial used its recorded development artifact; the released guard keeps the same source implementation.

The loaded recipe manager resolves the reviewed zinc/iron, andesite machinery, kelp, belt, spring, and suspension inputs. Create's sturdy-sheet chain uses obsidian powder and lava; quartz has existing diorite/prismarine crushing routes. Tank treads require the existing brass/electron-tube Mechanical Crafter tier, whose acquisition remains unchanged. No replacement progression, Nether bypass, or new terrain generation is added.

## Unselected candidates

### Loconautics candidate

[Create: Loconautics 0.1.3BETA](https://www.curseforge.com/minecraft/mc-mods/createloconautics/files/9627028) is reviewed but not selected for installation. Its released metadata accepts the pack's Create 6.0.10, Sable 2.0.6 and Aeronautics-bundled Simulated line. It adds physical train carriages, bogeys, couplers, hoses, controls, gauges and train mail; ordinary Create trains and Sable train assembly have separate enable switches. The public JAR has 86 common and 48 client entries in its main mixin configuration, crossing assembly, storage, tracking, collisions, train movement and rendering. A successful startup would not establish that those transitions preserve a train.

The released JAR confirms three integration concerns:

- `BlockVariantApplyPacket` validates a same-family choice but replaces the held stack with `new ItemStack(chosenItem, count)`, discarding its existing components, including a custom name. A repair needs to preserve applicable shared components without blindly carrying item-specific defaults into another variant.
- Pickers dispatch through `KeyMapping.matches` in raw key events rather than a complete active mapping/modifier check. The defaults include V, Left Alt and a contextual Tab rotation control. Reconcile these with the pack's modifier/focus rules and contextual building/editor controls before adoption; current Moves/Effortless/Power Grid repairs do not cover Loconautics.
- The grab-arm pose hooks vanilla `ItemInHandRenderer.renderPlayerArm`. The preserved branch's Punchy first-person path requires its own comparison; Main retains the native path. Third-person presentation and shaders also remain unqualified.

The released block-entity cache still validates its list through a repeated stream scan. [Upstream performance measurements](https://github.com/Creators-of-Locomotion/Create-Loconautics/issues/229) identify this cost on closely matching Create/Sable versions; the development source inspected during that review contained an optimization absent from the reviewed public JAR. Do not credit development fixes to 0.1.3 or treat those external measurements as this pack's profile.

Other relevant reports are [link-frequency loss during disassembly](https://github.com/Creators-of-Locomotion/Create-Loconautics/issues/122), [Power Grid wire persistence](https://github.com/Creators-of-Locomotion/Create-Loconautics/issues/166), [unloaded train operation](https://github.com/Creators-of-Locomotion/Create-Loconautics/issues/196) and [duplicate bogey collision bodies after unloading](https://github.com/Creators-of-Locomotion/Create-Loconautics/issues/231). These are upstream reports, not pack reproductions; the link report names Lithium/Create/Sable versions present here, but its whole dependency combination has not been qualified. Reported Sophisticated Storage tank duplication is not an installed-pack witness because that mod is absent. Do not generalize it to Traveler's Backpack.

Hold adoption until a bounded comparison establishes assembly/disassembly and save/reopen custody, frequency/wire retention, partial-consist unloading/reloading and appropriate rail/portal behavior. Include actual contents and retained component data, not just a visible locomotive. Beyond and Compat fluid forces can also reach these Sable bodies; train propulsion and external-force handling need inclusion in the existing single-producer review. Static resources/configuration cannot repair that lifecycle or physics boundary. Prefer upstream fixes for train-core behavior and narrow optional Compat adapters for demonstrated integration defects.

The CurseForge add preview proposes separate provider identities for already selected Create, Sable and Aeronautics, then refuses duplicate destinations. Resolve those identities against the existing selections before any eventual installation; do not add another copy or change their versions just to satisfy the preview. No Loconautics native boot or gameplay test has been run for this candidate. Its released `ExperimentalConfig.enabled` returns true outside a production loader, so a later ModDev fixture must distinguish forced experimental admission from production defaults. Code is MIT; artwork has separate reserved rights, so source availability does not authorize copying its models into Resource Patches.

## Historical evidence

### Evidence history

<a id="release-0100"></a> <a id="release-082"></a> <a id="release-080"></a> <a id="release-060"></a> <a id="release-040"></a> <a id="release-023"></a> <a id="shader-assembly-022"></a> <a id="pack-verification-0124"></a> <a id="pack-verification-0123"></a> <a id="journal-adaptation-2026-10-31"></a> <a id="rendering-baseline-2026-10-29"></a> <a id="weight-classification-verification"></a> <a id="analog-audio-release-verification-0119"></a> <a id="release-verification-2026-10-29"></a> <a id="compatibility-fixture"></a> <a id="release-0126-verification"></a>

[Older published records](verification/integrations.md#older-published-compatibility-records) retain version-specific source links. They do not define current operating procedures.
