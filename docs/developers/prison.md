# Prison dimension

The prison is accepted planned Create: Skyweave content. Its generator, entry/exit structures and presentation are not implemented. Nether access closure is a separate policy owned by [team/world progress](team-world-progress.md#dimension-access-policy); retaining a registered but inaccessible Nether does not implement this dimension.

## Experience

Build a largely unmodifiable, apparently endless prison of corridors and liminal rooms. Use doctor4t's environmental work, Backrooms offices/pools and Dimensional Doors' older Limbo sky/effects as references, not a requirement to install or copy those mods. Begin with atmosphere, generation, lighting and restrained camera/shader effects. No new mobs or combat encounters are requested.

Exploration provides compressed travel between Overworld island clusters. A main cluster must have been genuinely visited before its return connection is eligible; the player must still find and stabilize that connection from inside the prison. There is no arbitrary exit or player-built portal: generated return structures provide the normal way out. Production entry mechanics, stabilization activity, persistence costs and cooperative sharing need gameplay design and testing. Death deliberately returns the player through normal respawn, preserving valid personal beds. Team/home fallback policy and its integration are deferred. Preserve existing YiGD inventory/grave behavior and permit its intended recovery interactions; do not invent a new death penalty or keep-inventory policy.

A smaller, dangerous and randomized local-warp route can reach eligible satellites within the current cluster, including satellites not previously reached. Keep it distinct from returning to known distant main clusters. Its uncertainty, recovery and progression role need playtesting; Nether/End resource substitution is optional rather than a requirement for the dimension.

## Geography and exits

Use a dedicated dimension ID rather than changing `minecraft:the_nether`. Bind prison macrocells to accepted Overworld cluster cells. A provisional 1:8 scale maps the present 2,400-block lattice to approximately 300-block prison intervals; the scale remains a tuning proposal.

Actual activation, jitter, clearance rejection and saved generation identity determine whether a destination exists. Active return structures lead to a validated generated landing. Missing/rejected destinations may have damaged or inactive counterparts. Planned metadata is not proof of saved terrain or a safe landing, and the scale alone does not establish teleport behavior.

Room/corridor connectivity must be deterministic across chunk boundaries and provide meaningful routes between return structures. Keep layout generation independent of player visitation order and runtime island searching. Separate generated regional routes, architectural rules, bounded three-dimensional room assembly, and persistent room/connection states. WFC and finite-state rules are candidates for those jobs, not substitutes for guaranteed routes or safe landings. Entry method, structure distribution and room variants still need design; no portal-ignition effect is enabled by documenting a future hook.

## Protection and presentation

Protection is server-authoritative and dimension-scoped. Restrict normal breaking and placing while allowing the chosen return and grave interactions. Review explosions, fluids, machinery, Sable assembly, modded tools and teleport facilities; Adventure mode alone does not establish immutability. Arrival, death, relog and disconnect recovery must not leave an invalid player position.

Custom sky/fog effects and shader-lab mappings must target the prison ID explicitly. Shader-off clients need coherent navigation and atmosphere. Native object, proximity and spatial effects require their own implementation, with Iris integration where needed; the experimental Iris/Complementary pipeline is not a shader-off implementation. Provide reduced-motion controls and state cues that do not depend only on colour or sound.

Seamless view-through crossings and non-Euclidean passages are an explicit investigation and delivery packet. Evaluate actual Immersive Portals (Neo)Forge candidates with the real pack and selected native/Iris paths before adoption; upstream compatibility tables do not establish our result. Basic generation and early gameplay can use temporary test transport while this packet progresses, but an ordinary teleport is not final seamless-portal acceptance. Keep destination-view state and access checks separate from the main camera, and review supported traveller types explicitly.

Keep new content generation/assets separate from Compat's small spawn/access policies, whether it eventually ships as a dedicated module or an optional world pack. Develop in playable batches: initial generation/testing; generation, decoration and template refinement; mechanics implementation and redesign; progression review; and final effect timing, polish and cost checks. Each batch includes gameplay feedback and affected regressions rather than deferring play until all content exists. The initial implementation should prove one connected region, find/stabilize/return, protection, death/grave behavior and save/reopen before expanding room variety. No implementation, dependency installation, world change or release is selected by this design update.
