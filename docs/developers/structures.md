# Structures

## Placement and compatibility

The source includes [Sky Villages 1.0.6 for NeoForge](https://modrinth.com/mod/sky-villages/version/3InSHTOp) with Minecraft 1.21.1, the manifest-pinned NeoForge and Architectury 13.0.12. This is distinct from Create: Sky Village. Sky Villages uses datapack resources rather than a generated TOML. Maintained resources live in `resource-patches/data/skyvillages`; the structures rationale register records their purpose, and Git retains source-byte history. Build with `python3 scripts/build-resource-patches.py`.

| Control | Skylands |
| --- | --- |
| Height | Use the host shore height ±32 without a second heightmap offset. Foreign worlds keep the upstream projection. |
| Layout | Upstream jigsaw depth 7 and maximum distance 128 blocks |
| Distribution | Skylands uses spacing 4 and separation 2 with the original salt 23734816. The source set retains 70 and 65. |
| Island proximity | Check the assembled box for a 64–128 block gap to the host. Ground villages have a separate allowance. |
| Biomes | Ocean, river, jungle and forest tags, plus dark forest |
| Pools | Installed templates and explicit empty entries only |
| Village discovery | Include `skyvillages:skyvillage` in `#minecraft:village` |
| Jukeboxes | Keep blocks; clear generated record NBT and reset `has_record` |
| Foundation minerals | One ordered pass: 0.025% diamond ore, 0.15% emerald ore, 20% diorite overall |
| Crops and chest loot | Upstream defaults |

[Resource Patches](../../resource-patches/data/skyvillages/worldgen/structure/skyvillage.json) preserves the native height calculation. The `skyweave:owned-village-band` declaration in the [metadata](../../resource-patches/META-INF/neoforge.mods.toml) belongs to the previous Compat generator. Its altitude and proximity adjustments require Sky Archipelago.

The village tag supports Delivery Quests discovery. The floating set retains its own placement rules. Removing 63 missing optional template references keeps the pools resolvable. Revisit them when adding related content. Clearing generated jukebox records avoids a null-level failure during placement. Players can still insert records.

The [unsupported sites tag](../../resource-patches/data/skyweave_compat/tags/worldgen/structure/unsupported_sites.json) excludes the fixed-height Towns and Towers desert mimic and ocean wreckage in Skylands. Check both the effective placement sets and direct start eligibility. Keep YUNG’s desert temple and Sky Villages available. Existing saves retain previously placed blocks.

## Delivery structure searches

Compat 0.43.3 enables its optional `delivery.structure_search` repair for ADQ 1.1.1 in the owned island preset when `delivery.chunk_loading` is enabled. Explicit false remains authoritative. Structure searches use bounded asynchronous status requests admitted on server ticks, preserving native sampling, route validation, cargo, and rewards. Random dispatch and foreign worlds retain native behavior. This repairs the initial search's server-wait path; endpoint loading has separate ticket ownership. Sparse terrain can still make a useful destination expensive or unavailable.

The qualified C2 cohort covered useful OFF/ON routes, integrated play, saved reopening, board/cargo/payment behavior, and cancellation/shutdown retirement. Its full server acceptance used a 6 GiB heap; a 4 GiB failure remains a limitation, not evidence that every host needs more memory. Manual structure searches also progress beyond memory batches without a whole-job deadline; finite search radius, bounded work, cancellation, and partial-coverage reporting remain. Island searches are unchanged. Use [Compat's terrain maintenance](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/terrain.md) when updating ADQ or C2ME, and recheck native admission, route semantics, and cleanup together.

## Settlement encounter policy

[Encounter maintenance](encounters.md) owns guard/golem population policy, biome-variant spawning and the separate raid/patrol/structure controls. Defender population is separate from village opportunity and geometric fitting; current marker-based Guard Villagers defaults do not scale with community size.

Ground villages target 0.889 opportunities per 1,024 eligible terrain chunks, with a maximum of three per cluster. Mansions target 0.32, with at most one. Seeded rounding, the biome, other reservations, and geometric fit can all reduce the number of starts.

Check the accepted layout before treating a damaged building as a placement failure. Village pools can intentionally select ruins.

Skyweave reads the composed layouts and checks support, connected buildings, and terrain work before accepting a village. The [village profiles](worldgen-candidates.md#village-composition) still determine which pieces can appear.

An operator with permission level 2 can run `/skyweave worldgen support <x> <y> <z>` inside a loaded chunk. Inspect actual blocks before changing the placement rate. A supported doorway can still open onto a blocked path.

## Authored roof states

Original court geometry lives in `authoring/villages.json`; `scripts/generate-villages.py` compiles its explicit block states into the seven maintained templates. Stepped roofs use double slabs only inside the footprint beneath the next tier, preserving bottom-slab eaves, benches and trim. Snowline uses the same filled interior beneath its full-plank roof tier. Keep these fills immediately after their lower roof layer so later chimney and decorative overrides retain precedence. Native template placement installs states directly; it does not combine adjacent slab items as player placement would.

Do not apply automatic slab merging to donor templates: decorative rails, mixed materials and gaps above storage can be intentional. Registry IDs and state properties must match the selected Minecraft/mod versions. Template resource updates affect newly placed pieces; they do not retrofit existing saved buildings.

## Cluster discoveries

The generated CTOV swamp and fortified-swamp road/center lists append Compat's `natural_soil` processor after the native sequence. It adapts ambient base soil to retained island materials without repainting intentional paths, planters, farms or wet walkways. Maintain these lists through `scripts/generate-villages.py` and the Resource Patches builder. The processor was introduced in Compat 0.36.0; the selected Resource Patches metadata may require a later floor for other contracts. The processor remains decodable when the optional ground-support adaptation is disabled; it then performs no soil adaptation. Runtime material inputs, local decorative-cut refusals and dwelling classification belong to the [Compat placement contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/terrain.md#supported-village-layouts); these changes do not alter the family encounter rates.

Skyweave owns the `island_sites_v2` schedule for [revision 95](worldgen.md#skylands-preset). The same family shares its allowance across eligible structure sets and island companions. An opportunity can fail at the biome test, final assembly, or support check.

Use the resolved structure sets and `skyweave_compat:managed/` tags to check replacement coverage. Preserve the effective family and village settings in `skyweave-islands.json` with the save. Older `skyweave_compat-structures.json` rates belong to the previous generator.

Ruined portals are disabled. Ordinary and beached wrecks share a maximum of one per cluster. Ground villages and Sky Villages have separate placement owners. Strongholds keep the ring search and need room for the assembled layout on one island member.

Use a fresh world when changing placement policy. Check actual references, discovery, and usable terrain around the accepted structure. Revisit native loot, optional igloo basements, temple traps, and archaeology when changing their templates.

## Resources, crops and loot

Foundation stone now uses one ordered rule processor: diamond first, emerald second, diorite third. The probabilities for later rules account for earlier matches: `0.00025`, `0.0015 / 0.99975`, and `0.2 / 0.99825`. These are nominal aggregate shares, not guaranteed quotas per building or village.

The original separate processors reused position-seeded random rolls. The first 20% diorite pass masked every later 0.5% diamond candidate, while approximately 4% of foundation stone became emerald ore. Native positive-control sampling confirmed the masked diamond rule. The combined pass fixes that defect while reducing mineral quantities enough that a settlement is not primarily an ore bank.

The 2026-10-22 survey placed 24 complete villages across seeds 1, 42, 8675309 and 20261023 above flat terrain, excluding natural ore. Native piece selection, processors and overlapping placement remained active. Villages had 30 to 83 pieces and bounds within Y 153 to 278.

| Resource per village   | Range   | Median | Total across 24 |
| ---------------------- | ------- | ------ | --------------- |
| Foundation diamond ore | 0 to 5  | 2      | 51              |
| Foundation emerald ore | 5 to 33 | 17     | 397             |
| Chest diamonds         | 0 to 3  | 0      | 17              |
| Chest emeralds         | 0 to 7  | 1      | 28              |

The 361 chest rolls are one no-player sample, not guaranteed seeded yields or multiplayer Lootr entitlements. Ore counts are blocks before Fortune or processing. A median foundation yields roughly one light delivery's 15 to 20 emerald reward before Fortune, with excavation and a finite supply. This is a balance judgment, not a measured comparison of mining and transport time. Keep these rates for playtesting; do not increase delivery payouts to compete with the old foundations.

All 24 villages retained wheat, carrots, potatoes and beetroot. The crop rules remain unchanged: nominal aggregate replacement shares are 30% carrots, 14% potatoes and 5.6% beetroot, leaving 50.4% wheat among processed wheat blocks. Whole-village crops also depend on template contents and placement; those rule shares are not predictions of the final harvest mix.

Eleven chest tables delegate to vanilla village loot; the twelfth is an optional Supplementaries urn table whose registration does not establish accessibility. Template names do not reliably predict chest contents: both libraries, the alchemist and one farm use weaponsmith loot alongside the two weaponsmiths. That table can supply diamonds, obsidian, iron equipment and other valuable loot. Chest loot remains a separate diamond route from the scarce foundation deposits. Lootr behavior and per-player loot multiplication still need a gameplay check.

Useful salvage is already broader than chest loot: one library contains 43 bookshelves, the alchemist has a Brewing Stand, a smithy has three lava blocks, and the mason template includes a spruce sapling. That sapling can start renewable resin production; it is not necessary to find a natural taiga first if this building is present and reachable. None of these templates is guaranteed per village.

## Placement policy

Check the approach to each Sky Village in three dimensions. Record the closest island member, gap, elevation difference, and nearest clear landing point. A projected start over the void can sit well below the island it appears to border on a map.

When reviewing ordinary villages, compare the final site and supporting blocks with [village composition](worldgen-candidates.md#village-composition). For an access failure, trace the entrance, route, and landing independently.

Village hooks require both Sky Villages and Architectury. ADQ's optional adapter retains the native dry-ground check, retries within the village, holds bounded chunk tickets through route finalization and checks horizontal route distance. Native tests generated and accepted an offer between distinct villages and spawned its cargo. Completed deliveries and cargo clearance still need playtesting. See [world generation](worldgen.md) and the mod's verification guide for samples and limitations.

Before changing the pack defaults, check the following.

- Separate scheduled opportunities, successful assemblies, and reachable villages. Count floating and ground settlements separately.
- Keep the current foundation rates while reviewing repeated chest loot and salvage. Give libraries, farms and alchemist buildings appropriate loot through per-template processors; preserve weaponsmith loot for actual smithies. Keep crops and villager access useful instead of adding artificial recipe gates.
- Check Fortune, multiplayer Lootr yields and usable delivery endpoints before changing payout or trade rules. Delivery contracts move supplied cargo rather than consuming the player's agricultural output.

Reproduce a site with the same seed, generator, settings, and data order. Changes to templates can change support and placement even when the candidate stays at the same coordinates.

## Earlier Sky Villages checks

These measurements describe the previous Sky Archipelago preset. Revision 88 uses the placement policy above. Repeat the site checks on a fresh world before comparing yields or access.

The Sky Villages 1.0.6 JAR SHA-256 is `5ef7b63c6f1999a632085975afa14f00146369c142fd72980d760cbb617dd52f`. The 2026-10-22 isolated checks loaded 20 templates, resolved all 21 remaining pool references, registered 12 loot tables and confirmed village-tag membership. The archived Atlas survey records per-village resources, starts, and provenance.

Natural testing used the same four public seeds, CONSISTENT 1,494-block cluster distance and the unchanged 70/65-chunk village distribution. Across a five-by-five candidate-cell grid around the origin for each seed, valid starts numbered 19, 19, 16 and 20: **74 of 100 candidates**. Two valid starts per seed were fully generated; all eight contained village beds and completed without shielded structure-placement failures. This establishes placement in the sampled worlds, not safe landings, universal biome coverage or a completed cargo delivery. The remaining 66 valid starts were inspected at structure-start stage only.

Controlled placements bypass biome eligibility and natural terrain. Natural bounding-box resource counts include island terrain and must not be reported as foundation yields. No survival playthrough or multiplayer Lootr test was performed.

The resource changes date to 0.1.8. Skyweave: Compatibility Patches later replaced the separate neighbor mod. Keep older saves with their original pack and generator. See [progression](progression.md) for the connected fuel, processing, trade and travel decisions.
