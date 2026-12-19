# Building weights

Sable assigns unclassified colliding blocks a mass of 1.0. Its built-in categories include 0.25 for lanterns, bars and wooden stairs, 0.5 for planks and stone stairs, 2.0 for natural stone and 4.0 for most storage blocks. These are gameplay units, not physical material densities.

The upstream `sable:super_heavy` tag includes `c:storage_blocks`. NeoForge includes dried kelp blocks in that storage tag, so dried kelp inherits mass 4.0 alongside diamond blocks; this is not a pack-authored kelp weight. A future weight review should distinguish stored materials and consider explicit exceptions or revised classification rules. No kelp or storage-block mass change is selected here; preserve current upstream behavior until that review.

The shared resource JAR extends Sable's existing mass tiers through optional, additive block tags. Class inheritance, resolved tags, collision states and upstream counterparts determine membership; a missing explicit weight is not automatically a defect. The policy favors equivalent construction choices over physical density estimates.

| Family | Mass convention |
| --- | --- |
| Macaw stone paving, platforms and finished slabs/stairs; Rechiseled Create connecting slabs/stairs; Power Grid copper-plating slabs/stairs | 0.5; double slabs use Sable's existing 1.0 override |
| Macaw wooden paths, platforms and ledges | 0.25, matching wooden partial blocks |
| Macaw windows, panes, rods, shutters, garage doors and portcullises | Thin panels/bars/doors use 0.25 per colliding position; full glass and thick masonry windows retain 1.0 |
| Copycats ordinary and iron doors | 0.25, matching that mod's already classified sliding/folding doors and trapdoors; copied-material behavior is unchanged |
| Macaw balconies | Connected wooden rails use 0.25 and stone rails 0.5; empty collision states remain zero |
| DnD lamps/frontlights, Factory jars, Interiors tables, thin Bells & Whistles fittings, Escalated handrails, DnD catwalks/bolts, Create Deco bars | 0.25, extending existing lantern, jar, furniture and thin-fixture conventions |
| Interiors seating, DnD cogwheels/belt, Bits 'n' Bobs encased shafts/cogs/poles, Connected crank wheels, Vibrant Vaults stock links, Lootr barrels/trapped chests | 0.5, matching their Create/vanilla counterparts |
| Connected sequenced pulse generator | 0.25, matching Create's diode-family blocks |
| Bits 'n' Bobs brass lamp | 0.5, matching that mod's existing lightbulb/headlamp policy |
| DnD recolored flywheels | 4.0, matching Create's flywheel; large fans sharing the implementation class are excluded |
| Redden's carved lanterns and narrow stone pillars | 0.5 per component, following finished partial stone; miniature lanterns use 0.25. Lit/unlit and waterlogged variants share their classification. Broad columns and large masonry lanterns retain 1.0 |

These additions fill missing classifications without replacing upstream mass assignments. Create itself, existing authored Copycats/Simulated Copycats and Rechiseled weight rules, ballast, specialized machinery, cargo contents and lift settings retain upstream behavior. Mass tags do not change volume, inertia definitions, collision geometry or floating properties. Thick architectural stone components, structural girders, full cubes and machines without a convincing counterpart retain their defaults; small collision volume alone does not justify a lighter machine.

DnD metal supports, diagonal girders and beams, and Bits 'n' Bobs girder variants retain 1.0, matching Create's metal girder. Full decorative stone pillars, grates, display boards and industrial housings also retain their existing counterparts' defaults. Large chains with empty collision retain zero. These are intentional retentions, not incomplete classifications.

Collisionless decorations, including curtains, remain massless. A multi-position door or lamp is weighed per colliding block position, not once per item. No contents-sensitive or copied-material mass system is added.

After Sable or building-mod updates, check the live mass values and an assembled structure. A tooltip or a matching tag does not establish the assembled mass. Use registered blocks rather than asset filenames: DnD ships resources for extra colors that are not registered in the selected configuration. See the verification below for measured scope and [patch maintenance](patches.md) for update criteria.

## Copycat selection

Copycats+ supplies the ordinary facade shapes. Connected's `feature_categories.copycats=false` hides its duplicate category through the native feature system; registry entries remain available. Automatic migration on block initialization and neighbour updates is disabled: the inspected native slab conversion did not retain its glass material data. Existing blocks keep their native storage until a lossless migration is qualified; this policy does not restore data from an earlier conversion. Resource Patches retains the nine native one-to-one conversion recipe IDs without the hidden-category prerequisite, while retaining the target Copycats+ feature condition. Existing Connected items can still convert to the corresponding Copycats+ item. Resource Patches declares Connected as a prerequisite because these resources use its native condition codec; Compat itself does not require Connected. Recheck creative tabs, EMI and resolved recipes after updating either mod; exported crafting recipes alone do not establish index visibility.

Keep Create's panel and step, Copycat Bar Extrusion, all specialized Copycats+ forms and all Simulated variants. The Simulated normal shapes have not established physics parity with the general facade shapes; their similar appearance is insufficient to hide them. Retain Linear Bearing's entity-friction surface, Aeroworks controls and Propulsion wings as distinct behaviors. Copied materials do not gain new mass, friction, restitution, lift or drag inheritance. Preserve the native base properties and the classifications described above.

## Multipart machinery

Bits 'n' Bobs 2.3.5 places its gigantic cogwheel in a 3×3 plane. Its center schedules placement of eight colliding satellites through `GiganticCogwheelBlock.tick`; `GiganticCogwheelSatelliteBlock` points each part back toward the center. The satellites have empty rendered models because the center renders the whole wheel, but they are physical positions, not duplicate mass records.

Retain the current 1.0 per position, 9.0 for the complete wheel. In the native fixtures, the actual placement tick created the satellites; adhesive backing attached all nine positions. Simulated moved all nine into the ship in each axis, and Sable reported 18.0 including nine 1.0 backing blocks. The wheel alone therefore contributed 9.0 before and after assembly. A large three-block machine has no established whole-object precedent requiring the ordinary cogwheel's 0.5 mass. No tag adjustment or Skyweave Compat hook is justified by this accounting. This does not establish unglued connectivity, powered rotation or every moving contraption lifecycle.

Escalated 1.3.2 already supplies Sable walkway collision callbacks. CBC 5.11.7 mounted cannons use Create contraptions, which Sable registers and merges into the containing ship's mass tracker; CBC also supplies Simulated assembly handling. These implementation paths do not justify duplicate pack accounting. They were source-inspected, not included in the new powered-machinery runtime fixtures.

## Verification, 2026-10-29

[The original weight comparison](verification/integrations.md#building-weight-comparison-2026-10-29) records the exact source, dependency set, tag delta, all-state queries, assembled fixtures, and limits. It supports the classification policy above; it does not establish aircraft handling, all moving machinery, or every later dependency version.

## Transmission & Linkage

The reviewed 0.2.9 runtime assigns mass 1.0 to all eight registered blocks, matching Create's mechanical bearing. Three native moving-head assemblies each weigh 3.0 with their stone ballast (stone contributes 2.0). These results support retaining upstream classifications; no additional mass tag is shipped. Link geometry is not an inventory of extra physical block positions. Recheck native classification and assembled totals when updating this machinery or Sable.
