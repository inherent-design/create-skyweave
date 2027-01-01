# World generation

Use [Skylands intake](skylands-intake.md) to compare a new provider with ordinary Minecraft and the standalone generator. This page records the pack choices.

## Skylands preset

The client selects **Skylands** for new worlds. The server template uses the same preset, `skyweave:islands`. The dimension key stays `minecraft:overworld`. Skyweave supplies its dimension type, terrain, and saved generator settings. Compat supplies Prison and Firelands. Nether and End levels are absent.

[Pack settings](../../authoring/island-settings.json) select `catchments_15_v2` for Dynamic Waters 15.0.1, `island_ores_v1`, and `island_sites_v2`. The common [Dynamic Waters configuration](../../overrides/common/config/dynamicwaters-common.toml) selects dynamic lowland rivers and permits mountain tunnels. Terrain determines valley, gorge, or tunnel for a lowland. Check the [generator rules](worldgen-candidates.md) before changing a saved program. The current playtest profile uses a 2,000-block Voronoi pitch and a `habitat_scale` of 1.25. Pitch changes the layout. The shorter horizontal wavelength affects temperature and humidity independently of continentalness, erosion, and ridges. `relative_temperature` enables island-relative altitude for weather. To check a change, [build from the locked providers](build.md#local-island-build) and compare the settings in a fresh save and after reopening it.

Revision 95 needs a fresh save. Keep older worlds with the pack that created them. The 2,000-block pitch still controls regional cells. `layout.main_spacing` reserves 2,500 blocks horizontally between eligible main centers after the existing clearance check. Larger gaps can remain. Joined seas follow a separate rule. Compare accepted members before attributing a change at one address to climate or shape.

Spring valleys use four arms with three-block drops at narrow spillways. Native and distant views share the mineral bed and rim selection. Check new snow against the supporting habitat, including at cold biome boundaries. Compare the spill openings, dry lips, and receiving pools at block resolution. Equal water height alone does not establish flow. River tunnels follow the natural roof again.

Use matching settings for the generator and Resource Patches. Revision 88 changes the interpolation of upper terrain, the ordinary main profiles, Crescent walls, and the grouping of cut pieces. For a surface comparison, hold the member and sampling stride fixed. Measure the exposed intervals before checking caves or placed blocks.

The pack sets `shore.edge_depth` to one block on Lagoon. The bed can descend to twelve blocks. Its depth varies across the interior. The waterline and dry bank keep their own shapes. For a fixed-depth comparison set `lagoon_edge_depth` to zero in the authoring settings. On mixed fringes, `inner_table_share` moves the first band 78% of the way from its original reference toward the local parent surface. It keeps the piece depth and clearance rules. Set it to zero to compare the standalone height. Rebuild Resource Patches and compare fresh worlds on the same seed.

Compare the uncut body, rim loss, and detached fringe separately. The dry edge control can remove rock even with the fringe off. `fringe.depth_fraction` sizes separate pieces against their parent. The cellular cutter keeps its own taper. The preset keeps tilt at zero, Lagoon and Broken Reef as marine fallbacks, and Open Cove out of selection. Check two solid bodies and the actual air between them before relying on a Stack. An open dry surface can influence climate up to 48 blocks above it.

Prison keeps the courts for merged islands and retained group sites, including dry banks. Their center markers are trim. Only independent mains can provide working exits. Verify the exact member and safe feet in the current world before treating a marker as a destination.

Joined marine sites share one water level. One body can include both shelf and deep water, plus sealed openings. Use the full vertical runs to check water, rock, and air at a structure. Record the same column before and after placement. YUNG’s Better Ocean Monuments can excavate the bed. Check the fluid level at the structure separately from its exposed rock.

Operators can use `/skyweave islands search 24000 origin=joined_water` or `/skyweave islands search 24000 water=springs`. A result describes planned terrain. An island with standing water need not have a Dynamic Waters river.

Ocean ruins and buried treasure need continuous support under each piece on one island member before Minecraft projects them onto the ocean floor. This affects new starts only. Existing structures at the world floor stay in place. Sky Villages can float beside a main island. Their site check needs an eligible main and a supported elevation.

Skyweave excludes ruined portals from placement and discovery. Compat closes the dimension routes. Keep Prison and Firelands independent of these checks.

A retired generator can fail with `Expected regional generation revision 95` followed by `Overworld settings missing`. Restore the original pack and world together. Check the server log even if the process exited successfully.

Resource Patches also copies the loader’s dimension type and changes only its sky effects key to `skyweave:islands`. This lets Compat adjust cloud height without changing the normal Overworld renderer. The same island type identifies the pressure curve for aircraft. At Y 508 the pressure is 1. At Y 680 it is 0.5.

### Customize a new world

Select **Customize** on the World tab to change island distribution, climate, underground biomes, foundations, or island profiles. Apply changes to the pending world. **Save defaults for new worlds** writes a separate generator file at `config/skyweave/skyweave-worldgen-defaults.json`. Keep local defaults out of baseline pack comparisons. A dedicated server can read this file on first creation with the same pack. Reopening uses the saved generator.

**Mods → Skyweave → Configure** changes ice-floe temperature after restart. Use Skyweave: Compatibility Patches for cloud height, fog, and rendering settings.

### Rivers and ships

A standalone lowland course must connect a DW head through nonascending wet faces to an independent receiver or verified spill. Local channel depth alone cannot establish a destination.

The generator can place a river above a deep mineshaft when the channel, banks, and waterfall have enough clearance for the tunnel and its supports. Active entrances and unrecognized pieces still block the reach. A buried mine with no planned exit keeps its underground pieces, but its unused entrance search area can overlap water. A river needs a verified outlet into water or a genuine fall. An inland pool must retain its bed and banks. Keep previous saves on their original generator and provider versions.

Dynamic Waters pushes ships in a current. Sable Beyond still handles ordinary flowing water and lava. Its optional sampling settings in Compat start off.

Operators can use `/locate_river_terrain` to look for river water in loaded chunks within 64 blocks horizontally. Named river searches rely on mainland data. Use `/dynamicwaters reload` without a radius to reload palettes and water plants. Skyweave blocks radius-based regeneration to protect existing terrain.

### Finding a place to start

The generator looks for room to build, pasture, water, a suitable kelp bed, and ore-bearing rock on the nearest eligible satellites. The planner prefers an existing downhill crossing to the main island. If none of the shortlisted routes fits, it can move one satellite closer before the world is generated. Test the actual jump, landing, and return separately. It checks the final floor and headroom before setting the shared spawn. A dry start is possible. A suitable biome gives animals a chance to appear.

With `island_sites_v2`, the pack’s existing [structure families](worldgen-candidates.md) share placement opportunities across each cluster. A witch hut from one set competes with huts from the other. Mines, chambers, and cities use local depth. Sky Villages can float. Ground villages use their own support and street rules.

Strongholds retain their native ring candidates. New worlds require every room to fit inside one island member. Many candidates fall in open sky, so a stronghold can be distant or absent. Earlier `island_sites_v1` worlds keep native stronghold placement. Neither policy changes dimension access.

### Deep Dark islands

A special Deep Dark island has a broken deepslate body, a sculk surface, and a large chamber. Openings in the chamber can lead straight into the void. Sensors, catalysts, and shriekers are sparse. Naturally placed shriekers can summon the Warden. An Ancient City is never guaranteed.

The habitat limits natural plants and passive spawns. Players can still farm and bring animals. An ordinary island can have the Deep Dark biome underground without inheriting these island rules.

With shaders off, a supported Nuit client can draw the Deep Dark layer. With shaders on, the patched BSL and Complementary recipes read the island weight. Skyweave supplies the member bindings and the client resolves the camera. A biome name alone cannot select the sky. Check [Shader Lab's routes](../../tools/shader-lab/README.md#island-environment) on entry, exit and reload.

### Island ore placement

Resource Patches supplies the [ore policy, profiles, and 14 rules](../../resource-patches/packs/island-ores/data/create_skyweave/skyweave/). Compat verifies the resources. Skyweave binds the effective biome entries, replacement tags, and provider switches before the Overworld loads. Keep `skyweave-islands.json` with its world. Restore matching inputs if the recorded settings differ.

The main island’s nominal depth sets the local scale for its family. Reference Y−64 maps to the bottom, Y64 to the plateau, and higher values retain block spacing. Stone grades into deepslate through reference layers 17–24. Native iron and copper noise veins use this same scale. The deep profile raises only placement origins. Negative draws can search at most three nearby positions after a geometry miss. One original slot can start at most one vein. The ordinary diamond and platinum entries get 11 attempts each, and the redstone entries get 6 and 10. Admitted ore roots retain their rock and biome checks and can generate along exposed faces.

## Previous Sky Archipelago profile

The remaining sections describe the earlier `skyweave_compat:islands_v1` profile. Its configuration files, geometry, ore counts, commands, and travel guidance apply to that profile only.

The previous pack used **Skyweave Islands**, preset `skyweave_compat:islands_v1`, from [Skyweave: Compatibility Patches](https://github.com/mannie-exe/skyweave-compat). The manifest pins the installed mod version. Skyweave: Compatibility Patches extends Sky Archipelago 1.4 and is required on both client and server. Ordinary Sky Archipelago presets retain upstream generation with the village-neighbor filter.

The [island generation reference](island-generation.md) inventories biome eligibility, archetypes, descriptor combinations and shaping/placement controls. It separates supported combinations from current selection weights.

Sky Archipelago's common config and the selected legacy `eee` preset apply to ordinary upstream worlds. The legacy preset explicitly keeps rivers disabled. The marked Skyweave preset uses its owned profiles and the Dynamic Waters bridge described below. Removed 1.4 blending, fragmentation and old placement-fallback switches are not retained as inactive controls. The native server config keeps diagnostics off, adaptive caching, crash shielding and serialized structure mutations for parallel generation. World-specific server-config overrides take precedence over installation defaults.

## Terrain

The authored profile is `overrides/common/config/skyweave/skyweave_compat-generation.json`.

| Control | Pack setting | Meaning |
| --- | --- | --- |
| Build range | Y=-128 through 767 | Includes terrain and building space |
| Cluster grid | 2400 blocks, jitter 750 | Cell spacing and bounded center displacement |
| Activation | 0.85 | Candidate activation before biome and clearance rejection |
| Anchor center | Y=200 to 490 | Intersected with the safe band for the selected body |
| Anchor height target | 250 to 400 blocks | Realized height varies with relief and erosion |
| Base anchor radius | 270 to 370 blocks | Before area-preserving elongation; not an exact shoreline |
| Companion radius/orbit | 40 to 110 / 470 to 680 blocks | Relative to the host anchor |
| Companion vertical offset | -60 to +50 blocks | Adjusted to fit the dimension |
| Floor/building clearance | 32 / 200 blocks | Reserved inside the build range |
| Minimum cluster gap | 350 blocks | Complete terrain-density supports, not structures |

Deterministic priority rejects candidates whose complete cluster support bounds would violate the minimum gap. Wider jitter can therefore remove a candidate; it does not allow neighboring clusters to overlap. Grid spacing is not a guaranteed travel distance: shores, companions, biome exclusions and missing clusters affect the actual crossing. The tallest target requires an anchor center of at least Y=338. Sky Archipelago 1.4 owns exterior shaping, rims and erosion; Compat does not retain a second taper implementation. The fresh-world fallback checks generated support and headroom before setting spawn; it does not relocate existing worlds or create a platform.

### Geology and features

Ores, selected underground features, deepslate, classic carvers and cave biomes use an anchor-relative geological frame. Reference Y=-64 maps to its geological bottom and Y=64 to its surface datum. Higher reference positions retain their vertical offset above that datum. Companions share the frame, so thin islands do not receive a complete compressed ore column.

[Island ore rules](authoring.md#island-ore-rules) extend deep placements upward on new saves and allow up to three nearby alternatives for unsuitable origins. Diamond and platinum each get 11 ordinary attempts, redstone gets six ordinary and ten lower attempts. Existing worlds keep their original mapping. Use [the mining guide](../mining.md) for practical levels.

Native vein shapes, replacement rules, and exposure checks remain authoritative. Coverage includes vanilla Overworld ores, Create zinc and striated deposits, and Propulsion platinum. Nether/End generation is unchanged. The selected Compat also restores native large iron/copper veins in the same geological frame, including their raw-ore blocks and associated stone. Ordinary ore features remain separate. No large zinc or platinum veins are added. Temperature uses a separate contributor-relative altitude: `64 + altitudeScale * (worldY - ownerClimateDatum)`. The natural nominal plateau is the datum, so ordinary high islands retain their climate while substantial hills above that datum can cool. Cold biomes stay cold. `skyweave_compat-climate.json` owns altitude scale, bounded air association and underground-depth tuning. Physical collision, light, fluids and world coordinates remain unchanged.

### Interiors and local water

The preset explicitly uses OVERLAP to retain lower island bodies. Cavities are subtracted within each contributing island before surviving rock is combined; one island's hollow cannot erase another island's rock. The native exterior shape remains independent of interior selection. Geological depth uses the original anchor frame, not the thickness of a remaining cavern roof.

`skyweave_compat-interiors.json` selects noise interiors with probability 0.55, hollows with 0.18, and baseline interiors otherwise. These are descriptor choices, not measured percentages of land. The shell is 12 blocks; selected openings can cut through it. Hollows retain rock pillars. Native classic carvers remain enabled. These custom cavities do not import the complete vanilla continental density router.

### Rivers and freezing

`skyweave_compat-rivers.json` disables native Sky Archipelago rivers and lakes. Dynamic Waters 13.1.0 supplies island watersheds through the pinned Compat bridge; lowland mode remains `VANILLA` and mountain tunnels are disabled. Global ocean remains disabled. Rejected cuts retain inert heights, supported shallower beds keep lakes coherent over cave roofs, and generated channels stop before detached fragments. Native ocean habitats retain their own beds and seals. Existing chunks are not repaired automatically; the changed generation identity requires a fresh marked world. [Compatibility](compatibility.md#island-water-and-environment) owns the integration boundary; [terrain and structure content](worldgen-candidates.md) owns the selected ecology and settlement composition.

River planning protects supported beds before interior subtraction. Initial and recurring freezing use the actual water-cell biome at its contributor-relative thermal altitude. Genuine cold biomes and cold surface skins remain. Selected HOLLOW roofs receive bounded irregular skylights by default; NOISE skylights remain opt-in, and side entrances retain their existing selection. The skylight fields live in the interior profile and enter saved generation identity.

### Underground biomes and Ancient Cities

Mangrove surfaces receive mud unless an existing upstream material override applies. Ordinary lush caves, dripstone caves and Deep Dark use the native multi-noise selector with depth mapped between the actual owning exterior roof and bottom, after the configured surface-cover margin. The other five climate axes retain physical quart coordinates. Solid occupancy takes precedence over water and cavity owners at overlapping heights. Underground depth, thermal altitude and the shared geological resource frame remain distinct; a remaining cavity roof does not reset those frames. Special fractured Deep Dark selection remains a separate conditional recipe and never requires a city.

Ancient Cities use actual interior placement and final biome eligibility. `skyweave_compat-ancient-cities.json` sets minimum sampled exterior-body burial to 0.90 for normal/NOISE hosts, with separate core and floor checks. Bounded peripheral exposure is allowed; HOLLOW hosts instead require an existing cavity with floor/roof support. Piece-aware vanilla-style clearance opens room around accepted layouts while retaining the island shell, native foundations and authored water beds. An unsuitable site is rejected without a surface fallback or giant platform. Layouts, canonical starts and locate remain native.

### Horizontal variation and special islands

`skyweave_compat-shapes.json` adds seeded horizontal variation: 65% elongation chance up to 1.96 length-to-width ratio, approximately preserving area, and 26-block base broad warp. Strengths vary by up to ±15% per island. Ordinary Mixed fringes retain 30–70% smooth perimeter with an additive fragment fringe; base falloff distance is 64 blocks. The intact-core Disintegrating profile has 15% selection and 1.6 maximum reach multiplier, with uneven local reach and fragments shrinking/thinning outward.

Fractured alternatives retain native Mushroom Fields or Badlands ecology independently of NOISE/HOLLOW interiors, with 35% eligible-biome selection.

Deep Dark selection is 10% of eligible native-climate hosts. Its selected natural contributors use a deepslate body, a coherent nearly continuous sculk cap and the parent’s bounded HOLLOW cavern/openings. Fractured HOLLOW bodies preserve that chamber through each admitted remnant shift: physical cuts expose chamber air, while surviving parent roofs, floors and outer shoulders retain their shell. Fracture cuts do not receive a new enclosing lining. `deepDark` in the same shape profile owns cap bias/scale and independent per-chunk vein/sensor/catalyst/shrieker chances; cap coverage does not multiply devices. Ordinary native Deep Dark retains its separate ecology. Special-island Ancient City placement is not required; ordinary distribution and burial/clearance still apply. These are conditional settings, not measured worldwide frequencies. Native vertical shaping and ordinary spacing retain their owners.

### Ocean islands

`skyweave_compat-oceans.json` admits 20% of activated native ocean-biome opportunities; rejected opportunities remain void. The selected defaults equally weight Lagoon and Broken Ocean Reef, disabling Reef Ring and Dead Ocean Shelf. Lagoon-only edge treatments select 25% open-cove horseshoe shore and 75% native rim; falling-perimeter selection is disabled. Ocean anchors use normal radii and seeded aspect, warp and dry outer fragments; the cove mouth stays clear. Separate solid spires may accompany ocean anchors; ordinary land satellites do not. The continuous global ocean layer remains disabled. Settings enter generation identity and require a fresh world; explicit existing opt-outs remain authoritative. Aquatic progression and populations remain unqualified.

The mod's [terrain reference](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/terrain.md) owns feature coverage and implementation. Its [configuration reference](https://github.com/inherent-design/skyweave-compat/blob/main/docs/configuration.md) owns field validation. Pack configuration above owns the selected values. [Horizontal variation and metadata discovery](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/terrain-variation.md) documents `/skyweave islands search`, bounded continuation, filters, and representative-center limits. Gargantuan islands remain deferred; main-island underside changes are cancelled. The [performance procedure](performance.md) remains guidance for a separate profiling pass.

### Structure discoveries

The marked preset uses Compat's cluster-family distribution defaults. Eligible terrain area and biome validity supply stable allowances; void relocation sources and variants cannot each claim another allowance. Fitted native starts retain layout and delivery checks. Multiple ordinary villages are allowed, with outposts checked against their final anchors. Sky Villages retains its separate zero-to-three allowance. [Structures](structures.md#cluster-discoveries) owns pack policy and the link to the mod's configurable rates. This changes saved generation identity; existing worlds require their recorded artifact/configuration or a separate fresh world.

Use `/skyweave structures search <radius> family=villages` or `structure=<id|#tag>` for finite-radius operator searches, with `status`, `page`, and `cancel`. Unlike the island metadata locator, it may save early structure-start chunks. Native starts remain authoritative, and unsupported placements or incomplete coverage are reported explicitly. On Skylands, leave both `terrain.structure_location` and `terrain.structure_command` enabled for `/locate structure` to suggest the bounded command. Run the suggestion to start the search. Biome and point-of-interest queries, map items, and direct synchronous callers retain their own behavior.

Operational settings live in `config/skyweave/skyweave_compat-search.json`, outside terrain identity. The selected Compat admits membership batches of 16–65,536 entries, one or two concurrent chunk requests, and 1–10 milliseconds of per-tick bookkeeping. The pack’s legacy `candidateLimit=65536` maps to `membershipBatchSize=65536`; it is not a total candidate cap. Its legacy `timeLimitSeconds=600` is accepted but ignored. Parsing does not rewrite those authored bytes. Membership spills into job-owned temporary runs as needed; bounded batches do not truncate the finite search. Manual searches have no whole-job wall-time deadline. Delivery searches retain their separate admission policies.

Publish valid changes on the owning server with `/skyweave settings reload-live search`; validation failure retains the active policy. New searches use the published settings while admitted work retains its captured limits. No new world is required. Same-session respawn preserves discovery ownership and the original search center; disconnect and incompatible dimension changes retire the search.

For commands and their coverage limits, see [operator discovery](../operator-tools.md#find-islands-and-structures).

### Villages and atmosphere

Each anchor draws a village allowance of zero to three, weighted `96:24:8:3`. Companions share it. Biome, layout and clearance rejection can reduce actual counts. Villages float beside terrain, with their height relative to the host surface datum. [Structures](structures.md) owns pack loot, crop and salvage policy.

Aeronautics Delivery Quests uses a 500-block horizontal route minimum, a 6000-block destination-search offset limit and a 120-minute time limit. The locator can resolve farther away; the search offset is not a final route cap. Skyweave: Compatibility Patches retains endpoint chunk tickets until finalization and retries rejected Sky Village landings within their bounds using ADQ's original safety predicate.

The Sable integration sets pressure to 1.0 at Y=508, 0.8 at 600, 0.5 at 680 and zero at the exclusive ceiling of 768. Gravity and drag retain Sable defaults. Pressure follows world altitude, not each island's local surface.

### Evidence and limits

[The original terrain and visibility observations](verification/integrations.md#terrain-sampling-and-cluster-visibility) retain density samples, ore/exposure limits, earlier flight checks, and the October 26 saved-world survey. They do not establish current-world mining access, fuel budgets, flight safety, or survival scarcity. The Atlas keeps saved-world data separate from isolated probes; see [survey provenance](https://github.com/inherent-design/create-skyweave/blob/e99493a704c3f35113aa7ad1f812d43404e5fc21/docs/developers/web/data.md#island-generation-surveys). No recipe changes compensate for thin terrain.

## Cluster visibility

Nearby clusters can fall within the configured LOD radius, but centers, shores, support bounds, and safe travel routes are different distances. Foreground terrain, altitude, camera direction, shader fog, and missing client data affect what is visible. [The historical survey](verification/integrations.md#terrain-sampling-and-cluster-visibility) records the sampled layout and its exact seed/generation basis; it is not a current-grid visibility guarantee.

### Rendering and transfer limits

Current authored client defaults are view 12 and simulation 10; dedicated-server defaults are view 16 and simulation 12. Existing seeded settings can differ. [Player graphics](../graphics.md) owns renderer choices and troubleshooting; [server operation](../server.md) owns transfer limits and pregeneration. Simulation distance does not extend distant rendering, and pregen coverage is not a camera range. Keep terrain density, visibility and data readiness distinct.

The [October 26 rendering analysis](https://github.com/mannie-exe/create-skyweave/blob/v0.10.0/docs/development/worldgen.md#local-rendering-limits) records the then-installed settings, fog formula and DH request-cap interpretation. Those observations do not establish a later client's settings. Shader fog can reduce contrast despite available LOD data; available server data can also be missing from a client cache. Visibility after approaching an island and returning is therefore insufficient evidence of a fog or render-distance cutoff. The [cache-filling investigation](compatibility.md#dh-multiplayer-cache-filling) describes the separate request/transfer boundary.

## Ordinary Sky Archipelago worlds

The retained TOML and `eee` preset use CONSISTENT spacing 1494. They preserve the ordinary preset used before 0.1.12 and do not control Skyweave: Compatibility Patches' expanded geometry. Keep those settings with existing ordinary worlds.

Native random spacing selects one value for the whole world from its layout seed, rather than independently varying the distance between clusters. CONSISTENT 1494 keeps that base density stable across seeds. Shapes, biome eligibility and companions still vary; cell spacing is not the distance between island edges. The marked Skyweave preset uses its own grid and jitter controls above.

## Biome compatibility and updates

For the current [Skyweave Islands preset](#skylands-preset), use the [candidate checks](world-runtime.md#candidate-and-release-gates). The following compatibility notes apply to the earlier Archipelago profile.

Zfastnoise is excluded because its biome redirect conflicts with Sky Archipelago's biome projection during dedicated-server startup. Reconsider it only after qualifying the exact artifact against the pack's client and dedicated-server paths; the former biome-mixin override is retired.

Skyweave: Compatibility Patches records generation identity in each expanded-preset world and rejects incompatible changes or unmarked existing terrain. Preserve the original mod, configuration and marker with a save. Never delete the marker to force adoption of incompatible chunks. New geometry requires a separate new world.

Distributed server templates leave the seed blank. Compare disposable worlds with identical seeds, artifacts and resolved settings, then sample other seeds before generalizing. [Patch maintenance](patches.md) covers dependency review; [server maintenance](../server.md) covers backups and updates.

## Same-seed world replacement and LODs

Marked Skyweave worlds use Compat's default-on per-save DH identity, retained in the save's `create-sky-lod-world-id` marker. A fresh save receives a new key even with the same seed, while ordinary updates preserve the marker and cache identity. Keep `sendLevelKeys=true`. Preserve an existing world and its marker together; do not copy the marker into a new world.

For unmarked worlds or an explicitly disabled cache-identity adaptation, DH 3.3.3 can fall back to a seed-derived key when `server.levelKeyPrefix` is blank. Only that fallback needs a deliberate unique local prefix for same-seed terrain replacement. Do not distribute a fixed prefix or change one during an ordinary terrain-preserving update. Client caches remain separate files; a new world key does not delete historical data.
