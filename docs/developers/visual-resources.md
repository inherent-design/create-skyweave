# Maintain visual resources

Main uses original mod models, the retained external resource packs, and a small generated correction pack. The optional player-animation and removed 3D selections are preserved on the `punched-3D` branch. Those removed selections are absent from Main; that branch is a preserved source selection, not a published optional edition.

## Change a resource safely

Follow [new-content triage](content-triage.md) and inspect the effective pack order before editing a model. Keep native geometry, action ownership, and unrelated materials intact. A resource build validates archive contracts; it does not establish native appearance or gameplay correctness.

## Selection and source contracts

`empack.yml` and its lock own selected dependencies. `overrides/client/options.txt` seeds their order without replacing existing player preferences. Resource Pack Overrides mirrors that default order for an empty selection and one failed-reload recovery attempt. Keep both lists aligned when changing defaults. Its managed config fixes only the internal Visual Patches pack at highest priority and hides that pack; do not hide optional visuals or suppress compatibility warnings globally.

The selected external resources retain Fresh Animations/Details/Objects/Quivers, Fresh Variants & Ventures, Bray’s zombie variants, Fresh Vines, Better Leaves, Luminous Lanterns, Simple 3D Bars, Ray’s 3D Ladders, and the unlisted weather, fire, shield, sun/moon, and connected-texture packs. Place the V&V patch above FA. Check Gelid/Thicket adults and babies, armor, bow poses, and Murk coral colors/shearing/swimming before claiming complete visual qualification.

`authoring/visual-patches.json` owns the generated correction selection. The shipping builder acquires only the connected-texture, Create, Create Deco, Design n’ Decor, and pinned vanilla texture inputs it consumes. It retains 54 Create/Create Deco bar extrusions alongside Simple 3D Bars. Its shared Lootr input remains available to the separate, non-shipping local artwork/profile tools. No elective 3D donor, Punchy rule, bucket replacement, or resource-option style tree is generated.

