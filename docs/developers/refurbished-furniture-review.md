# Refurbished Furniture source review

This historical audit compares Refurbished Furniture 1.0.22, Hands-On Furniture 1.3.1, Framework 0.13.11, and the 0.30.0 pack selection. Its recommendations are the original alternatives, not the shipped policy. The [construction policy](construction.md#furniture-policy) records the selected restrictions; replacement acquisition recipes remain deferred.

The review covers the native catalogue, 709 packaged recipes, the selected Create/Cookery/Tavern/Design n’ Decor/Ultramarine/Power Grid recipe inputs, authored overrides, and affected Compat responsibilities. It is source and data inspection, with a read-only observation of the generated server settings; no new gameplay, moving-ship, shader, or automation qualification was run.

The [selected furniture policy](construction.md#furniture-policy) supersedes the recommendations below. This document retains the original comparison; recipe redesign remains deferred.

## Recommended decisions

Keep the decorative catalogue and Hands-On interactions. Prioritize the transport bypass, overlapping processing, automatic water supply, and generic XP conversion; a second furniture style alone is not a reason to remove content.

| Content | Proposed disposition | Reason and dependency |
| --- | --- | --- |
| Chairs, stools, sofas, tables, desks, and kitchen cabinetry | Keep | Cookery, Design n’ Decor, and Ultramarine provide related styles, but appearance alone does not make their geometry, seating, or physical interaction equivalent. Macaw’s selected architectural families are not the separate Macaw’s Furniture mod. |
| Hedges, stepping stones, lattice fences, and gates | Keep | These overlap architectural categories without replacing their complete shape/style sets. Retain related variants together in EMI. |
| Plates, storage jars, and paintable door mats | Keep | Item display, small storage, and custom artwork have a decorative role. The inspection found no native metal-return recipe that turns a cheaper decorative variant into progression materials. |
| Cabinets, drawers, crates, coolers, and fridge storage | Keep; review cost against physical capacity | Hands-On changes the storage contract substantially. Compare physical fit, contents, menu visibility, and automation before rebalancing; do not price them as either ordinary 27-slot chests or unrestricted automated 250-slot chests. |
| Construction workbench | Keep until an alternative acquisition path is qualified | Its native crafting needs Refurbished electricity, and 444 packaged construction recipes use it. Removing the generator first would strand much of the decorative catalogue. |
| Electricity generators and node links | Adapt, rather than immediately remove | This is Refurbished’s own node network. Its NeoForge registration exposes item/fluid capabilities, not an FE power interface; no existing Skyweave bridge to Power Grid was found. A Create-powered replacement requires a real adapter and qualification, not a config alias. |
| Lamps, ceiling lights, and light switches | Keep initially | Powered household lighting has a distinct use. Decide its power owner together with the workbench rather than disabling it accidentally with the generator. |
| Ceiling fans | Adapt/review the hazard | Powered blades damage living entities. The client speed setting changes appearance only and does not disable damage; retaining the model with harmless blades would need a separately qualified behavior change. |
| Mailboxes, post box, and packages | Drop the route-free delivery service; consider retaining decorative/storage use | Sending queues items for a named mailbox without a physical route, distance cost, or carrier. This bypasses Create logistics and the pack’s cargo/travel direction; the destination waits for a loaded chunk rather than requiring a real journey. Preserve existing contents and queued packages. |
| Grill and frying pan | Adapt toward Cookery ownership | The grill burns charcoal and has four cooking positions; it is not an electricity consumer. Both devices inherit campfire recipes by default, while the pan also has its own food recipes. Disabling electricity alone does not remove this overlap. |
| Stove/oven, microwave, toaster, and their food line | Adapt; consider retiring duplicate production while keeping desired models/interactions | These add separate cooking, salt, flour, dough, cheese, jam, toast, and pizza chains. Cookery and Cooking: The Book already own the selected culinary direction. Hands-On supplies real stove/microwave interactions, so losing processing also changes those journeys. |
| Cutting boards and knives | Adapt the recipes before deciding on the furniture | Non-food slicing recreates 20 exact ingredient/output routes from retired Cookery milling. Keep a deliberate food-preparation role only if its costs and tool contracts remain coherent. |
| Freezer processing | Adapt selectively | Water becomes ice, ice becomes packed ice, and packed ice becomes blue ice at one-to-one input ratios. The last step is a concrete blue-ice shortcut; the packed-ice ratio already exists in Create washing. Fridge and freezer share an item, so removing a fictional standalone freezer recipe would not solve acquisition. |
| Sinks, basins, baths, and toilets | Keep the furniture; adapt water generation | All four default to free water dispensing and expose fluid storage. Native switches can stop generation while retaining stored-fluid interaction; plumbing can then remain meaningful. Vanilla/Create already provide renewable water, so this is a supply/placement decision rather than a new infinite-resource exploit. |
| Toilet flushing | Review separately from water generation | A flush can discard item entities in the block. Turning off water dispensing does not turn off an already filled toilet’s disposal behavior. There is no dedicated flush-disable setting in the inspected config. |
| Recycle bin | Adapt to disposal without XP, or drop if redundant | It destroys arbitrary items and awards generic experience. Native `experiencePerItem = 0` can retain disposal without subsidizing enchanting; this does not require a new Compat hook. |
| Trampoline | Keep for playtest; review island traversal | It changes bounce and fall behavior, with an eight-block height default. Create’s weighted ejector is not an identical replacement. Height zero is not a general off switch because the fall path also resets fall distance. |
| Television, remote, computer, and doorbell | Keep provisionally | These supply audiovisual, household-control, and recreational functions. The inspected `CoinMiner` and `Marketplace` server classes are placeholders, not evidence of a working currency generator or item shop. Household controls still depend on the native power graph. |

## Recipe and progression findings

The following comparisons distinguish concrete resource shortcuts from visual overlap. Pack overrides must be checked before using a native recipe as the current baseline: Cookery’s animal mill and its 85 original recipes are already retired, and the ordinary flour/dough bridge has its own authored policy.

| Route | Inspected quantities and costs | Assessment |
| --- | --- | --- |
| Freezer: packed ice → blue ice | One packed ice produces one blue ice in 2,400 nominal ticks. The ordinary nine-packed-ice recipe spends nine inputs. | Strong adaptation candidate: reduce the shortcut or retire that processing recipe. Do not describe all freezing as the same problem. |
| Freezer: ice → packed ice | One input produces one output in 1,200 ticks. Create already washes one ice into one packed ice. | Duplicate processing, not a new cheaper material ratio against this pack. |
| Freezer: water bucket → ice | One bucket produces one ice in 600 ticks; the processing path returns the bucket. | Early compact ice supply without harvesting/Silk Touch. Compare its power and availability with Create’s snow-block compacting route. |
| Cutting board: bone → bone meal | Four guaranteed meal. Vanilla crafting gives three; Create milling gives three guaranteed, a 25% chance of three extra meal, and a separate white-dye chance. | Manual processing competes with a powered route. Create’s expected meal yield is 3.75, so neither its byproduct nor the guaranteed/expected distinction should be omitted. |
| Cutting board: common flower → dye | Many flowers produce two dye, and tall flowers commonly produce three. Several Create recipes already give the same base amounts with extra byproducts. | Review against retained Create recipes; do not call every two-dye recipe a unique bypass. Twenty Refurbished slicing routes match the ingredient and output identity of disabled Cookery milling routes, although counts can differ. |
| Cutting board: alternative dye sources | Dried kelp → black; rotten flesh → brown; seagrass/lily pads → green; glow berries → orange; sweet berries/spider eyes → red. | These can replace exploration or other processing. Review each acquisition route against geography and existing dye supply rather than merging all slicing into cooking. |
| Cutting board: pumpkin → seeds | Five seeds, compared with four from ordinary crafting. | Small deterministic yield inversion. Melon → nine slices, slime block → nine balls, and honeycomb block → four combs are ordinary recovery quantities and should not be condemned together. |
| Refurbished flour and dough | Three wheat, a bowl, and sea salt make one Refurbished flour; one flour plus water makes two Refurbished dough. The selected ordinary Create/Cookery flour routes differ. | Not a cheaper ordinary-flour route. Refurbished flour/dough are not members of the inspected ordinary wheat families; do not broaden those tags just because the names match. Removing the duplicate food line must account for its complete recipe chain. |
| Refurbished knife vs. Cookery iron knife | Two iron, leather, and two string versus three iron and a stick. Refurbished publishes `c:tools/knife`; Cookery publishes `c:tools/knives` and its own kitchen-knife tag. | A possible cheaper substitute only after the actual consuming tool/tag contract is established. The singular and plural tags are not interchangeable evidence. |
| Cabinet and shelf storage | Oak storage cabinet: eight planks and one iron; kitchen storage cabinet: twelve planks and white dye. Cookery’s kitchen shelf costs four barrels and a dispenser and stores one matching item family up to 256 items. | Real balance-review candidates, but different storage semantics. Hands-On’s cabinet room is not equivalent to the shelf’s count, selection rules, or automation. |
| Recycle bin: arbitrary item → XP | Default 0.05 XP per item, ten configured processing ticks per item, maximum storage equivalent to level five. Renewable junk can supply the input. | A generic renewable XP route, not material recycling. Zero XP retains destruction; lowering the storage cap alone does not remove the recurring reward. |

Hands-On declares 160 physical slots for cabinets/drawers/coolers and 250 for fridge/freezer, with lower capacities for other stations. Its placement rules constrain what fits; native menus, comparator behavior, and hoppers retain the original accessible slots. Removing or shrinking the extension without an explicit contents-preserving migration is outside this review.

All 709 Refurbished recipe definitions were enumerated. The inspection found no direct native decorative-item recipe that outputs iron, copper, or other progression ingots; this is not a proof against every foreign tag contribution, processing integration, or runtime conversion cycle.

## What native configuration can express

The observed server file is `config/refurbished_furniture.server.toml`. These are candidate settings and their inspected effects, not selected defaults or newly tested native behavior.

| Setting | Observed value | Candidate effect and limit |
| --- | --- | --- |
| `mailing.deliveryQueueSize` | `32` | `0` rejects new sends because every queue is already at its limit. Existing queued mail still delivers when the destination loads. The resulting native message is a full-queue error, not a polished service-disabled flow. |
| `mailing.allowedDimensions` | `[]` | Empty means every dimension; a real allowlist limits destinations. It does not impose routes, postage, or travel time. |
| `mailing.maxMailboxesPerPlayer` | `16` | Minimum is one, so zero is not a supported disable. Do not shrink `mailboxInventoryRows` to remove the feature: its own warning says removed-row contents can be lost. |
| `recipes.inheritCampfireRecipes` | `true` | `false` stops the grill/pan fallback. It does not remove their dedicated recipes, other appliances, or new datapack contributions. The native archive contains no dedicated grill recipe, but does contain three frying-pan recipes. |
| `kitchenSink.dispenseWater`, `basin.dispenseWater`, `bath.dispenseWater`, `toilet.dispenseWater` | All `true` | Each can be `false` to stop its free-water action. Stored fluids and fluid capability remain; toilet flushing is a separate action. |
| `recycleBin.experiencePerItem` | `0.05` | `0` stops the XP reward while leaving powered disposal available. |
| `trampoline.maxBounceHeight` | `8.0` | Adjusts height, not the whole fall/bounce mechanic. |
| `electricity.*` | Radius 80; network limit 64; fuel ratio 16 | Tunes the proprietary network. No general electricity-off or per-consumer disable exists in the inspected settings. |
| `electricity.cheats.freeGeneratorPower`, `electricity.cheats.everythingIsPowered` | Both `false` | These provide free power, not integration with Create. They are unsuitable substitutes for a real power-owner decision. |
| Client `ceilingFanMaxSpeed` / `experimental.electricityShadersFix` | Native presentation settings | Fan speed is visual only. The experimental wire-rendering workaround can interfere with the glowing-entity effect; it needs shader/outline review rather than automatic enablement. |

Appliance recipes can be retired through Resource Patches without unregistering saved blocks. Native configuration does not offer a blanket “decorative only” mode; retaining a powered lamp, removing food recipes, and disabling a mailbox service are different changes with different owners.

## Cross-provider furniture overlap review

The current authored catalogue has 58 chairs, 44 stools, 33 tables, 42 storage cabinets, and nine baskets. These counts describe reviewed group membership, not a fresh runtime census or a cost measurement. The following findings come from the selected native classes and resources; the later owner selection below overrides their initial review directions.

| Family | Actual differences | Review direction |
| --- | --- | --- |
| Chairs | Bits 'n' Bobs' sixteen colors and Interiors' sixteen colors plus kelp both derive from Create's seat implementation. Cookery has eleven wooden chairs with removable carpet upholstery; Refurbished has ten wooden chairs. Ultramarine's four chairs have distinct ornamental shapes and seating offsets. | Keep all chairs. Interiors is useful as standalone seating; Bits ’n’ Bobs supports connected seating and backrests. Different silhouettes and upholstery remain useful, with reported Interiors seams retained as a future visual issue. |
| Stools | Cookery supplies eleven woods, Tavern sixteen bar-stool colors, Refurbished sixteen cushioned colors, and Ultramarine one wooden stool. Tavern has a block-entity presentation path; Refurbished's stool uses a plain furniture block and a separate seat entity. | Keep all stools for their distinct styles and purposes. Different implementation paths do not establish a performance winner. |
| Tables | Interiors' one wall-mounted table differs from freestanding furniture. Cookery has eleven wooden tables with item-display/carpet state and the distinct Eight Immortals table. Tavern supplies one table, Refurbished ten woods, and Ultramarine nine ornamental forms. | Retire Refurbished’s ten wooden tables in favor of Cookery. The owner reports Refurbished tables extending outside their block space and z-fighting; that report is not a reproduced diagnosis. Preserve other providers’ tables and the distinct wall-mounted/display roles. |
| Storage cabinets | Refurbished's thirty-six variants participate in Hands-On's spatial storage. Tavern's bar/glass cabinets display two stacks; its cellar cabinet has nine slots. Ultramarine's ebony cabinet has 54 slots, while oak and warped cabinets have 27. | Keep cabinets unchanged. Compare storage roles and accessible contents, not facade names or physical-placement slot counts; no contents migration is selected. |
| Baskets | Cookery's eight-slot fruit basket stores contents in its item component and retains them through its block/item paths. Ultramarine's six produce baskets are stackable decorative half-blocks; its full/empty tea baskets instead use 27-slot food containers. | Keep baskets unchanged, preserving the portable-container, produce-decoration, and tea-storage roles. |

Refurbished's ten 27-slot crates remain the selected broad wood-palette crate family; Ultramarine's single 27-slot crate is now retired independently of that provider's other furniture. Rechiseled's crate patterns are building surfaces without inventories, while Tide's three 27-slot loot crates retain their acquisition identity. These source comparisons do not qualify automation, moving assemblies, saved reopening, rendered appearance, or filled-container cost across every provider.

## Integration and preservation requirements

Hands-On Furniture requires Refurbished Furniture 1.0.22 or newer and Diegesis beta.23 or newer. It adds physical storage and station interactions without registering a replacement furniture catalogue; dropping the base mod is therefore incompatible with the selected Hands-On dependency.

Keep the current registry identities and recoverable contents. If the owner selects restrictions, inspect direct crafting, all workbench recipes, dye/recolor paths, existing placed blocks, queued packages, and third-party contributions together; recipe removal alone does not disable an existing machine or service.

Resource Patches should own selected recipe changes, and the native configuration should own supported gameplay switches. Only an actual missing runtime contract, such as a chosen power bridge or a precise interaction restriction, warrants a new independently optional Compat adaptation; the existing Cookery optional-furniture-tag repair handles absent Quark references, not Refurbished power or recipes.

The audited EMI source contained 36 Refurbished collapsible families. Collapsing or hiding an entry is presentation, not an acquisition or use restriction; preserve access to related woods, shapes, and colors when revising the catalogue. The furniture Debug World also references the workbench, generator, microwave, and storage examples and would need an explicit fixture update if their intended journeys change.

Before shipping any chosen policy, qualify fresh acquisition and retained-world behavior, native first-load/save normalization, client/server agreement, Hands-On hand placement and menu fallback, processing and byproducts, hopper/sided access, contents recovery, and save/reopen. Power changes also need workbench/lighting controls; mail changes need queued-delivery recovery; presentation changes need the affected shader, glow, and moving-assembly paths. These remain future qualification, not passes from this audit.

## Source basis

- [Refurbished 1.21.1 / 1.0.22](https://github.com/MrCrayfish/MrCrayfishFurnitureMod-Refurbished/tree/v1.21.1-1.0.22), commit `a5792242374baab0d35e67f670fe7a3e2231ffbe`; selected CurseForge file `7473565`, SHA-256 `953a7840261eb79959769a97caa60cba2ee141700a4cbe208825268327136bdf`.
- [Native configuration](https://github.com/MrCrayfish/MrCrayfishFurnitureMod-Refurbished/blob/v1.21.1-1.0.22/common/src/main/java/com/mrcrayfish/furniture/refurbished/Config.java), [mail delivery](https://github.com/MrCrayfish/MrCrayfishFurnitureMod-Refurbished/blob/v1.21.1-1.0.22/common/src/main/java/com/mrcrayfish/furniture/refurbished/mail/DeliveryService.java), and [NeoForge capabilities](https://github.com/MrCrayfish/MrCrayfishFurnitureMod-Refurbished/blob/v1.21.1-1.0.22/neoforge/src/main/java/com/mrcrayfish/furniture/refurbished/FurnitureMod.java).
- [Native block entities](https://github.com/MrCrayfish/MrCrayfishFurnitureMod-Refurbished/tree/v1.21.1-1.0.22/common/src/main/java/com/mrcrayfish/furniture/refurbished/blockentity), including the workbench, cooking devices, recycle bin, fluid containers, and fan.
- [Hands-On 1.3.1 furniture capacities](https://github.com/Pocky-l/handson-furniture/blob/v1.3.1%2B1.21.1/common/src/main/java/com/pockyl/handson_furniture/Furniture.java) and [storage/menu preservation](https://github.com/Pocky-l/handson-furniture/blob/v1.3.1%2B1.21.1/common/src/main/java/com/pockyl/handson_furniture/mixin/BasicLootBlockEntityMixin.java), commit `ca2cad04132c2ed984de9b6fc7b2ca851037bc0d`.
- The current `empack.lock`, packaged recipe/tag resources, `resource-patches/data`, and `authoring/emi-groups.json`. [Culinary policy](culinary.md#milling-decisions) owns the retired milling comparison; [construction](construction.md) retains earlier scoped native observations.
