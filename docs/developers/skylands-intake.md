# Review a change to Skylands

Use this page when a game, provider, datapack or shader update could change what someone can do in a Skylands world. Start with [content triage](content-triage.md). Compare ordinary Minecraft with Skyweave first, then add the exact pack. This guide covers the difference introduced by the pack.

Build the playtest pack with generation 101. Use a fresh Skylands world. To reproduce the earlier control, pass `expected_revision=100`, `expected_revision=99` or `expected_revision=95` to `island_preset.configure` with the original loader preset. Verify both wrong-revision directions and check the packaged preset in Resource Patches.

## Establish the comparison

Record the player action, current and proposed versions, dependency or resource that changed, world identity, physical side, and one unaffected case. Use [the patch map](patches.md#patch-source-and-delivery-map), the actual lock and the receiving profile. Check nested libraries, loader IDs, native switches and active mixins. A shared download directory alone does not establish whether a provider runs on the client or server.

The paired Skyweave checkout's `docs/development/gameplay-intake.md` covers the Minecraft baseline. Its `docs/development/authoring.md` gives supported preset examples. See Compat's `docs/developers/integration-api.md` for the provider handoff. Use the worktrees that produced the candidate. A proposal in an engine spec is insufficient evidence of an available setting.

## Separate terrain from presentation

For a suspected gap, compare a natural column, the same generated blocks and a reopened save. Identify any intervening feature, structure or fluid change. If the gap appears only at distance, check which geometry actually drew before changing a placement rule.

For an atmospheric mismatch, hold camera direction and time constant. Cross the volume boundary, turn back, then leave. Compare open sky, a cloud in front of rock, distant terrain and a water surface. Compare the generator weight, the Compat signal and the [shader pass](../../tools/shader-lab/README.md#island-environment). Record the first disagreement. A successful shader build proves the recipe can be applied. Only a rendered view can establish appearance.

## Find the effective writer

| What changes for the player | Editable source or provider | Deciding observation |
| --- | --- | --- |
| Where a new world starts and how far the player must travel | [Saved preset choices](../../authoring/island-settings.json) applied by [the preset builder](../../scripts/island_preset.py). Skyweave ranks and checks terrain. Equipment changes belong to the pack | Compare the accepted satellite and actual landing in a fresh world. Retain the previous world with its matching inputs. Test the trip with the selected equipment |
| Which ore appears on an exposed face | [Server data](authoring.md#island-ore-rules), provider enablement and biome attachments. Compat admits the bundle. Skyweave compiles effective roots | Check the enabled and disabled paths, an ordinary vein and the actual exposed host. Compare final positions after reopen |
| Whether a settlement can be found and used | [Village inputs](../../authoring/villages.json), [content selection](worldgen-candidates.md), effective replacement switches and Skyweave's site checks | Resolve the active family once. Compare a search result, a supported built piece, access to loot and a rejected unsupported start. Check a neighboring chunk |
| A surface, plant or animal appears in the wrong place | Effective biome tags and modifiers, feature order, direct writers, late ticks or a spawn callback | Compare two layers at one X/Z and an ordinary world. Identify the writer before moving a feature or suppressing a biome |
| A river dries up, a ship moves or snow falls | [DW settings](../../overrides/common/config/dynamicwaters-common.toml), selected river program, regional climate and moving-plot adapters | Separate the accepted reach, bed, wet blocks, actual current and motion. Compare dry land and a different level, then return after reopening |
| A distant cliff disappears or cannot be targeted | [Distance settings](world-runtime.md#configuration-and-resource-owners), admitted DH and Turbo paths, renderer, Wayfinder and server collision | Trace producer, stored row, drawn replacement and live support. Preserve ordinary handoff and permission failures. An image grants no travel |
| A sky, fog or moving machine changes | [Shader Lab](../../tools/shader-lab/README.md#island-environment), visual assets and native provider switches | Compare the same camera with shaders off and with a supported shader. Record the supplier, consumer, visible frame and fallback on reload |
| A return route stops working | [Prison](prison.md), current regional survey, earned access and actual support | A room can exist without a valid exit. Check an eligible main and a closed group. A saved entry and a generated nearby route have different owners |

## Read a waterline

Start with the [pack preset](../../authoring/island-settings.json) and [river settings](../../overrides/common/config/dynamicwaters-common.toml). The Lagoon entry depth is independent of the dry bank and deeper bed. Compare it with a connected marine shore and a fitted reach. Record the same position at surface generation, in the finished chunk, and after reopening.

Check the material below the water and what occupies the first wet block. Use fluid state for kelp and seagrass. Where a shallow becomes dry, identify the last placement and whether it severed the waterway. For a river, check actual current direction and a still control. A DW decoration setting only describes a requested feature. Verify which generator or feature path writes it here.

With Dynamic Waters 15.0.1, `riverbankPalettes` supplies materials for supported bare stone under fitted rivers and lakes. Skyweave binds the effective rules at world creation. Use a fresh world when changing them. Check moving and still water separately. The pack keeps ordinary biome features. Changing a DW option for continental bank decoration alone will not install that writer here.

If a route fails near a village, count distinct starts and inspect individual pieces. Compare the occupied floor after processors and the terrain beneath roads, buildings, and entrances. Keep ordinary structures enabled for the deciding run. A second world without them can explain the conflict.

## Trace one dependency across systems

For example, a Sable update can change the meaning of a coordinate. First check which storage positions the generator and DH must exclude. Then trace a moving plot through water contact, weather exposure and the camera's physical position. Inspect the visible machine through its own renderer as well as the sky behind it. Finally confirm that an occupied construct still blocks a server-authorized landing. A correct ship position alone settles none of the other observations.

Look for this same pattern when reviewing an unrelated addition. A helper library can change a registration, inject a direct write or defer work onto a worker. Inspect source or the pinned binary even if the mod adds no obvious worldgen data. Include absent, disabled and installed-but-unsupported cases when a provider is optional. A required capability cannot silently become an empty source.

## Exercise only the changed path

1. Compare the prior and proposed effective settings. Inspect resource priority and admitted providers separately. Prefer an existing authoring field or supported data override. Send a reusable placement or lifecycle correction to Skyweave, an external provider hook to Compat and a selection or balance change here.
2. For preset and ore changes, start with the two local checks below in the prepared Python environment. They exercise the author inputs. Follow [the local build path](build.md#local-island-build) for delivery and inspect the actual generated files. Do not edit an installed JAR.
3. For an actual world claim, use an isolated new world and an unchanged control. Record seed, dimension, coordinates, member and stage. Follow writes through final blocks or an actual frame. Test a saved change after reopen when persistence matters. Keep the player's world out of a migration test.
4. Record keep, adapt, disable, defer or investigate with the owner, smallest deciding case, control and remaining uncertainty. Reuse earlier evidence only while the relevant inputs match. Keep the [candidate gates](world-runtime.md#candidate-and-release-gates) separate from this review.

```sh
python3 -m unittest discover -s tests -p 'test_island_preset.py'
python3 -m unittest discover -s tests -p 'test_island_ores.py'
```

The preset builder expects a specific source revision, matches the locked loader and applies the [pack settings](../../authoring/island-settings.json), including the selected resource policy, replacements, river limits and feature writers. It also selects a dimension effect separately. Check the complete effective preset and dimension type. These commands do not build, install, launch, upgrade or qualify a world.
