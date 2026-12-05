# Longshot interactions

Longshot review covers interactions whose useful range can exceed the assumptions of their native aiming, projectile, attachment, networking, rendering, or chunk-loading paths. Connectors, grappling hooks, plungers, and cannon projectiles have different contracts. Increasing one configuration value does not qualify the others.

The source review defines a first repair sequence: connector range/terminal order and ammunition custody, Skybound movement validation, then loaded-only query and ordinary tracking/rendering qualification. These are proposed adaptations, not installed features. Longer flight profiles, DH-assisted targeting, deliberate terrain loading, and extended physics remain gated by their authority, lifecycle, and measured cost. Weighted ejectors retain a 64-block range; chaining stations is the intended way to extend that route.

The broader [world-runtime program](world-runtime.md) owns coupled water, renderer, lifecycle, and profiling adoption. This page retains the action-specific pack constraints; proposed runtime selectors and geometry belong to Compat.

## Owning references

| Reference | Owns |
| --- | --- |
| [Connection limits](progression.md#ropes-and-connection-limits) | Current authored ranges, units, configuration owners, and independent link-system limits |
| [Ballistic limits](progression.md#ballistic-limits) | Exact reviewed mechanisms, calculated reach, and source-versus-gameplay qualification limits |
| [Connector compatibility](compatibility.md#throwable-rope-connector-ranges) | Optional startup adaptation and supported native dependency boundary |
| [Compat Longshot design](https://github.com/inherent-design/skyweave-compat/blob/main/docs/development/longshot.md) | Proposed optional keys, exact implementation seams, dependency order, and acceptance controls |
| [Content triage](content-triage.md#sable-and-moving-machinery) | Native ownership, moving frames, custody, and review routing |
| [Input ownership](keybinds.md) | Controls, custom dispatch, modifiers, and player preferences |
| [Performance investigation](performance.md) | Workload construction, profiling, and cost evidence |
| [Dependency maintenance](patches.md#update-sequence) | Coupled updates, native replacement checks, and adaptation retirement |

Maintain those owners rather than copying their settings into another manifest. This page owns cross-system review requirements and routes findings back to the appropriate guide. Personal discovery tasks and run narration stay outside the repository.

## Separate the bounds

For each selected action, identify its configured and effective limits, units, coordinate frame, and distance shape. Trace target selection, launch speed/gravity/drag, flight lifetime, swept collision, attachment separation or rope path, client tracking, render/frustum bounds, available collision data, and simulation residency. A straight-line distance, a bent rope length, a horizontal launch range, and a server interaction check are different quantities.

Use the actual selected artifact and consumer. Test world, plot, local, and body conversions with translated, rotated, tilted, and moving cases when applicable. Preserve native velocity inheritance and impact callbacks exactly once. Configuration persistence and a successful startup are separate from an observed shot, attachment, landing, or long-running constraint.

The reviewed connector checks range after native impact processing; placement and refunds therefore need a terminal transaction before longer flight. Preserve the distinction between unpaid player shots, prepaid ammunition, dispensers, and creative use. A mounted source's position/type is insufficient identity after replacement. Skybound's custom movement handler needs numeric and authority validation, but native post-detach air-friction movement must remain supported. These are source findings; native exploit and flight qualification remain separate work.

Plunger separation already has a native server setting, `equipment.maxPlungerLauncherRange`; its 48-block correction ray is independent. Simulated checks rope endpoints with a strict distance comparison and constructs points proportional to rope length. Do not promise an exactly 255-block attachment or constant physics cost from the configured ceiling.

## Distant terrain and loading

DH coverage can inform presentation or candidate selection; coarse visual data cannot authorize damage, attachment, placement, or full-voxel collision. Distinguish saved data, loaded chunks, block/entity ticking, and ready LOD rendering. Unknown coverage is not empty terrain. A visible destination alone does not establish collision or simulation along the intervening route.

Native connector tracking also requires the projectile's chunk to be tracked by the receiving player. Raising a tracking radius does not remove that interest gate. Sable modifies native clip/projectile/Create rays; replacing them with a plain block getter can discard moving-body intersections. Qualify the selected native path before claiming loaded-only, frame-correct collision.

Speculative aiming, previews, and effects must not silently activate distant physics or load terrain. Discovery may evaluate deliberate, server-admitted asynchronous loading for an actual action. Loading existing saved chunks and generating missing terrain are separate policies. Reify required regions, quotas, concurrency, backpressure, cancellation, ticket ownership, and release before adopting either. Measure cost rather than choosing arbitrary timers or assuming a larger view distance solves it.

Big Cannons already has a separate native loading owner. The authored `createbigcannons-server.toml` enables both projectile and smoke-cloud chunkloading; projectiles queue requests through Ritchie's Projectile Library. Review that producer, its manager, actual cleanup, and cost before proposing another loader. In the reviewed library, `loadChunkNoGenerate` can request FULL promotion after receiving a protochunk; its name is not a no-generation guarantee. The generic native FULL-chunk future's false ticket flag also does not establish saved-only behavior.

## Ballistic limits

The [Longshot review above](#separate-the-bounds) owns cross-system discovery requirements for extended targeting, presentation, server authority, and deliberate loading. Current settings and the observations below remain separate from proposed future ranges.

Range settings are separate from the flight model, attachment rules, client tracking, and loaded simulation area. The current review uses the selected released JARs: throwable connector 0.4.3, Skybound 1.1, Create 6.0.10, and Simulated 1.3.2 before the current 1.3.3 migration. Requalify version-sensitive observations against the runtime candidate; these are retained source findings, not new 1.3.3 flight qualification. Newer upstream connector source is not evidence of behavior in 0.4.3.

| System | Actual limiting mechanisms | Consequence of a larger range setting |
| --- | --- | --- |
| Throwable connector | Hand speed 1.5 blocks/tick; both launchers use fixed speed 3. Vanilla air drag is about 0.99 per tick and gravity 0.03 blocks/tick². Mounted pitch is limited to ±30 degrees. The distance check is radial from the launch origin. | Hand velocity is configurable; launcher velocity is not exposed in the selected addon config. A larger range cap changes neither speed nor gravity. Equal-height mounted reach is about 153 blocks in a simplified static-air estimate, before muzzle corrections and moving frames. |
| Connector startup | Its COMMON-config listener limits all three ranges using Simulated's rope ceiling. When that SERVER config is unavailable, the lookup catches the failure and substitutes 40. | Above-40 authored launcher values can be reduced before the real 255-block ceiling loads. With Compat’s optional `throwable_rope_connector.range_limits` adaptation enabled, configured values remain intact; effective readers apply the loaded server ceiling, including zero. JSON/TOML editing alone cannot repair the native lifecycle boundary. Existing saved values already reduced to 40 need an explicit owner-selected restore. |
| Connector presentation | The projectile type declares a base tracking range of 4 chunks (about 64 blocks before server scaling) and update interval of 10 ticks. It also inherits ThrowableProjectile’s size-based render-distance test: its 0.25-block dimensions yield about 64 blocks at ordinary client scaling. | Tracking may end before a 128-block shot does. This is a source-identified visibility risk, not a captured disappearance. Review server tracking, client render distance, frustum bounds, and rope-trail geometry together before changing packet cadence; shared client prediction means a ten-tick interval is not proof of visible stutter. |
| Skybound | Default launch speed 2 plus positive shooter motion along the throw; base gravity 0.1 times its multiplier, with air drag. Registered customization bounds are rope length 1–255, throw speed 0.01–5, and gravity multiplier 0–8. Rope bends consume the available path length. | A longer rope does not launch the hook farther by itself. A stationary default shot has only about 35 blocks of equal-height reach in a simple air model, while falling, lower targets, movement, and customizations change its useful reach. Existing customized items retain their values. |
| Skybound movement | Current horizontal and upward speed caps are each 4 blocks/tick before its slowness factor. Its vertical cap applies to positive upward motion, not all falling speed. Create/Sable attachment tracing uses a separate guarded flight path near moving geometry. | Hook flight, rope allowance, and player movement are separate controls. Preserve moving-frame collision and rope-wrap behavior when tuning; no hook changes are selected by this review. |
| Simulated plunger | Gravity-affected projectile, normal corrected launch velocity 1.35, fixed 48-block aim-correction ray, and a separate 64-block owner/pair separation limit. Pull strength stops growing with separation after its 12-block force-vector clamp, before mass/timestep scaling. | Raising the separation setting alone does not improve aim correction, flight, or pulling strength. It is a temporary pulling/attachment tool, independent of Simulated's 255-block rope-connector allowance. |
| Create weighted ejector | Its native solver recalculates launch velocity for the selected destination, then applies separate horizontal and absolute vertical clamps. At 64, the solver retains a 64-block horizontal destination with finite flight time. | This scales differently from a fixed-speed projectile. A valid calculated trajectory is not a measured landing: intervening blocks, movement inputs, equipment, and moving launch surfaces still need gameplay checks. |
| Create potato cannon | Projectile gravity and drag depend on its ammunition type; the projectile applies its own movement update. | Connector or ejector range changes do not affect it. Any later ammunition rebalance must inspect the selected ammo definition and its native callbacks rather than applying one global projectile adjustment. |
| Create Big Cannons | Ammunition JSON owns per-projectile gravity, drag, and charge requirements; propellant JSON owns charge strength. The pack enables Sable projectile velocity inheritance. | Artillery has its own data-driven profiles. Rope/ejector limits do not scale shell range; retain its existing moving-ship integration when reviewing later ballistics changes. |

The air-flight estimates are calculations, not observed shots. They assume a stationary origin, equal-height destination, and no intervening collisions; they omit muzzle offsets, holder motion, rope bends, and Sable transforms. None of these range settings grants chunk tickets or makes DH terrain into loaded collision data. Do not force distant terrain loads as a side effect of aiming or previewing a shot.

The optional startup adaptation addresses the configuration mutation. Qualifying projectile tracking across the configured range is the next separate engineering step. Keep optional repairs local to their native owner. Retain swept collision, launch-origin and moving-target frame conversions, server attachment authority, and missing-host cleanup. Broader flight-profile changes should come with useful aiming feedback and an actual range/height test, rather than globally changing projectile gravity or speed.

## Authority and qualification

Keep native server authority over target identity, reach, line of sight, permissions/protection, ammunition, inventory, and world mutation. Validate finite values, dimensions, session/ship identity, stale results, replay, partial failure, and consumption/refund behavior. Missing or replaced targets, disconnect, death, teleport, unload, and disassembly must release owned work and constraints without duplicate effects or orphaned tickets. A load request is also a potential resource-exhaustion path.

Compare unchanged and proposed behavior through meaningful action-specific cases, including OFF/absent dependencies, lower/zero ceilings, unavailable terrain, moving frames, and remote clients where claimed. Record actual shots and outcomes separately from mathematical estimates. Measure affected tick/frame latency, CPU, allocation/retention, packets, loaded/ticking chunks, and physics work. Retain traceable refusal reasons and explicit unqualified scope; no global reach, projectile, or loading rewrite follows from discovering one narrow defect.