Build through `python3 scripts/build-pack.py --prepare-only` and verify with `--check-prepared`. This is the same preparation route used by exports and CI. Keep output ownership and [installation policies](authoring.md#installation-file-policies) explicit; changing seeds is not permission to overwrite a player's settings.

## Clear glass draw layer

The selected Midnighttigger clear-glass CT sheet has only alpha 0 and 255. `compatibility.fusion_clear_glass_cutout` changes that sheet’s native Fusion metadata from `translucent` to `cutout`. It retains the original texture, connecting model, predicates, and pieced layout. The sheet is shared by uncolored glass blocks and clear panes; stained and tinted glass use separate partially transparent sheets and keep their blending.

This avoids the native Flywheel OIT path for those binary-alpha surfaces while retaining instancing. In the current Mac DEV control, both Fusion CT glass and a plain cube disappeared in the translucent pass; the same Fusion glass rendered from both sides after the metadata change, with Compat’s glass adaptations enabled. This is a selected content repair, not a general Flywheel transparency fix. It makes no FPS/RAM claim and does not establish all shaders or devices. Other genuinely translucent contraption materials may still exhibit the original Mac issue.

The shared builder refuses changed Fusion metadata, a changed native clear-glass model/layout, or any partially transparent pixel. Review those inputs before accepting an upstream artwork change. Do not apply cutout to colored/tinted glass, and revisit the metadata override if a higher-priority custom pack replaces the clear sheet with partially transparent artwork. Owner review of CT appearance and filtering remains separate from the native control.

## Preserved visual stack

The `punched-3D` branch retains Punchy, Moves, Fluid & Foolish, Punched Backpacks, the twelve selected 3D packs, their model/donor recipes, resource-option styles, Refined repairs, and exact-bundle grip/gesture builders. Use `git show punched-3D:authoring/visual-patches.json` or that branch's owning guides when reviewing them. The sibling worktree follows the layout in [AGENTS.md](../../AGENTS.md#checkout-layout).

The removed build-only donors include 3D Default, Classic 3D, Nautilus 3D, Vervada’s enhanced plants, 3D Vanilla, Jacob’s Workspace+, Toasty’s Perfect Pitchers, UltiCraft Models 3D, Simple 3D Chain, Create: Fresh Items, 3D Cave Vines, and the Punchy flint-and-steel donor. Their plant, workstation, chain, food, and held-item selections are absent from Main’s generated ZIP. Luminous Lanterns, Fresh Vines, Better Leaves, and the retained native resources keep their separate selections. A mod appearing as an old texture input does not itself authorize removing that gameplay mod.

Those selections are not implicitly supported on Main merely because a generic model compiler or independently optional Compat adapter remains available. A future optional edition needs deliberate dependency/resource closure and native qualification. Additional Placements and Offgrid remain ordinary pack content; their server/world consequences are separate from client presentation.

<a id="fresh-flower-pots-3d-fitting-review"></a> <a id="workstation-models-and-resource-options"></a> <a id="held-item-resources"></a> <a id="authored-model-composition"></a> <a id="extrusion"></a> <a id="selective-plant-and-workstation-models"></a> <a id="modern-item-definition-candidates"></a> <a id="held-bottle-transparency"></a> <a id="resource-candidate-decisions"></a>

## Decorative chains

Native Design n’ Decor geometry remains. The small `dnd_chain_sounds` repair maps the five missing large-chain audio events to vanilla chain events while preserving subtitles. It checks the original event namespace and refuses generation if upstream begins supplying chain audio. It does not add chain geometry or change placement, collision, or moving-body physics.

## Local Lootr artwork profiles

`authoring/texture-resources.json` owns the relighting recipes and approval fingerprints. The current records are disabled and declare `delivery: lootr-styled-profile`. The Visual Patches builder refuses an enabled profile-only recipe; it does not emit Lootr-specific artwork or geometry. Export through the [model and artwork workbench](visual-resources.md) as a separate local Styled profile. Preview caches are not shipping inputs. Publication of this profile remains permission-pending.

The profile exporter uses the same pure artwork generator as the preview. Enabled outputs must match their approved fingerprint; a changed fingerprint stops export until reviewed. `texture-resources.json` records output hashes, while source provenance identifies the exact upstream resources. Do not enable these recipes inside the shipping visual pack to work around profile delivery.

The retained profile implementation binds four directional barrel side textures, relit caps, and optional 0.5-pixel corner-clasp geometry to their closed/open leaves. It preserves facing rotations, native material selection, interior artwork, and ordinary item transforms. Generated directional sprites require explicit block-atlas sources; putting PNGs under `textures/generated` alone does not admit them. Disabling extrusion preserves the textured cube.

Chest profile artwork retains the 64×64 atlas, native state filenames, Fresh part IDs and animation expressions, and native normal/looted material selection. Exterior UVs fit the closed model; donor interior mappings remain. The trapped atlas keeps its ten red-marker pixels, and changed source markers are refused. These are local-profile contracts, not evidence that this artwork ships in Visual Patches. [Styled integration](compatibility.md#lootr-styled) owns the installed runtime path.

## Pane lighting

The `fusion_pane_lighting` build selection repairs Midnighttigger's connected-pane models through `scripts/pane_lighting.py`. Its `mt-ct-d` input is resolved from the Empack selection and lock through `authoring/visual-patches.json`. Fusion model nodes use `ambient_occlusion`; vanilla models use `ambientocclusion`. The selected pack's nested pane-center models used the vanilla spelling inside Fusion definitions, enabling AO on their centers while their arms disabled it. The generator corrects that spelling in 68 effective pane models, retaining the authored boolean values, geometry, connections, UVs and textures. It does not disable global smooth lighting or change other modded pane materials.

Keep the generated Visual Patches pack above the connected-texture input. Inspect Fusion's parser and effective overlay models when either dependency changes; retire this correction when upstream uses the proper property. Conflicting properties fail generation instead of silently replacing an author's intent. This is separate from Compat's runtime pane-edge/backface ordering repair. Native resource-only A/B checks confirm the lighting flag change; the owner accepted the combined pack and Compat corrections in the playing client.

## Window connections and Copycat panels

Window models remain owned by their upstream packs. Do not restore the retired blanket window-interior rewrite: removing every `cullface` exposes matching interfaces and does not establish correct connected textures. Native window connections and retained pane repairs remain independent.

Skyweave: Compatibility Patches separates two visibility decisions:

- `create.window_culling` and `rechiseled.glass_culling` preserve exposed material and orientation boundaries while retaining matching/opaque neighbor occlusion.
- `create.glass_backfaces` and `fusion.glass_backfaces` make those exposed surfaces visible from behind, after native connected-texture processing. These adapters default on when their optional dependencies qualify.

Create omits CT context for hidden directions. Adding reversed resource geometry can therefore select missing CT data from the opposite direction, even when the original boundary remains visible. Skyweave: Compatibility Patches copies final processed quads instead, retaining UVs and native cull groups. Neither the visual ZIP nor resource-only JAR adds a second set of backfaces; Fusion modifier dispatch remains native.

The targets are Create connected-glass/window/pane implementations, including Create Deco and Design n’ Decor subclasses, and Fusion-backed vanilla glass/panes and Rechiseled glass pillars. Explicit static-model adapters also cover Macaw's mosaic blocks/panes, caramel bricks and their slab/stair variants, bubble gum, ornate grate and industrial grating. Each optional family has its own client switch; scaffolding retains its existing inward-facing geometry. This is not a general two-sided material setting for fluids, block-entity renderers, Copycats or DH terrain. Review native face removal, CT/Fusion processing, vertex format and Sodium batching together when updating these dependencies. [Native comparisons](https://github.com/inherent-design/create-skyweave/blob/e99493a704c3f35113aa7ad1f812d43404e5fc21/docs/developers/web/verification.md#glass-backfaces-2026-11-03) record tested cases; [Skyweave: Compatibility Patches](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/rendering.md#glass-backfaces) owns runtime hooks and update/removal conditions.

Create 6.0.10 owns its glass connections through `AllSpriteShifts` and window/pane CT behaviours. Framed glass uses omnidirectional connections; wood windows use vertical connections; industrial and weathered iron use rectangular connections. Weathered iron also selects among four target sprites. Their remaining mullions are not evidence that connected textures are absent. Create Deco 2.1.3 registers horizontal window connections. Rechiseled Create 1.1.1 supplies separate Fusion connecting variants with state predicates.

Midnighttigger's pack supplies Fusion models and texture metadata for vanilla resources. It does not automatically extend to another namespace. Adding Fusion to a block that already has Create CT would introduce a second model-processing path; inspect and test the native system before replacing it. The current selected packs do not override these window assets. Keep intentional frame patterns and mixed-material boundaries unless a specific artwork change is selected.

Create's standard Copycat Panel sends bar materials through `CopycatBarsModel`, which transfers their sprite onto special flat panel geometry. Normal bar model overrides therefore do not change that panel. The client dependency [Copycat Bar Extrusion](https://github.com/mannie-exe/copycat-bar-extrusion) applies Minecraft's native item-mask extrusion to supported bar materials, preserves the panel envelope and bounds its mesh cache. Create Deco uses its full bar sheet instead of its narrow particle/post sprite. Missing sheets, textures above 64×64 and meshes above 2,048 quads retain native rendering. The patch adds no blocks or saved data. It does not provide general arbitrary-model support for Copycats+ shapes.

## Fresh Details animation rigs

Fresh Animations and Details are enabled in the default client selection, ordered below Fresh Objects and the generated Visual Patches. The pair styles mob models and remains selected independently of the removed player-animation stack. Base and Details are not inputs to the Lootr adapter below, which consumes Fresh Objects. Recheck the active mob renderers when changing this stack. Fresh Details 2.4 uses the pinned Fresh Animations 1.11 shared rigs for mooshrooms, villagers, traders, guardians, donkeys and mules. The pinned archive has no missing external JPM references in its base CEM models. Its native models own sleeping poses, juvenile geometry and chest straps; no pack rig replacement is generated.

Update both input pins together. Review active Minecraft overlays, sleep/wake and walking poses, juveniles, chest/saddle visibility and representative swimming or airborne states. Valid filenames alone do not establish every animation state or rare variant. Do not copy old animation files forward to satisfy removed names; variables and model hierarchies can differ from current rigs.

## Lootr and Fresh Objects

Fresh Objects owns the selected vanilla container motion and geometry. The removed elective chest composition no longer replaces it. Visual Patches emits no Lootr-specific rigs, models, or artwork.

[Lootr: Styled](compatibility.md#lootr-styled) adapts supported effective vanilla resources at reload, with explicit Lootr model/artwork profile slots above inheritance. Default provides Lootr barrel geometry and artwork through independent selections. Its own dependency and verification references govern renderer identities, guarded attachment adapters, material slots and optional EMF capability checks. Do not duplicate those runtime adapters in the pack or enable Lootr's `vanilla_textures` setting to substitute for profile selection. The relighting editor remains here and exports a separate permission-pending local profile.

After an input update, compare ordinary vanilla and Lootr geometry, UVs, body/latch attachments and opening/closing independently. Check unopened/opened materials, trapped identity, independent neighbors, contents, barrel physical-open/player-looted states, reload and shader-on/off rendering. A model loading without an error does not prove motion or material compatibility.

## Model authoring

The pure model, texture, and geometry compiler remains shared with shader/village tooling and the separate local Lootr profile exporter. `authoring/model-recipes.json` now contains only the disabled, non-shipping Lootr profile recipes; `authoring/resource-selections.json` has no active elective selection. Their existence does not add a model to the game.

Use the exact source input, preview, validation, and output identity for a selected authoring task. Preserve shape limits, UV/rotation contracts, source-revision guards, and profile publication boundaries. The removed non-bar extrusion selections, held-item, chest-composition, and style-option producers belong to `punched-3D`.
