# Animation and model compatibility

Review the rendered actor and action before choosing a repair. Geometry, textures, animation playback and gameplay are separate owners. Exact versions remain in `empack.yml` and `empack.lock`; [patch maintenance](patches.md#player-animation-ownership) owns the current adapters and their update tests.

## Audit coverage and status

This guide owns the cross-content animation audit, not just the named animation mods. The current audit is incomplete. Source inspection establishes declarations and matching rules; native registry/resource capture must establish the active subjects and winning resources, and rendered comparisons must establish useful placement and motion. The [development index](README.md) routes related gameplay, equipment, input, rendering, and authoring work without maintaining a second compatibility ledger.

Use these dispositions per subject, action, and view, rather than assigning one compatibility label to a whole mod:

| Disposition | Required evidence |
| --- | --- |
| Dedicated binding, source reviewed | An actual matching rule, model/profile, geometry anchor, or provider API is present in the selected input. This does not establish visual correctness. |
| Native behavior, visually verified | The native presentation works in the recorded conditions without a replacement profile. |
| Fallback, visually verified | The actual consumer selected the fallback, and the rendered result is correct for the subject/action/context. A generic swing or successful load alone is insufficient. |
| Missing | A supported action or geometry has no applicable binding, established against the real matching rules and active registry/resource state. Record which action is missing; ordinary item rendering can still work. |
| Incorrect | A reproduced presentation or interaction fails the expected result. Record the unchanged comparison and responsible layer when established. |
| Unresolved | Matching, resource priority, runtime behavior, or visual evidence is missing. Keep the question explicit instead of labelling it supported or missing. |

Regenerate the declaration inventory from the repository root after materializing the locked inputs. Set `AUDIT_CAPTURE_DIR` to the selected audit's writable capture directory in Moment, following [work and evidence](../../AGENTS.md#work-and-evidence). This tool writes JSON to the supplied path; it does not allocate or enroll a Moment capture. If Moment is unavailable, use the documented task-owned fallback outside `.git` and retain its reconciliation path. Existing audit evidence keeps its original location.

```sh
: "${AUDIT_CAPTURE_DIR:?Set the selected audit capture directory}"
python3 scripts/audit-animation-resources.py --output "$AUDIT_CAPTURE_DIR/resource-declarations.json"
python3 -m unittest discover -s tests -p test_animation_resource_audit.py
```

The tool reads the authored resource selection, prefers generated override archives over their downloaded source copies, follows declared Jar-in-Jar metadata, and records exact input/resource hashes, model parents/loaders/display contexts, animation scopes, and candidate renderer class names. Class names are discovery candidates, not proof of an item renderer or interaction override. The JSON is private reproducible evidence, not an installation file or a second authored manifest. It does not download, build, launch, or change a personal instance. Source findings below must advance to native and visual evidence before a broad support claim.

The [historical audit basis](verification/animation.md#audit-basis) records the v0.24.1 archive and registry counts. Those captures predate the selected pack; they remain evidence for their exact subjects rather than a current registry census. Custom render hooks, components, resource transforms, and actual actions can exist outside the captured method set.

## Selected repairs and unresolved work

| Boundary | Selected implementation | Remaining limits |
| --- | --- | --- |
| Better Combat attack pitch | `better_combat.attack_pitch` caps native added upward torso/leg pitch and preserves composed arm orientation through the original Player Animator consumer. | Recorded pose and single-hit controls do not qualify every weapon, moving/remote attack, or shader. |
| Filtered Moves overlays | `punchy_moves.overlay_bones` preserves canonical bone names; action/group normalization is unchanged. | An admitted overlay is not complete equip/use or model-fitting acceptance. |
| Vanilla and soul lantern grip | `punchy_moves.lantern_grip` admits its generated two-item bundle and derives third-person correction from the same player’s final native arm. | Equipped lanterns, foreign items/providers, moving actors, remote observers, and shaders need their own checks. |
| Aged photographs, Tavern shaker, Cookery ham | Exact-ID first-person handoffs in `authoring/held-items.json` restore the native image/hand-transform or composite-child path while Punchy stays enabled. | Separate third-person Moves pose losses and complete fitting remain open. |
| Touch’n Motion | `punchy_moves.touch_n_motion` bridges its supported pose/cape API. | A broad block predicate does not qualify a contact point or rendered gesture. |

[Patch maintenance](patches.md#player-animation-ownership) owns exact dependency and resource admission, independent startup switches, explicit opt-outs, and retirement checks. The runtime adapters do not change attack damage, item custody, or other gameplay rules. [The evidence reference](verification/animation.md) records original controls and their tested cohorts; broad animation compatibility remains incomplete.

## Continuing interaction review

Create: Skyweave 0.24.2 with Compat 0.45.0 delivered the full-axis Better Combat upward-pitch correction, canonical Moves arm/item bone parsing, vanilla lantern and soul-lantern fitting, and native first-person handoffs for Exposure aged photographs, Tavern's shaker, and Cookery's ham. These are scoped shipped components, not full acceptance of every related action, third-person pose, model, or provider combination. Historical prototypes and failed controls below retain their original inputs; use the production [patch contracts](patches.md#player-animation-ownership) for current implementations.

Continue with a source and implementation inventory, grouped user A/B(/C) comparison, and full qualification of selected batched changes. Preview images and user preference do not close native action, lifetime, geometry, shader, remote, replay, or cost checks. The [comparison docket](verification/animation.md#candidate-comparison-boundary) retains selected directions and unresolved cases.

The private Amendments/FWA cauldron and jukebox adapters, Touch cauldron bridge, Subtle Effects particle bridge, and Redstone Tweaks water-model correction remain experimental and default off. Their [observations](verification/animation.md#fwa-and-amendments-model-and-presentation-ownership) retain exact original cohorts; this source rebase does not qualify them on the updated pack. [Cookery table neighbor faces](patches.md#cookery-table-neighbor-faces) is a separate resource correction.

## Renderer ownership

| Concern | Current owner | Qualification boundary |
| --- | --- | --- |
| First-person hands and held-item animation | Punchy! and selected item resource profiles | Grip, item mesh, arm transforms, custom model parts and action handoff |
| Third-person player animation | Punchy! Moves and Fluid & Foolish | Player rig, item attachments, armor, cape, camera and observer presentation |
| Cape/body-contact behavior | Moves torso attachment, Touch’n Motion interaction/body-follow, and Compat's optional API and cape-attachment bridges | Current Compat supplies `punchy_moves.cape_attachment` for one native torso carry, gated by the API bridge and exact providers. Preserve the cape owner's qualified scopes; further renderer/cohort acceptance belongs to the playtest-repair workstream. |
| Fresh mob geometry and animation expressions | Fresh Animations/Details interpreted by EMF | Effective entity model, named parts, expressions and actual mob states |
| Entity textures and variants | ETF plus selected textures/properties | Variant selection, blinking, emissive layers and shader behavior |
| Lootr chest/barrel presentation | Lootr: Styled with native Lootr materials/state and supported effective vanilla/Fresh inputs | Independent model/artwork profiles, resource reload and native opening/closing playback |
| Combat outcomes and permitted attacks | Native game and Better Combat | Weapon profiles, server admission, and the timing of accepted attacks |

[EMF](https://modrinth.com/mod/entity-model-features) interprets OptiFine Custom Entity Model resources, including the model hierarchy and animation expressions used by [Fresh Animations](https://modrinth.com/resourcepack/fresh-animations). JEM models can reference shared JPM parts. EMF requires [ETF](https://modrinth.com/mod/entitytexturefeatures) for shared configuration and texture/model-variant support. ETF handles texture features such as random/conditional variants, emissive textures and blinking; it is not a replacement skeleton animator. These client resources do not themselves replace mob AI, server hitboxes or attack mechanics.

Moves' player animation path is distinct from these mob models. The pinned `LivingEntityRenderer` hook checks for a client player and player model before acquiring its pose; sharing a native renderer class does not mean every living mob receives that pose. When a mob looks wrong, record its entity ID, effective renderer/model, selected packs and state before attributing it to Moves. Player equipment and attached objects still cross multiple rendering layers and need their own checks.

[GeckoLib](https://github.com/bernie-g/geckolib/wiki) supplies a different model/controller system for mods that adopt it. Its bone geometry and keyframe animations do not become CEM merely because both systems animate entities. Installing GeckoLib alone does not restyle vanilla mobs, and a shared library does not guarantee matching proportions, timing or artistic quality. Evaluate new mobs against the selected visual style while retaining their native controller and gameplay integration. A vanilla animation replacement such as [Better Animations Collection](https://modrinth.com/mod/better-animations-collection) is another candidate renderer/model owner, not an automatic additive layer over Fresh. Compare overlapping species separately before selecting a combination.

Content searches include ordinary gameplay and content mods that could be adapted to this FA-based pack, not only projects marketed as animation mods. Evaluate existing compatibility packs, CEM/texture adapters for vanilla-derived variants, equipment/attachment patches and bounded renderer bridges. Retain a custom animation engine when it already supplies suitable motion; converting every rig to CEM is not the goal. Record the adaptation needed, licensing, tested states, maintenance cost and unhandled content before recommending a mod. Separate those integration prospects from candidates that already work unchanged.

## Item models and placement

A resource-pack model change does not automatically require a Punchy patch. Ordinary items can continue through the native baked model and its display transforms. Check the effective mesh, origin, dimensions and context first: an unchanged grip can become unsuitable when a replacement handle or silhouette moves.

Three paths require different work:

- **Native item model:** preserve GUI, ground, fixed and both first/third-person display contexts. Fit the actual grip through the smallest appropriate display or item-specific profile. Avoid changing shared parent transforms to repair one item.
- **Punchy model part:** a separate definition can replace the ordinary held mesh. Changing the block or item JSON may therefore leave the visible first-person object unchanged. Review definition matching, geometry, texture/bone bindings, particles, animation and fallback together. A selectable alternative must suppress the competing definition when necessary.
- **Custom item renderer or action:** a block-entity item renderer, carried block, assembled machine, map, shield, bow or other special-use item may need lifecycle/API coordination beyond offsets. A static profile cannot repair duplicate render calls, lost use actions or incorrect render-pass ownership.

First-person tuning is not proof of third-person attachment correctness. Review left/right handedness, both equipment slots, the local player and an observing player where relevant. Distinguish native item display transforms from Punchy's additional item/arm tuning and Moves' player bone attachment. Do not copy one numeric offset or scale across these coordinate frames without checking the actual composition. Include armor, Accessories/backpacks and carried contents when the item exposes them.

Keep static pack-specific bindings in the visual authoring/build sources, with exact input pins, attribution and removal conditions. [Punchy's compatibility rules](https://wiki.punchymod.com/punchy/compat-rules) and [model-part reference](https://wiki.punchymod.com/punchy/model-parts) describe the resource interfaces; validate the pinned implementation before adopting fields from newer documentation. Use the existing [held-item generator](visual-resources.md#held-item-resources) and authoring tools rather than patching installed ZIPs. Runtime adapters belong in Compat with independent startup gates, supported versions, absence controls and dedicated-server isolation.

The selected Refined Tools/Modefite bow and Punchy nocking animation use Compat's optional `punchy.modefite_bow_handoff`. It defaults on for the admitted client providers and gates the bow's arrow mesh using the active Punchy animation event. Punchy's local held-item renderer requests third-person display transforms, so display context alone cannot identify this first-person draw. Preserve ordinary observer, inventory, dropped-item, charge, and projectile behavior; do not remove the arrow from every bow model. Requalify both hands, actual draw timing, interruption, exclusions, reload, and provider/OFF fallbacks using the [adapter contract](https://github.com/mannie-exe/skyweave-compat/blob/v0.43.3/docs/development/adapters.md#bow-mesh-handoff). The separate Refined Tools/EMF projectile resource repair remains necessary for arrow-entity geometry.

## Review and maintenance

For a new item family, compare an unchanged native control and the proposed resource/profile under identical conditions. Cover inventory, ground, item frame, both hands, first/third person, idle, movement and its actual use/placement action. For mobs, include representative idle, walking, attack, hurt, death, juvenile and equipped/variant states where supported. Check resource reload and representative shader-off/on rendering. Loading a model or counting files does not establish correct motion or interaction.

Record exact source/artifact identities, winning resources, tested states, screenshots and remaining gaps. Preserve pack option preferences across updates; test the real menu save/reload path as well as direct resource evaluation. Blacklist an item only after a specific unsupported path is identified, and retain the reason and removal check. Do not make cosmetic repairs alter recipes, acquisition, collision, damage or other authoritative gameplay.

Keep one owner for each actor/channel, allowing deliberate layering where the APIs support it. New player gameplay/animation mods need an ownership review, but they are not categorically forbidden: disjoint mechanics may need no bridge, while competing pose/action producers need explicit qualification. A mod's advertised compatibility, a shared animation library and a static browser preview each establish different evidence from a native in-game comparison.

## Registry and action queries

Use [the isolated native observer](../../tools/animation-audit/AnimationAudit.java) for the runtime half. Its marker prevents accidental installation as a normal mod. A title-screen capture is insufficient: the initial control lacked item tags, left sword/axe groups empty, and Exposure's projector refused a config-dependent query before server configuration loaded. The joined-world counterpart resolved those conditions without a product/configuration repair. Join the owned world and confirm server ticks and tag-bound item classification before accepting the result.

```sh
: "${AUDIT_CAPTURE_DIR:?Set the selected audit capture directory}"
python3 scripts/audit-animation-resources.py --native-capture /path/to/owned-fixture/animation-native.json --native-basis /path/to/reviewed-source-basis.json --output "$AUDIT_CAPTURE_DIR/current-inventory.json"
```

The optional native input records the original capture identity, registered subjects, class/use-method ownership, named item resource providers, queried Moves bindings, Punchy kind queries where captured, default-state Touch block-use predicates, and entity-renderer hierarchies. The consumer requires a reviewed receipt binding the capture hash to the source-basis hashes and rejects drift, title-only, incomplete, duplicate-ID, or inspection-error captures. The receipt records actual staging evidence; creating a matching receipt is not itself native qualification. An empty Moves group is not automatically a defect: most ordinary block items use general presentation. Conversely, a successful group match does not establish that a replacement handle or custom action looks correct.

For the joined CLI output, that receipt must also contain `sourceArchiveSha256`, mapping each materialized root archive path to its reviewed SHA-256. The lockfile and listed source files can remain unchanged while generated or replaced archive bytes differ. The tool rejects that mismatch and missing archive evidence instead of joining the old native facts to changed declarations. A legacy receipt can receive an attributed addendum when retained, reviewed source evidence actually proves the archive identities; copying current hashes merely to satisfy the check is insufficient. Run the declaration-only command separately when a joined native result is not justified. These checks cover the listed basis files and archives; the original capture's configuration, tags, world, and probe limits remain explicit, and no current personal-instance state is established.

Client-extension queries must inspect `IClientItemExtensions.of(item)` and declaring owners as well as item class methods; global registration can supply behavior that `initializeClient` declarations miss. Record disabled availability explicitly, and keep creative visibility, acquisition, permissions, and stack-specific conditions separate. The [recorded queries](verification/animation.md#registry-and-action-queries) explain the original counts and ambiguous dispatch cases.

## Current content review surface

| Content or action family | Established source boundary | Remaining audit |
| --- | --- | --- |
| Refined Tools and vanilla weapon/tool replacements | Separate ordinary meshes, Modefite selectors, Punchy geometry, and the admitted bow adapter already have independent owners. | Resolve each active model and both-hand grip, drawn/use phases, third-person attachment, interruption, and reload. Keep the arrow-entity repair separate. |
| Luminous Lanterns | Its selected Punchy custom group explicitly includes vanilla lantern/soul lantern and newer copper variants, plus `untitledend:end_lantern`. First-person pendulum and arm tuning are declared. | Check actual registered members and first/third-person handle alignment. Newer IDs in a profile do not add items to 1.21.1. Do not assume other mods' lanterns inherit this group. |
| Redden's Stone Lanterns and equipped lanterns | Stone Lanterns supplies 58 item-model declarations, mixing generated sprites and placed-block parents. LambLanterns supplies a separate equipped-lantern renderer. | Per-item hand placement and the equipped attachment are unresolved; they are different consumers from Luminous Lanterns' first-person group. Check collision with body/cape motion and dynamic lighting independently. |
| Refined/Create/addon fluid buckets | The held-item generator binds declared fluids and preserves ordinary GUI/frame/ground paths; [held-item maintenance](visual-resources.md#held-item-resources) owns those adaptations. | Reconcile the live bucket registry with the catalog, and check filled/empty exchange, placement, pickup, consumption, both hands, and third-person liquid/handle alignment. |
| Potions, bottles, food, and drinks | Selected potion resources and optional held-material routing have existing owners. Cookery/Tavern add many distinct meshes and use actions. | Inspect use animation/duration, containers and remainder exchange, meals versus placed serving blocks, drinking/eating clips, liquid tints, and both views. A consumable group match does not prove the custom mesh fits. |
| Traveler's Backpack, Artifacts, and Accessories | Punched Backpacks declares Traveler's Backpack grip profiles; Artifacts 3D supplies item definitions/models. Equipped objects have additional render layers. | Match registered variants, held versus worn transforms, slim/wide arms, crouch/swim/combat poses, and observer presentation. Do not apply profiles for uninstalled backpack providers. |
| Create and addon tools | Wrench, glue, filter/clipboard, links, schematics, packages, extendo grips, and held machines can use distinct model and interaction paths. | Establish actual item classes, client extensions, custom renderers, action phases, and profile selection. Keep simple block-item rendering separate from block-entity item renderers and assembled machinery. |
| Aeronautics, Simulated, CBC, and Power Grid | Tool use, steering, mounted weapons, rope/assembly controls, and editor interactions cross native gameplay and render owners. | Audit each tool/action, moving-frame contact geometry, seated attachments, camera/hand ownership, and server outcome. A generic mining/Use animation is not yet a verified fallback. |
| Grappling, gliders, fishing, and spyglass | Separate aiming, projectile/rope, equipment, and camera lifecycles can overlap the animation stack. | Verify aim pitch, active hand, launch/release, interruption, mounted/gliding states, camera ownership, and observer view. Preserve native action authority. |
| Exposure camera and photographs | Native camera activation, attachments, shutter/viewfinder/selfie states, humanoid poses, and photograph hand rendering exist outside a continuous-use enum or custom baked-model flag. | Camera lifecycle passes; Mod+E and Moves' selfie-pose replacement remain separate defects. Thirty print/action cases preserve viewers/cycling; regular and stacked prints use native hand rendering. The selected exact-ID resource handoff restores the aged-photo path; original/reload controls remain attributed to their recorded cohort. Full fitting, motion, remote, shader, and lifecycle boundaries remain separate acceptance work. |
| Carry On, placed containers, and custom block entities | Carried contents and native/Lootr container renderers have separate handoff paths. | Trace existing Punchy and standalone Carry On fixes before adding another adapter; inspect actual carried geometry and opening/closing, not only item models. |
| Vanilla-derived and addon interaction blocks | Touch’n Motion contains both vanilla-class predicates and explicit mod geometry bindings. | Evaluate actual class inheritance, properties, anchors, and changing geometry per block family; a subclass match does not prove the anchor remains correct. |
| Fresh mob models and modded entities | EMF/ETF, Fresh, native rigs, and custom animation engines remain distinct. | Inventory renderer inheritance, custom item/equipment layers, juvenile/variant states, and resource replacements across all installed content. Player pose support does not qualify mobs. |

This table groups work; it does not exhaust the native item/entity/block registry. New registry subjects or custom action/render paths must be attached to their owning family or added here. Ordinary baked blocks can share an explicitly qualified unchanged path; changed geometry, custom renders, or unique actions need separate evidence.

## Attack pitch and animation ownership

The selected production adaptation uses Better Combat’s original source/fade clock, caps its added upward body/leg contribution at 20 degrees, and compensates the arm on all three axes. It preserves the incoming composed orientation instead of redistributing a scalar X angle. Keep server timing, reach, damage, native first-person behavior, and independent pose owners intact. [The pitch investigation](verification/animation.md#attack-pitch-and-animation-ownership) retains the failed scalar prototype and later production/control results.

## Lantern grip and profile selection

The correction applies only to the two admitted vanilla lantern IDs. Punchy’s first-person renderer can request a third-person display context, so that enum alone cannot separate the views. The generated exact-item profiles share the native grip/physics mount; third-person runtime correction uses the same player’s final native arm and retains equip scale. Resource admission and its startup selector must agree; do not leave an unconditional copy enabled when opting out.

The bundle contains no sampled replacement animation tracks. Stone Lanterns, worn lanterns, and foreign item profiles are separate consumers. Requalify effective resource precedence, native model children, both hands, reload, removal/re-equip, and opt-out behavior on updates. [The grip evidence](verification/animation.md#lantern-grip-and-profile-selection) retains the earlier stationary prototypes, pivot failures, and final production checks without treating those earlier holds as current release blockers.

## Filtered Moves overlays

The supported Moves parser must preserve underscores in canonical bone names such as `right_item` and `left_arm`. Its action-name normalization is a different operation. The optional production parser adaptation changes only overlay bone parsing; disabling it restores upstream behavior. [The original parser controls](verification/animation.md#filtered-moves-overlays) separate clip resolution, applicability, and actual item/arm consumers. A resolving clip alone does not establish the intended bone is animated.

## Touch’n Motion geometry coverage

The pinned 1.0.5 block-use implementation has dedicated targets for vanilla workstations and controls, Create cranks/valves/train controls and logistics surfaces, Aeronautics steering/typewriter controls, Simulated navigation-table contents, and several Supplementaries objects. Some declared providers are not installed; declarations for them are not current pack coverage.

Matching rules vary. Vanilla barrels and fence gates use superclass predicates; the crafting-table path also explicitly recognizes Visual Workbench. Create's valve path names its class and `create:*_valve_handle`; depot and several item-rest paths name exact classes/IDs. Generic panel bindings admit selected class families and use the interaction hit location, whereas cranks and steering controls compute dedicated moving contact geometry. These routes require different validation. Record missing geometry when no path applies; record unresolved geometry when a predicate matches but its anchor or runtime contract has not been qualified. Review Copycat and other replacement shapes against their actual visible surface rather than borrowing a vanilla anchor blindly.

The [predicate and placed-contact controls](verification/animation.md#touchn-motion-geometry-coverage) show why `ValuePanel` matches cannot be counted as supported interactions. Exact live block entities, selected behavior, held tool, hit point, and visible contact geometry need their own evidence.

## Candidate comparison boundary

FWA, Spatial GUI, and Hands-On Vanilla are research candidates, not selected dependencies or implementation targets. Diegesis is installed for Stock-Aid; that does not select or qualify the broader workstation integrations discussed here. Pin and inspect exact 1.21.1 NeoForge artifacts before making compatibility claims.

| Candidate | Potential contribution and overlap | Admission questions |
| --- | --- | --- |
| [Fancy World Animations](https://modrinth.com/mod/fwa) | Animates interactable world blocks, including doors, trapdoors, controls, containers, and lanterns; overlaps visible geometry consumed by Touch’n Motion and native addon renderers. | Check Copycat doors, custom block entities, Lootr/Fresh container models, swinging lantern ownership, shader paths, and moving ships. Its documented per-block/mod blacklist is a possible scoped exclusion, not a reason to disable all Create content by default. |
| Spatial GUI | Presents native screens on spatial panels; existing optional-integration design already covers Punchy, Moves, Touch’n Motion, InvMove, and recipe-viewer boundaries. | Preserve the existing saved design and its Full-panel, flat-geometry, optional-provider, and later modded-screen scope. Revalidate published API/mod-ID assumptions; do not activate that implementation goal through this audit. |
| [Hands-On Vanilla](https://github.com/Pocky-l/handson-vanilla) and [Diegesis](https://github.com/Pocky-l/diegesis) | Present workstation interaction in world with camera and input ownership; can intersect Visual Workbench and Touch’n Motion contact geometry, and Spatial GUI's screen presentation. | Establish which provider owns each workstation, camera, menu, slot hit-test, and hand pose. Review station-specific disabling, block replacement/subclasses, recipes/viewers, reach, cancellation, and multiplayer authority. Shared client-only labels do not establish coexistence. |

The linked upstream descriptions establish intended feature overlap only. No candidate installation or native coexistence test has been performed by this audit. Existing claims of compatibility with resource packs or Iris do not qualify this pack's particular render, camera, or interaction composition.

The exact published NeoForge 1.21.1 candidate inspection currently covers [FWA 1.3.10](https://modrinth.com/mod/fwa/version/hLXAMrG5), [Spatial GUI 1.12.0-hotfix](https://modrinth.com/mod/spatial-gui/version/NyZDdbS0), and [Hands-On Vanilla 1.2.6](https://modrinth.com/mod/handson-vanilla/version/PzLNIi5M) with the then-reviewed Diegesis 1.0.0-beta.19.4. Those research artifacts were hash-verified but not adopted by that scan. The selected Stock-Aid dependency uses a later Diegesis input recorded in the manifest; do not transfer the older source findings to it without checking the affected API. They supersede neither the saved Spatial implementation contract nor installed dependencies.

- FWA's bundled blacklist already excludes the `copycats` and `create_connected` namespaces, plus Create's train, copper, brass, andesite, and framed-glass doors. Preserve these existing exclusions before evaluating further ones. Its type selection includes vanilla superclass matching, and its compatibility code recognizes FA+Objects, Iris, Flashback, EntityCulling, and MoreCulling. Those hooks are source evidence, not a native combined test.
- Diegesis explicitly suppresses Spatial GUI's screen hook while a Diegesis focus screen/session owns the station. It also lowers/hides native first-person hands during that focus. This provides a source-level ownership strategy, but Punchy's separate hand renderer, Moves poses, and Touch contacts still need native qualification.
- Hands-On Vanilla supplies its own station input, slot/item motion, and EMI/JEI integration. Its inspected station helper triggers the native main-hand swing. No explicit Punchy/Touch adapter was found in the inspected candidate classes; that is not proof that their existing generic paths fail or succeed.
- Spatial GUI still registers `spatial_gui`, and the old `client.SpatialGUIConfig` class expected by Punchy's inspected adapter remains absent. Revalidate the existing mod-ID/API mismatch against this newer candidate rather than assuming a version update resolves it.

## Contextual camera and photograph actions

See the [original contextual camera and photograph actions](verification/animation.md#contextual-camera-and-photograph-actions) for exact subjects, action semantics, native outcomes, and remaining limits.

## Item action families

See the [original item action families](verification/animation.md#item-action-families) for exact subjects, action semantics, native outcomes, and remaining limits.

## Registered client extensions and availability

See the [original registered client extensions and availability](verification/animation.md#registered-client-extensions-and-availability) for exact subjects, action semantics, native outcomes, and remaining limits.

### Cookery ham carrying

See the [cookery ham carrying evidence](verification/animation.md#cookery-ham-carrying).

## Native item actions and use poses

See the [original native item actions and use poses](verification/animation.md#native-item-actions-and-use-poses) for exact subjects, action semantics, native outcomes, and remaining limits.

### Tavern shaker

See the [tavern shaker evidence](verification/animation.md#tavern-shaker).

### Death scroll availability

See the [death scroll availability evidence](verification/animation.md#death-scroll-availability).
