# World runtime authoring and adoption

This branch builds a fresh-world candidate with Skyweave Islands revision 90 and Dynamic Waters 15.0.1. Use the [local build instructions](build.md#local-island-build) and the [current generation guide](worldgen.md#skylands-preset). Keep the original software, settings, and saved world together when returning to the previous release.

Use [Skylands intake](skylands-intake.md) to isolate the changed player action and choose a control. The table below assigns responsibility for delivery.

## Workstream ownership

| Change | Owner | Check |
| --- | --- | --- |
| Terrain, structures, and arrival | Skyweave | Compare the planned member, actual support, and saved blocks. Include an exposed edge and stacked islands. |
| Water | Dynamic Waters and Skyweave | Check a channel, its outlet and banks, a dry control, a ship in the current, and reopening. Compare inland water and an open fall separately. |
| Distant terrain | Skyweave and Distant Horizons | Compare actual columns and edits, including underside gaps, fluids, and light. Keep the cache tied to the level and save. |
| Integrations and dimensions | Skyweave: Compatibility Patches | Check the selected feature switches on both sides. Keep Prison and Firelands separate from Overworld placement. |
| Resources, defaults, and installation | Create: Skyweave | Compare both exported profiles, effective resources, and installed configuration. |
| Renderer and shaders | Skyweave supplies the world signal. Compat connects supported renderers. [Shader Lab](../../tools/shader-lab/README.md#island-environment) owns the exact recipes | Compare archive bytes, active uniforms and final frames separately. Include shaders off, a supported pack, an unknown pack, reload and moving geometry. |

Wayfinder ships inside Compat. Keep the existing shortcut and permission checks. The server verifies distant targets against the actual landing and loaded constructs. Seeing a distant block grants no extra interaction range.

Full Longshot interactions and distant shadows remain separate work. Keep ordinary interaction ranges, chunk loading, and native simulation independent of what the renderer can show.

## Configuration and resource owners

- `empack.yml` selects providers. The lock records artifacts and `empack.bindings.yml` controls installation. Preserve the [managed and seed policies](authoring.md#installation-file-policies) and visible conflicts for edited files.
- [Pack settings](../../authoring/island-settings.json) and the locked Skyweave preset produce the world definition. A saved world retains its generator. Preserve `skyweave-islands.json`, `level.dat`, the dimension data, and `create-sky-lod-world-id` together. Never clear a marker to bypass an incompatible definition.
- [Dynamic Waters settings](../../overrides/common/config/dynamicwaters-common.toml) select `DYNAMIC` lowlands, `VALLEY_GORGE_TUNNEL`, arches, and fords. Normal and mountain tunnels are off. Skyweave supplies the island geometry and reserves structure support before cutting channels. Dynamic Waters applies river currents. Sable Beyond still handles ordinary water and lava.
- [DH settings](../../overrides/common/config/DistantHorizons.toml) select `SURFACE_THEN_CHUNKS` with `INTERNAL_SERVER` and [Turbo](../../overrides/common/config/dhturbo-common.toml). Compare the effective worker count, duty time, and view distance with [graphics defaults](../graphics.md#distant-horizons-defaults). A visible LOD gives no authority to move a player or interact with an unloaded position.
- The pack retains connector ranges 16/64/128, a Simulated rope ceiling of 255, Skybound rope and plunger separation of 64, pulley range 512, and ejector range 64. Use each tool’s native endpoint rules. Both CBC loading switches remain enabled. See [Longshot interactions](longshot-interactions.md).

## Candidate and release gates

1. Record the exact generator, Compat, and pack revisions, both producer JAR hashes, the lock, and the effective world settings. A local artifact must be available to every builder.
2. Run the affected native checks. Reuse results when the provider, inputs, and consumer are unchanged. For a new generation profile, check a fresh world, save, close, and reopen. Check incompatible inputs on disposable copies.
3. [Build both profiles](build.md#local-island-build) and try their ordinary installation paths in empty directories. Confirm the same preset, common JARs, and resource order. Check that the server excludes client graphics. Derive [Replay Studio](../../tools/replay-studio/README.md) from the same pack and match the shader runner to Compat.
4. Check changed interactions with the selected C2ME, DH, water, networking, and rendering settings. Compare [useful work and wait time](performance.md) for creation, reopening, and new terrain separately. Distinguish the last saved chunk from process exit.
5. Give the reviewer the candidate identity, seed, coordinates, an expected result, and known limitations. Confirm the combined Prison and Overworld paths before proposing the pair for Main. Review and acceptance precede any Main merge.

For a release, replace every local producer reference with an immutable published artifact, reconcile all locks, and qualify the resulting public distributions through [release preparation](releasing.md). Private review builds stay local.

## Maintenance and bounded evidence

Update the [compatibility reference](compatibility.md), [world generation](worldgen.md), [patch map](patches.md), and affected installation or player guidance when behavior changes. Keep historical release observations attached to their original configurations.

Retain exact inputs, commands, useful measurements, and any failure that explains a decision. Preserve the minimum evidence needed to reproduce it. Keep personal saves, caches, and raw recordings out of the repository.
