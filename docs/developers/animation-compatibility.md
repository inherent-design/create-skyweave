# Animation and model compatibility

Main retains native item presentation, Better Combat attacks, Touch’n Motion contact poses, Fresh mob/object resources, and world-animation owners. Punchy, Punchy Moves, Fluid & Foolish, Punched Backpacks, and pack-owned grip/gesture bundles are preserved on `punched-3D`, not selected here.

## Audit coverage and status

Existing animation and input captures describe their recorded source cohort. Removing providers makes that cohort historical; do not relabel its registrations, Moves groups, or renderer results as a fresh Main capture. Source inventory remains available through `scripts/audit-animation-resources.py`; a declaration is not visual or gameplay acceptance.

The source cut does not qualify every retained pose, action, shader, or moving-ship combination. [Verification](verification/animation.md) retains executed evidence, while the current dependency and resource owners determine which paths can run.

## Renderer ownership

| Concern | Current owner |
| --- | --- |
| Native first-person item use and custom item renderers | Minecraft and the item-providing mod |
| Melee timing, permitted hits, and attack poses | Better Combat and native gameplay |
| Contact/interaction poses | Touch’n Motion and its optional qualified adapters |
| Mob/object model animation | Fresh resources, EMF/ETF, and native renderers |
| General world animation | Fancy World Animations |
| Hanging lantern/attached-chain motion | Swinging Lanterns, with conflicting FWA channels disabled |
| Held/wall lantern posture and selected block effects | Amendments and native providers |
| Pane/material/render-frame corrections | Independently optional Compat features |

Provider absence must leave Compat units inactive before foreign targets resolve. Retained standalone Compat integrations remain independently gated. Retired player-rig APIs and probes are absent from current Main; their old source belongs to the preserved branch.

<a id="selected-repairs-and-unresolved-work"></a> <a id="continuing-interaction-review"></a> <a id="registry-and-action-queries"></a> <a id="current-content-review-surface"></a> <a id="attack-pitch-and-animation-ownership"></a> <a id="lantern-grip-and-profile-selection"></a> <a id="filtered-moves-overlays"></a> <a id="selected-and-deferred-presentation-providers"></a> <a id="contextual-camera-and-photograph-actions"></a> <a id="item-action-families"></a> <a id="registered-client-extensions-and-availability"></a> <a id="cookery-ham-carrying"></a> <a id="native-item-actions-and-use-poses"></a> <a id="tavern-shaker"></a> <a id="death-scroll-availability"></a> <a id="lid-and-umbrella-first-person-rendering"></a> <a id="blocking-impacts-and-umbrella-descent"></a> <a id="cooking-particles-and-sound"></a> <a id="hose-mode-and-tank-actions"></a> <a id="dough-and-package-gesture-experiment"></a>

## Selected world-lantern ownership

Swinging Lanterns owns supported hanging-lantern and attached-chain motion, reactive physics, and its native player pass-through collision policy. Install it on both physical sides. Disable FWA’s lantern and chain channels through its native settings; its other selected animations remain available. Its native handoff also excludes supported lanterns from FWA. Standing lanterns and Amendments wall lanterns retain their native owners unless a supported handoff explicitly applies.

Amendments retains the selected held-lantern posture. Main uses Luminous Lanterns’ standing and hanging models, block textures, and GUI icon artwork; the icon retains vanilla flat-item geometry. Modefite and Compat bridge its item definitions to Minecraft 1.21.1. The repaired Luminous archive changes only twelve rotation records to the native single-axis format. Swinging Lanterns consumes the selected hanging block-state model, and Compat preserves that explicitly supplied model when its item-render helper is used.

