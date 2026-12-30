# Accepted pack decisions

This page records direction and rationale. Domain guides own current settings and contracts; verification owns tested inputs and limits. Git and release notes preserve superseded implementations.

<a id="identity-and-progression"></a>

## Make geography matter

Create: Skyweave combines island exploration, Create production, and Aeronautics transport. Evaluate useful outward and return journeys, cargo, fuel, and repeated use. Earlier technologies should retain roles through natural resource constraints and alternatives rather than compulsory recipe gates. [Progression](progression.md) owns the routes and unresolved overlaps.

Skyweave is the separate civilization mod. Automated Logistics is deferred because that system should own service/route authority; the pack does not claim a simulated economy or contextual NPC behavior.

## Use capability quests without recipe locks

FTB Quests and FTB Teams are the selected authoring/progress system. Capability chapters cross mod boundaries, and completion/reward claims need observable definitions. Questlog retains legacy content without a competing authoring system. See [quest design](journal.md), [authoring](authoring.md), and [team/world policy](team-world-progress.md).

Rewards supplement further use instead of replacing scarce discoveries. Team completion, individual/team rewards, and world milestones remain distinct. Team-specific onboarding, homes, and reset policy are deferred. Initial secondary-island spawn recovery has its own implemented scope; the [prison dimension](prison.md) remains planned content.

## Keep flight roles distinct

Elytra retain vanilla steering and firework propulsion. Do a Barrel Roll was removed after reported movement/rotation jitter; the cause remains unresolved. Ordinary banking/smoothing does not explain that report. Aileron's heat-assisted routes and rechargeable boosts remain ideas; its adoption needs separate correctness and integration work.

The earlier Reliable Gliders heat-updraft direction is superseded by Parachutist wingsuits, canopy rigs, and backpack canopy modules. Do not carry its removed recipe or repair requirements into the replacement. [Equipment](equipment.md#parachutist-wingsuits-and-canopies) owns acquisition, migration, deployment, and their limits. Phantom membranes repair vanilla Elytra and are not Canopy Assembly ingredients.

<a id="geography-and-settlements"></a>

## Preserve world identity and settlement purpose

Ordinary Sky Archipelago worlds use the accepted CONSISTENT spacing policy rather than a seed-wide DYNAMIC scale. The original review matched its seed at 1494; that historical comparison does not make DYNAMIC defective or set the expanded preset's geometry. [World generation](worldgen.md) owns current values and saved-world boundaries.

The expanded preset uses Compat's separate geometry and island-relative geology/clearance. Keep its configuration with the saved world. Sky Villages was selected over Create: Sky Village; floating settlements sit around sampled terrain rather than arbitrarily in the void. Foundation ore/crop rules limit easy stripping while retaining useful supplies. [Structures](structures.md) owns placement and resource evidence.

## Keep the construction set focused

The intake selection retains Rechiseled, Offgrid, and Copycats+. Macaw’s Fences and Walls and Stairs preserve existing builds. Other Macaw’s projects, Additional Placements, and the Refurbished stack are outside this selection. Existing saves can contain provider-owned blocks and inventories.

The [November 14 removal](https://github.com/inherent-design/create-skyweave/commit/17b90139857cb946da6bebb6b2bade54725328d7) explicitly retired Bridges and Lights and Lamps. Bridges returned in the [December 3 settings and renderer update](https://github.com/inherent-design/create-skyweave/commit/6f952bd3b3db56f7283bedf204c4928bd9e25740), without a recorded reason for reversing that selection; the removal is restored. Reintroduction requires a deliberate content decision. Optional empty EMI groups and Debug World selectors do not establish that a provider is selected or authorize installing it.

<a id="rendering"></a>

## Scope rendering changes to their problem

SeedGen is excluded because vanilla-noise reconstruction does not match island terrain. DH rendering is enabled following player testing; shaders are optional. Neither choice is a cross-platform benchmark.

DH Polygon Fix supplies the two-integer polygon query required by DH 3.3.3. The patch's 1.0.2 release retains the 1.0.1 runtime correction. Its [published checks](https://github.com/mannie-exe/dh-polygon-fix/actions/runs/39382246888) and [integration record](verification/integrations.md#dh-polygon-fix) preserve the earlier Apple/Mesa and transformation scope. Other native graphics crashes are not attributed to this defect by association.

Shader presets reduce reflection sampler pressure and shadow distance. [Sampler measurements](verification/integrations.md#shader-sampler-controls) retain exact inputs; they do not establish a fixed-scene FPS gain. Resource choices favor vanilla materials and selective model changes. Icons was rejected for visual clutter. Use explicit resource priority and the owning [resource-maintenance](patches.md#visual-patch-boundaries) and [Atlas](visual-resources.md) records for accepted/pending selections.

<a id="distribution-and-preservation"></a>

## Separate distribution from local state

Reference profiles are the default; they reference dependencies and carry authored configuration and maintained patches. Publishing requires its own authorization, matching versioned tag, and verified hosted assets. [Release preparation](releasing.md) owns the procedure.

Pack gameplay rules default to managed ownership, with justified seeds for player/operator preferences and native-owned files. Editability alone does not make a file a seed. [Installation policy](authoring.md#installation-file-policies) owns those decisions; [installation maintenance](installations.md) preserves local state and [packaging](packaging.md#reference-bootstrap) owns the engine/bootstrap contract. No normal update implies world regeneration.
