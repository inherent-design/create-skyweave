# Prison dimension

The first prison milestone is an unreleased exit-only development candidate. A dedicated content module bundled with Compatibility Patches supplies the generator, personal return nodes, temporary operator access, and guarded player/gear travel; pack-owned data supplies the dimension, profile, loot, and provisional models. Scoped native checks pass, while final delivery checks and the short owner playtest remain separate.

Use the [foundation operator guide](https://github.com/inherent-design/skyweave-compat/blob/main/docs/prison.md) for implemented commands and recovery, and the [content contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/prison.md) for current ownership, data, and qualification limits. The sections below retain the broader design; natural entrances, challenges, local warps, and finished seamless effects are later milestones. Nether access closure remains a separate [dimension policy](team-world-progress.md#dimension-access-policy).

## Experience and travel

Build an apparently endless, largely unmodifiable prison of corridors, labyrinths, liminal rooms, and courtyards. Offices, pools, service infrastructure, doctor4t's environmental work, and older Dimensional Doors Limbo supply references rather than required mods, copied assets, or new combat encounters.

Exploration provides compressed travel between Overworld island clusters. A distant main-cluster connection requires the player's genuine visit to that destination, discovery of its prison node, and stabilization inside the prison. These are separate facts; a locator query, remote view, or another player's progress does not establish the player's visit.

A smaller, riskier local-warp route can reach eligible satellites within the current cluster, including satellites not previously reached. Its uncertainty must remain recoverable and must not unlock unrestricted first visits to distant main clusters. Exact compression, costs, challenge rules, and cooperative sharing need gameplay iteration; persistent stabilization is the initial proposal, without assumed keys, decay, or upkeep.

Death returns the player through normal respawn, preserving valid personal beds. Keep existing YiGD inventory/grave behavior and intended recovery interactions. Team/home fallback integration is deferred; no new death penalty, keep-inventory rule, or world reset is selected.

## Entrances and courtyard nodes

Production entry uses a proximity-based entrance with a default 16-block effect range. The intended approach sequence is pattern/kaleidoscope/mirror/recursive texturing only, then color waves/patterns, then their combination, an extreme combined state, a fade to white, and quick arrival in the prison. Distance bands, timing, exposure, trigger geometry, and withdrawal behavior require tuning and supported configuration.

Return routes lead through hallways to courtyard nodes that appear to contain infinitely shrinking or expanding space. Inert nodes are gray and iridescent. Awakened nodes are pure white, still cast shadows, and have a pale or eggshell-yellow outline/enchantment-like effect. Their render bounds, collision, and interactions remain finite and stable.

Discovery, stabilization, awakening, and destination eligibility are unique to each player. Node appearance follows the observing player's state, so the same node can look inert to one player and awakened to another; placement and destination-mapping metadata remain shared. Generated return structures provide the normal exit rather than a destination menu or freely placed player portals.

[Ancient Remnants](worldgen-candidates.md#ancient-remnants-intake) is an optional entrance-template source or dependency candidate. Template reuse must follow actual licenses and dependencies, or use a newly authored replacement; it does not select the mod's worldgen or Elderheart/elder-core mechanics. Remove or replace unselected blessings, research rewards, spawners, and loot. Proximity entry takes the place of the core's gameplay role.

## Geography and generation

Use a dedicated dimension ID. Bind regional anchors to actual accepted Overworld cluster/provider identities and retain broad relative geography. The earlier 1:8 compression is a tuning proposal, not a universal lattice or guarantee of destination existence.

Separate a guaranteed regional route graph, architectural district grammar, bounded three-dimensional template assembly, and decoration/persistent interactions. Reserve routes and courtyards before decoration. Connectors describe openings, orientation, compatible types, elevation, clearance, support, fluid boundaries, and intentional closures. WFC and finite-state rules are candidates for bounded assembly and interactions; they do not replace guaranteed routes or safe landings.

Seed/profile/region identity and boundary ports must survive chunk request order, negative coordinates, concurrency, unload/reopen, and interrupted generation. Bound retries and backtracking, provide a valid fallback, and avoid an infinite solver or runtime island search on every player tick. Resource updates cannot silently regenerate occupied saved regions.

Final entry/exit placement needs explicit support for the Overworld route, Sky Archipelago islands, and the intended Skyweave world provider. Actual activation, jitter, clearance rejection, and saved generation identity determine whether a destination exists. Missing or rejected destinations may have inactive or damaged counterparts, but a planned marker is not saved terrain or a safe landing. No retroactive chunk copying or generation-safeguard bypass follows from adding the dimension.

## Authoring, configuration, and saved state

Begin with editable template/connector data and expand the supported data surface as mechanics are introduced. Generation rules and weights, loot, challenges/rewards, node mappings and access, effect controls, and interoperability policy need validated data/configuration owners. Document defaults, domains, application timing, and saved-world consequences; a reload must not imply regeneration of existing geography.

Nodes need stable IDs and validated destination references tied to dimension, provider, cluster, and world/profile identity. Derive island-to-node and node-to-island queries from one authoritative mapping. Permission-gated authoring commands must support node placement/registration, inert/awakened state for an explicit player, binding/unbinding, lookup from either side, and validation. Exact command spelling and mapping cardinality are implementation design choices, not existing APIs.

Keep shared node location/mapping metadata separate from each player's knowledge, awakening, and eligibility. Interruption, retry, rejoin, simultaneous interaction, and fresh save/reopen must preserve personal progress without duplicate charges, cross-player grants, or false completion. A local warp retains its attempt identity and validates a bounded destination set before travel, preventing reconnects from becoming free rerolls.

## Protection and transport

Protection is server-authoritative and dimension-scoped. Restrict ordinary breaking/placing, explosions, fluids, machinery, Sable assembly, modded tools, and teleport/network bypasses while allowing selected node, puzzle, and grave interactions. Adventure mode alone does not establish immutability.

Validate destination readiness, permissions, eligibility, support/headroom, fluids, bounds, and supported traveller state before committing travel. Bound preparation and preserve a coherent refusal/recovery path for timeout, disconnect, and invalidation. Arrival, death, relog, and interruption must not lose inventory/progress or leave an invalid position.

Custom seamless dimension transport is the selected route, without Immersive Portals or a wholesale port of it. The target is no visible loading/stutter, using the VFX/white wipe to mask unavoidable handoff jitter/artifacts; a see-through portal is not required. Investigate bounded destination preloading, parallel-loaded client worlds, and a possible Sable-assisted handoff against actual APIs and renderer/world ownership. None is a confirmed Sable capability or adopted architecture.

Measure frame stalls, readiness, memory, and context/resource lifetimes before selecting the implementation. If the seamless target demands disproportionate engineering, present the smallest masking/preload fallback and its visible limits for owner review. Separate loaded world/view contexts need independent dimension, camera, clipping, fog, effects, and resources, with correct restoration/retirement.

Transport is player-only, including normal carried inventory, equipped gear, and their saved contents. Dropped-item entities, mobs, projectiles, mounts/passengers, vehicles, and assembled Create/Sable machinery do not cross; unsupported riding/carrying states must refuse safely without moving, losing, duplicating, or dangerously detaching another entity. Full-pack support means this journey coexists correctly with the selected providers and renderers, not that all entity types can cross.

Create/Sable vehicle transport is a possible post-release/post-MVP concern. It is not a first-release target, prototype requirement, or reason to delay the five playable milestones.

## Effects and rendering

Rebuild appropriate VFX ideas for native object, spatial/view, and transition consumers. Shared mathematics is a reuse opportunity, not an adopted experimental Replay implementation or proof that native and Iris images will match. Liminal Library and existing Veil/native facilities remain candidates for specific services after source, artifact, and license review; keep one owner per pass, target, and resource lifetime.

Shader-off clients need coherent navigation, atmosphere, state cues, and crossing behavior. Integrate the selected Iris chains deliberately and test affected Sodium, Create/Flywheel, DH, and moving-provider paths. Essential state must remain legible with reduced motion and without relying only on color or audio.

An effect source needs world/object identity, bounds, activation, falloff, observer-local intensity, and retirement. Leaving range, invalid travel, pause, reload, resize, dimension change, and disconnect must clear or restore the correct state. Cosmetic distortion must not silently change real collision or topology, and a failed crossing must not leave a white screen.

## Iteration and verification

The first playable slice is exit-only: temporary command/test entry, a connected generated region with a courtyard, editable initial templates/loot, operator node/mapping controls, and a safe return to an Overworld island. It does not require natural Overworld entrances or finished VFX. Prove protection, mapping/refusal, normal death/grave recovery, and fresh save/reopen before expanding variety.

Develop generation and authoring reliability, challenges and earned connections, production entry/effects and custom transport, then final world/progression integration through separate playable checkpoints. Test the risky transport and native-effect assumptions early. Each checkpoint includes affected automatic/native checks, representative owner play, feedback, revision, and regression checks; the canonical task plan owns the milestone checklist rather than duplicating it here.

Final qualification covers an actual first trip, repeat/cooperative use, supported provider/traveller/renderer scope, data edits, reload, lifecycle/recovery, and representative generation/rendering/retained-data cost. No implementation, dependency installation, live-world change, or release is selected by this design guide.