Main uses Minecraft’s ceiling-chain model and texture. The former Simple 3D Chain geometry, extruded lantern handles/links, and managed Punchy/Moves grip resources are preserved on `punched-3D`; they are not active Main fittings. FWA’s lantern and chain channels remain disabled so Swinging Lanterns owns their motion. Earlier [native qualification](verification/animation.md#refreshed-adoption-cohort) retains its tested cohort and scope; it does not qualify the reduced selection’s close-up link alignment, held fitting, shaders, moving constructs, or owner acceptance. The owner accepted the reduced selection’s dedicated normal/soul lantern and chain review scene. This acceptance does not extend to untested shaders or moving constructs; review those contexts before adding new offsets or restoring elective geometry.

## Waterlogged scaffolding and bubble columns

Resource Patches adds Create's andesite, brass, and copper scaffolding to Amendments' supported `bubble_column_passable` block tag. Entries are optional and additive. Amendments retains its water-fluid and configuration gates, keeps the scaffold block in place, and reads through eligible grates to find the column below. Dry scaffolds, general Copycat blocks, and unrelated shapes are not included. A native OFF → ON → OFF review qualified the byte-identical tag through a temporary datapack: upward and downward columns crossed wet andesite scaffolding only while enabled, source removal retired the bubbles, and dry scaffolding remained ineligible. Vanilla water and copper-grate controls passed. All three scaffold IDs resolve to the same native class; the actual column fixture used andesite. The run restored the original enabled/disabled datapacks and feature flags, removed the temporary pack and all 216 fixture cells, and passed the three ordinary interaction controls. This covers block-state propagation and identity, not entity lift, paid bucket placement, client effects, or remote behavior.

## Cakes, lily pads, and signs

The selected Amendments registry admits only vanilla cake as a conversion base in this tested cohort. A native Survival server-API review preserves full-hunger refusal, consumes one additional cake when stacking, and awards two hunger points and one slice statistic for one bite. The resulting facing and bite state survives the native state codec. This is representative action and cost evidence, not every bite, candle, waterlogged state, or physical input path.

Visual Patches remains the selected 3D lily-pad model. Native placement of one plank on a pad stores the original pad state, and the native BE save/load round trip preserves it. The stored model retains all 48 selected quads, their sprites, UVs, normals, and biome tint, with only Amendments' native vertical translation. Native plank removal restores the pad and water, and natural pickup returns the single plank. These are server-action and explicit native baked-model consumer checks; the two discovery frames do not qualify the final GPU mesh or every camera view.

Amendments' native pixel-consistent path provides all 22 eligible ordinary sign models in this cohort. The 22 hanging signs remain outside that path and retain their separate renderers; zero ordinary block-model quads there do not imply invisible signs. A bounded asset-JSON scan of current Cookery, Tavern, Refurbished Furniture, and Hands-On Furniture finds no literal vanilla sign-material reuse requiring a texture bridge. Custom dynamic render paths, sign text, and final renderer/shader behavior remain separate coverage. No additional cake, lily-pad, or sign adapter was needed for these checks.

## Touch’n Motion geometry coverage

The pinned 1.0.5 block-use implementation has dedicated targets for vanilla workstations and controls, Create cranks/valves/train controls and logistics surfaces, Aeronautics steering/typewriter controls, Simulated navigation-table contents, and several Supplementaries objects. Some declared providers are not installed; declarations for them are not current pack coverage.

Matching rules vary. Vanilla barrels and fence gates use superclass predicates; the crafting-table path also explicitly recognizes Visual Workbench. Create's valve path names its class and `create:*_valve_handle`; depot and several item-rest paths name exact classes/IDs. Generic panel bindings admit selected class families and use the interaction hit location, whereas cranks and steering controls compute dedicated moving contact geometry. These routes require different validation. Record missing geometry when no path applies; record unresolved geometry when a predicate matches but its anchor or runtime contract has not been qualified. Review Copycat and other replacement shapes against their actual visible surface rather than borrowing a vanilla anchor blindly.

The [predicate and placed-contact controls](verification/animation.md#touchn-motion-geometry-coverage) show why `ValuePanel` matches cannot be counted as supported interactions. Exact live block entities, selected behavior, held tool, hit point, and visible contact geometry need their own evidence.

## CarryOn critical-action continuation

The combined Compat candidate separates stacking custody from player-passenger synchronization. The first retains the original carried entity when native spawn or mount refuses; the second routes Minecraft's original passenger snapshot to the player acting as its vehicle as well as existing observers. Keep native CarryOn permission, size, stacking, and entity identity rules. These are runtime repairs, not resource-pack offsets or forced client rides.

Root, Replay Studio, and Shader Lab select the matching runtime. Published release evidence and any later local candidate retain separate source identities. Native original/enabled/OFF server controls cover bee/chicken near/far placement, spawn/mount refusal, exact custody, and native packet retirement. An actual receiving client reproduces the original attachment failure and observes corrected movement with the repair. Current paid cauldron/fire-charge controls, cake/lily costs and restoration, native bubble-column behavior, potion depletion, lantern physics, and water/jukebox action/reset components are qualified within their recorded scopes. The separate actual placing-client control observes native tracking of an arranged receiver through movement and retirement. Its receiver uses a mock endpoint, and the actual receiving-client control uses an arranged placer. These separate roles do not establish simultaneous two-client TCP, final fitting, moving-frame, shader, or replay behavior. The existing swimming choices and deferred fitting scope remain unchanged.

## Item models and placement

Use the item's native model and renderer unless an independently selected correction requires otherwise. Keep native Use/attack admission, inventory custody, ingredients, outputs, and animation clocks. Camera or pose presentation must not grant an action, duplicate an effect, or change hit timing.

Trace the affected item from use or placement to the view that shows the problem. Compare only the hands, camera views, display contexts, or equipment layers that share that path. Use a real observing client for a synchronization claim. Keep placement, collision, and generation identity intact.

## Investigate an attachment

For a misplaced headpiece, identify the actual entity type, equipped stack, renderer, model part, and resource that supplies the visible layer. A block name or texture theme can suggest a provider without establishing which model drew the item.

Compare the same subject, equipment, pose, and camera with Fresh Animations enabled and disabled. Record dependent patches that change with it and check the effective EMF/ETF model. If the mismatch survives both selections, follow the native equipment layer before adjusting any resource. Use an unaffected attachment as a control, then repeat the failing view after a correction.

## Review and maintenance

Follow [new-content triage](content-triage.md), [visual resources](visual-resources.md), and [input ownership](keybinds.md). Start with a reported discrepancy or a change that can affect a specific action or effect. Reuse matching gameplay, placement, and movement results. For example, if a grapple releases correctly but a hand stays raised, check the release event and pose retirement before repeating any travel checks.

For a missing or duplicate world effect, follow the winning resource and settings through the block event or packet to the sound, particle, or renderer. Check FWA and Sable frame conversion when the mismatch follows a moving build. A packet can establish delivery. Visible alignment and audible duplication require observation at the receiving end.

The [pack feature settings](../../overrides/common/config/skyweave/skyweave_compat-features.properties) request FWA cauldrons and jukeboxes, Touch’n Motion cauldron contact, Subtle Effects cauldron particles, and the Amendments dye heat repair. Check actual activation on the affected side. The separate Redstone Tweaks reader is outside this selection.

The preserved branch owns its former fitting, bone/overlay, nocking, hand-pass, grip, and gesture work. Reintroducing that stack requires a coherent source selection and qualification; do not copy individual stale resources into Main to suppress a missing-provider diagnostic.
