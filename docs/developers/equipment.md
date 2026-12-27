# Equipment evaluation

Use this register to review equipment, acquisition and presentation together. The Atlas owns current registry/acquisition evidence; this document owns pack decisions and review boundaries. A recipe/loot route is an opportunity, not proof of affordable progression or a working setup. Keep native values until an explicit balance decision; do not invent a blanket reduction across unrelated items.

## Kaleidoscope trial equipment

The selected Cookery and Tavern retain their native equipment values except for the [authored culinary policy](culinary.md), including retired millstone and sickle acquisition. The selectors include Cookery kitchen tools, stove/pot/stockpot, chopping board, tray, spit, steamer and teapot; Tavern pressing tub, barrel and tap; and their lunch bag, shaker, lid and cup utilities. These are source-reviewed classifications, not a refreshed native registry/acquisition capture. Avoid reporting new totals from the older native dataset.

Their crafted stations and tools lead into custom cooking, drying, tea, pressing, barrel and shaker recipe systems. The Cookery millstone is retired; Create owns the selected milling progression, including the retained Cookery ingredient conversions. Seeds, animal drops, crops, tree decorators and food/drink effects also affect acquisition and progression. Keep ordinary food/ingredients and decorative palettes outside equipment classification. The selected Compat supplies the optional millstone insertion adaptation for exactly Cookery 1.7.0; native capability/processing checks do not qualify every automation network or production route. Tavern's managed common config disables infinite lava-cauldron filling; all other trial settings retain native defaults. [Compatibility](compatibility.md#sable-beyond-and-kaleidoscope) owns integration concerns and future in-world station adapters.

## Wearable equipment

Lamb Lanterns 1.2.0 makes existing vanilla and soul lanterns wearable in a dedicated Curios `lantern` slot, with no new acquisition recipe or item. Backpack equipment remains independent. Keep native offset defaults; equipped rendering, dynamic-light publication, and lifecycle limits are tracked in [moving lights](compatibility.md#moving-lights). This addition does not refresh the historical item counts below.

### Parachutist wingsuits and canopies

Parachutist supplies the wingsuit and canopy. Compat configures equipment, backpack deployment, and Red Bull availability separately. Wingsuits and combined rigs use the native Curios Body slot, shown as Cape through the Accessories bridge. A backpack uses the Back slot. Chest armor remains independent. The pack disables the chest alternative and standalone canopy equipment.

The Canopy Assembly uses the existing `parachutist:parachute` and colored variants. Its recipe is `WWW / CLC / R R`, using wool, chain, leather, and Simulated rope couplings. Combine the assembly with a wingsuit for a rig or with a blank backpack upgrade for a removable module. Both routes preserve dye, name, and components through dismantling. Deployment selects an eligible rig first, then a backpack. It keeps that source until the flight ends.

For the first crossing, check the installed [hook recipes](progression.md#grappling-hooks-and-leads) and craft the rig with the actual assembly. Confirm that the rig retains its canopy. Check access to supplies on the starting satellite separately, especially string for the three couplings and the suit. A successful craft alone says little about the trip to the main island.

Use native **H** or its rebound key to deploy; Sneak+Use deployment is disabled. The authored initial Accessories-screen key is **Y**. Seeded player rebindings are preserved during updates, so existing installations need their actual H/Y overlap checked. Native `deploymentTicks=0` initializes eligible opening without an added delay. Native durability, flight, collision, and canopy fall protection remain authoritative; there is no custom safe-landing exemption. The altimeter and goggles retain their instrument roles. The selected Compat release enables `parachutist.responsive_deployment`: eligible opening works during ascent, at the apex, or during descent, with a three-tick takeoff buffer for a request made immediately before leaving the ground. Failed opening attempts do not consume the native debounce; successful opening retains its five-tick debounce. Equipment priority, environmental checks, native movement, and fall protection remain authoritative. Physical key-input and full-pack flight behavior remain playtest checks.

Resource Patches owns three exact, independently conditional bundles: equipment/assembly policy, Red Bull recipe/viewer removal, and client-only white/dyed square assembly icons. Their canonical directories are registered in `authoring/resource-bundles.json` and built by `build-resource-patches.py`; see [conditional resource packs](authoring.md#conditional-resource-packs). Compat admits them through the corresponding immutable feature choices. Preserve explicit false values; removing a feature must not leave an always-active duplicate policy. Compat 0.56.0 reads the qualified JAR directories; the pack no longer emits external ZIP transports. The managed startup file and [dependency selection](patches.md#dependency-selection) own actual choices and delivered versions.

The released Compat handoff qualifies its exact E0 subjects and resource bytes; it does not establish migration of an existing modpack save. Before opening a save without Reliable Gliders, explicitly reconcile its removed registry items and equipment slots. There is no automatic lossless conversion. Player-data replacement and installation are separate operations; source updates do not modify saves. The generic `accessories_compat_layer.curio_break` repair remains independent of the retired provider.

### Further equipment integrations

Keep additions tied to a useful action or presentation rather than admitting arbitrary items into equipment storage. The current native integrations include Create/Aeronautics goggles, Big Cannons gas-mask head tags, Artifacts equipment, and Traveler's Backpack. Its Lantern Upgrade is enabled and publishes worn-backpack light through LambDynamicLights; a second lamp implementation is unnecessary for that feature. Existing slot declarations do not qualify every overlapping equipment or animation combination.

Cookery's `red_lantern` is the strongest additional hip-light candidate. It emits light level 14, but Lamb Lanterns registers body renderers only for vanilla and soul lanterns. A tag alone would admit it without a visible equipped model. Its block also lacks vanilla's `hanging` property, so reusing the existing renderer unchanged would be invalid. A version-qualified renderer using its actual block state and a reviewed attachment/scale is needed. Redden's Stone Lanterns remains architectural content, outside the wearable-light candidates.

Create backtanks are a useful functional equipment candidate. Create 6.0.10 already registers a Curios backtank supplier with `BacktankUtil`, so do not add a second air-discovery hook. Qualify that native path through the actual bridge, and inspect air consumption, diving protection, damage/armor rules, rendering, and backpack/glider combinations before assuming a tag completes the integration. Artifacts' Umbrella is intentionally held; making it a passive equipped slow-fall ability would be a gameplay redesign. Wrench, grapple, and spyglass shortcuts belong to the deferred contextual-interaction/input design rather than new Curios eligibility here. These are unselected candidates, not additional changes shipped with the glider slot.

## Review domains

Include tools, weapons, armor, accessories, storage, travel gear, portable utilities and functional stations/machinery. Exclude ordinary materials, decorative building palettes, mobs and terrain generation; note their dependencies where they supply equipment. Use exact registry IDs in Atlas searches. Native type evidence and curated selectors in `authoring/equipment.json` define the register; they do not change item behavior or acquisition.

`web/data/generated/equipment.json` is the rebuildable item-level review index. Each row retains its actual loaded provider/version, default components and export errors, associated blocks, review families and references to the Atlas's existing acquisition routes. Recipe, loot, trade, brewing, transformation and other indexed routes preserve their original conditions and raw probabilities. Missing routes remain explicit. A referenced route can be disabled by pack policy or unavailable in the current world; this index does not certify reachability, yield or gameplay functionality.

The 2026-11-18 native capture contains 9,928 items and 9,267 blocks from 212 loaded mod identities. The current rules classify 1,361 unique equipment items and leave 462 unclassified custom or block-entity items visible for triage, with 3,823 relevant potential acquisition routes. Families overlap; their counts must not be summed as distinct items. Plain ingredient items are not presumed to be equipment, so these counts are a review classification rather than an exhaustive functional assertion about every registry entry.

| Family | Items | Review boundary |
| --- | --: | --- |
| Tools | 66 | Harvesting, maintenance and inspection; preserve durability, actions and custom renderers. |
| Weapons | 61 | Native attack and projectile behavior, ammunition, and Better Combat weapon profiles. Verify the effective profile separately from the displayed model. |
| Armor | 42 | Native protection and equipment slots, held versus worn appearance and synchronization. |
| Accessories | 96 | Curios/Accessories slot authority, active effects, duplicate capabilities and equipped layers. |
| Mobility | 47 | Flight, riding, falling, return journeys and moving-ship interactions. |
| Storage | 295 | Containers, Traveler's Backpacks, packages and related portable storage; capacity, custody and recovery need actual checks. |
| Portable utilities | 115 | Fluids, observation, recovery, reusable consumables and usable encounter items. |
| Workstations | 54 | Crafting, repair, enchanting and other placed work, including Illager Invasion's imbuing table. |
| Controls | 91 | Signals, commands and operating interfaces; authorization and real machinery operation remain separate. |
| Machinery | 579 | Power, production, transport and airship equipment; inspect fuel/cargo/assembly rather than assuming a recipe proves operation. |
| Parts and upgrades | 43 | Intermediate assemblies and equipment-changing components, distinguished from finished tools and ordinary ingredients. |

### Refresh and review

From `web/`, refresh the native registry with `pnpm data:runtime`, decorate it with `pnpm data:extract`, then run `pnpm data:equipment`. The exporter adds registered item/block type hierarchies, default-state block-entity evidence and actual loaded mod versions. A metadata placeholder such as `${file.jarVersion}` is not a resolved runtime version. The classifier refuses captures lacking the required type evidence.

For an isolated export, use explicit matching inputs rather than replacing the displayed Atlas snapshot. The following command runs from `web/`; replace all three `/path/to` placeholders with an existing matching runtime directory, catalog file, and task-owned output file:

```sh
pnpm data:equipment --runtime /path/to/runtime --catalog /path/to/catalog.json --output /path/to/equipment.json
```

The command requires a complete, unchanged Minecraft 1.21.1 export and a catalog with matching item IDs. It hashes the input files, classification definitions and authored acquisition/progression sources, records runtime/lock/capture identity, and publishes the index atomically. Registry, block and route iteration order does not determine row ordering. Native component arrays retain their semantics and are not claimed byte-identical across boots.

Review `entries` by family/provider and `uncertain` for missing classifications. Follow each row's `acquisition` IDs into `routes`; retain conditions, alternatives and enabled-item filtering when proposing balances. Extend the canonical selectors for new equipment, regenerate, and inspect the resulting additions/removals. Item types and block interfaces are separate: a machine accepting a wrench does not make its held block item a tool. Functional correctness, renderer qualification and owner acceptance remain per-item decisions. The resource comparison workbench is a separate saved intent, not an implemented interface in this register.

## Artifacts

The selected equipment source is [Artifacts 13.2.5](https://modrinth.com/mod/artifacts/version/lMfuK0o7). `config/artifacts/general.toml` is a managed pack rule. Campsite attempts are disabled; their native global-Y placement and campsite-driven mimics require a separate island/encounter decision. Preserve native rarity, entity-equipment and archaeology settings for this review. The generated client/preferences and untouched per-item defaults are not distributed as extra authored files.

Two independent dedicated boots with the existing Curios/Accessories/compatibility-layer/owo stack retained identical general, item and client config bytes. This qualifies loading and unchanged serialization, not equipment actions, slot semantics or visual presentation. The native general file retains rarity 1.0, entity-equipment chance 0.0015 and archaeology chance 0.0625. The rarity adjustment for an eligible loot pool is `p / (p + r - r*p)`; at the retained `r=1` it equals that pool's declared `p`. Other weights, rolls, enabled-item conditions and actual queried loot-table IDs still apply.

Village/world counts are not denominators for these chances. A matching vanilla loot-table hook may be used by a donated structure piece, but a regional village name alone does not establish its loot-table identity. The following references describe upstream resource routes; campsite/mimic routes are inactive under the current policy, and external or conditional references remain explicit.

[Artifacts 3D](https://modrinth.com/resourcepack/artifacts-3d/version/kYgAZhY6) supplies 47 item definitions through Modefite and item-specific Punchy tuning. It does not replace equipped Artifacts models; the animated umbrella retains its native held path. The controls below qualify default equipped poses; real actions, equipment combinations, remaining held cases and shader/reload behavior need separate native checks.

### Native slot and rendering checks

The 2026-11-18 isolated packaged client checks all 45 wearable Artifacts through the installed Curios/Accessories compatibility stack. Native eligibility and inventory validation select real slots, and client-side inventory reads confirm receipt before each capture. The resulting slot families are anklet, belt, feet, hands, head and necklace; these are observed through the bridge, not assumed from source tags. Empty hands separate equipped layers from the 3D held-item pack. Representative hats, goggles, gloves and footwear remain attached to the Moves player model.

The 93 shader-off captures report no GL errors or model-load failures. Crystal Heart raises the client's synchronized maximum health from 20 to 30; removing equipment restores the original maximum health, attack speed, movement speed, scale and luck. This qualifies the native slot/synchronization path, default equipped poses and that attribute effect. It does not prove every ability, equipment combination, combat/moving-ship interaction, resource option/reload, shader or remote-server behavior. The separate Compat model-rotation adapter repairs four held meshes; it does not own these equipped models. Follow the [coupled dependency release rule](patches.md) before shipping artwork that needs this adapter.

<a id="item-decisions"></a>

### Item reference

The rows identify the native effect or configurable quantity for equipment review. They preserve the pinned configuration definitions’ meaning; they do not report measured ability strength or select a balance change. Source references identify the corresponding table definitions below.

| Registry item | Effect or native setting | Loot references |
| --- | --- | --- |
| `artifacts:anglers_hat` (Angler's Hat) | Configures extra levels of luck of the sea that are granted by the Angler's Hat | L01, L02, L05, L11, L12, L13, L17, L25, L33, L37 |
| `artifacts:antidote_vessel` (Antidote Vessel) | Native behavior: Antidote Vessel reduces the duration of negative effects | L01, L02, L05, L11, L12, L24, L34, L37 |
| `artifacts:aqua_dashers` (Aqua-Dashers) | Native behavior: Aqua-Dashers allow the wearer to sprint on water | L01, L02, L06, L07, L08, L09, L11, L12, L13, L24, L37 |
| `artifacts:bunny_hoppers` (Bunny Hoppers) | Configures the Bunny Hoppers reduce or increase fall damage | L01, L02, L06, L11, L12, L13, L17, L33, L37 |
| `artifacts:charm_of_shrinking` (Charm of Shrinking) | Configures the Charm of Shrinking decreases or increases the player's Scale | L01, L02, L07, L11, L12, L18, L20, L22, L36, L37 |
| `artifacts:charm_of_sinking` (Charm of Sinking) | Native behavior: Charm of Sinking removes the wearer's collision with water | L01, L02, L04, L09, L11, L12, L14, L21, L34, L37 |
| `artifacts:chorus_totem` (Chorus Totem) | Native behavior: Chorus Totem is consumed after activating | L01, L02, L11, L12, L15, L37 |
| `artifacts:cloud_in_a_bottle` (Cloud in a Bottle) | Native behavior: Cloud in a Bottle allows the wearer to double jump | L01, L02, L07, L08, L11, L12, L15, L19, L25, L37 |
| `artifacts:cowboy_hat` (Cowboy Hat) | Configures the Cowboy Hat increases the speed of ridden mounts | L01, L02, L03, L11, L12, L18, L20, L37 |
| `artifacts:cross_necklace` (Cross Necklace) | Configures extra ticks the player stays invincible for after taking damage while wearing the Cross Necklace | L01, L02, L11, L12, L18, L19, L25, L34, L37 |
| `artifacts:crystal_heart` (Crystal Heart) | Configures extra health points that are granted by the Crystal Heart | L01, L02, L11, L12, L15, L19, L37 |
| `artifacts:digging_claws` (Digging Claws) | Configures the Digging Claws increase the wearer's mining speed | L01, L02, L05, L08, L11, L12, L13, L35, L37 |
| `artifacts:eternal_steak` (Eternal Steak) | Reusable cooked food with a 15-second cooldown | Cook `artifacts:everlasting_beef`: furnace 200 ticks, smoker 100 or campfire 600 (`artifacts:eternal_steak_furnace`, `_smoker`, `_campfire`) |
| `artifacts:everlasting_beef` (Everlasting Beef) | Native behavior: Everlasting Beef can be eaten | L01, L02, L11, L12, L27, L37, L38, L39 |
| `artifacts:feral_claws` (Feral Claws) | Configures the Feral Claws increase the wearer's attack speed | L01, L02, L07, L11, L12, L13, L21, L36, L37 |
| `artifacts:fire_gauntlet` (Fire Gauntlet) | How long an entity is set on fire for after being attacked by an entity wearing the Fire Gauntlet | L01, L02, L05, L11, L12, L20, L25, L37 |
| `artifacts:flame_pendant` (Flame Pendant) | Configures the duration in seconds the Flame Pendant goes on cooldown for after setting an entity on fire | L01, L02, L07, L11, L12, L14, L37 |
| `artifacts:flippers` (Flippers) | Configures the Flippers increase the wearer's swim speed | L01, L02, L11, L12, L13, L21, L25, L37 |
| `artifacts:golden_hook` (Golden Hook) | Configures extra experience dropped by entities that are killed by players wearing the Golden Hook | L01, L02, L11, L12, L13, L21, L37 |
| `artifacts:helium_flamingo` (Helium Flamingo) | Configures the duration in seconds the Helium Flamingo goes on cooldown for when stopping flight | L01, L02, L09, L11, L12, L15, L24, L37 |
| `artifacts:kitty_slippers` (Kitty Slippers) | Repels creepers, hisses at phantoms and changes hurt sounds | L01, L02, L03, L11, L12, L13, L17, L33, L37 |
| `artifacts:lucky_scarf` (Lucky Scarf) | Configures extra levels of fortune that are granted by the Lucky Scarf | L01, L02, L05, L11, L12, L13, L16, L20, L24, L25, L37 |
| `artifacts:night_vision_goggles` (Night Vision Goggles) | Configures the strength of the night vision effect applied by the Night Vision Goggles | L01, L02, L03, L08, L11, L12, L18, L20, L21, L37 |
| `artifacts:novelty_drinking_hat` (Novelty Drinking Hat) | Increases eating and drinking speed; native bonus fields remain unchanged. | L01, L02, L04, L08, L11, L12, L13, L18, L37 |
| `artifacts:obsidian_skull` (Obsidian Skull) | Configures time in seconds the Obsidian Skull goes on cooldown for after taking fire damage | L01, L02, L03, L08, L11, L12, L20, L21, L37 |
| `artifacts:onion_ring` (Onion Ring) | Configures the duration of haste that is applied per food point eaten while wearing the Onion Ring | L01, L02, L06, L08, L09, L11, L12, L14, L37 |
| `artifacts:panic_necklace` (Panic Necklace) | Configures the duration in seconds the Panic Necklace goes on cooldown for after taking damage | L01, L02, L08, L11, L12, L19, L37 |
| `artifacts:pickaxe_heater` (Pickaxe Heater) | Native behavior: Pickaxe Heater smelts mined ores | L01, L02, L07, L08, L09, L11, L12, L24, L37 |
| `artifacts:plastic_drinking_hat` (Plastic Drinking Hat) | Increases eating and drinking speed; native bonus fields remain unchanged. | L01, L02, L04, L08, L11, L12, L13, L18, L37 |
| `artifacts:pocket_piston` (Pocket Piston) | Configures extra knockback that is granted by the Pocket Piston | L01, L02, L07, L11, L12, L18, L19, L35, L37 |
| `artifacts:power_glove` (Power Glove) | Configures extra damage that is dealt by melee attacks from players wearing the Power Glove | L01, L02, L03, L11, L12, L19, L20, L24, L25, L37 |
| `artifacts:rooted_boots` (Rooted Boots) | Native behavior: Rooted Boots replenish hunger when standing on grass | L01, L02, L07, L09, L11, L12, L17, L19, L24, L37 |
| `artifacts:running_shoes` (Running Shoes) | Configures the Running Shoes increase the wearer's sprinting speed | L01, L02, L06, L11, L12, L18, L21, L26, L37 |
| `artifacts:scarf_of_invisibility` (Scarf of Invisibility) | Native behavior: Scarf of Invisibility makes players invisible | L01, L02, L11, L12, L14, L19, L21, L33, L37 |
| `artifacts:shock_pendant` (Shock Pendant) | Native behavior: Shock Pendant cancels damage from lightning | L01, L02, L03, L09, L11, L12, L14, L37 |
| `artifacts:snorkel` (Snorkel) | Native behavior: Snorkel's water breathing effect depletes when underwater | L01, L02, L03, L11, L12, L13, L21, L25, L37 |
| `artifacts:snowshoes` (Snowshoes) | Native behavior: Snowshoes allow the wearer to walk on powdered snow | L01, L02, L07, L10, L11, L12, L16, L31, L32, L37 |
| `artifacts:steadfast_spikes` (Steadfast Spikes) | Configures knockback resistance is granted by the Steadfast Spikes | L01, L02, L07, L11, L12, L19, L21, L26, L37 |
| `artifacts:strider_shoes` (Strider Shoes) | Native behavior: Strider Shoes allow sneaking on lava | L01, L02, L06, L11, L12, L18, L20, L22, L37 |
| `artifacts:superstitious_hat` (Superstitious Hat) | Configures extra levels of Looting that are granted by the Superstitious Hat | L01, L02, L04, L08, L11, L12, L19, L24, L25, L26, L37 |
| `artifacts:thorn_pendant` (Thorn Pendant) | Configures the duration in seconds the Thorn Pendant goes on cooldown for after activating | L01, L02, L07, L11, L12, L14, L20, L37 |
| `artifacts:umbrella` (Umbrella) | Native behavior: Umbrella slows the player's falling speed when held | L01, L02, L04, L11, L12, L13, L14, L33, L37 |
| `artifacts:universal_attractor` (Universal Attractor) | Configures the level of the magnetism effect that is applied by the Universal Attractor | L01, L02, L04, L11, L12, L14, L20, L21, L37 |
| `artifacts:vampiric_glove` (Vampiric Glove) | Configures the probability that damage is absorbed when attacking an entity with the Vampiric Gloves | L01, L02, L06, L08, L11, L12, L14, L26, L37 |
| `artifacts:villager_hat` (Villager Hat) | Configures extra reputation that is granted by the Villager Hat when trading with villagers | L01, L02, L07, L11, L12, L16, L28, L29, L30, L31, L32, L37 |
| `artifacts:warp_drive` (Warp Drive) | Native behavior: Warp Drive causes ender pearls to not be consumed | L01, L02, L04, L09, L11, L12, L15, L22, L34, L37 |
| `artifacts:whoopee_cushion` (Whoopee Cushion) | Configures the probability that a fart sound plays when sneaking or double jumping while wearing the Whoopee Cushion | L01, L02, L07, L11, L12, L14, L23, L33, L37 |
| `artifacts:withered_bracelet` (Withered Bracelet) | Configures the duration the Withered Bracelet goes on cooldown for after inflicting wither on an entity | L01, L02, L05, L11, L12, L18, L22, L37 |

### Loot-source definitions

These are source-resource links, not final rates. Each table can contain more than one pool and can be disabled by configuration or absent from a given world. The table shows pool rolls and the sum of top-level entry weights before enabled-item filtering. Nested alternatives, conditional entries and luck can change the effective denominator; inspect the linked resource for a particular roll. Archaeology additionally uses the configured 0.0625 injection chance. Camp and mimic tables remain inactive under the selected campsite policy.

| Reference | Upstream table | Pool eligibility and choice denominator |
| --- | --- | --- |
| L01 | `artifacts:chests/campsite_chest` | 1.0–3.0 rolls, 17 top-level choices / total weight 36; 1.0–4.0 rolls, 11 top-level choices / total weight 45; 1.0–4.0 rolls, 5 top-level choices / total weight 16; p=0.3, 1 roll, 3 top-level choices / total weight 13; rarity-adjusted p=0.15, 1 roll, 1 top-level choices / total weight 1 |
| L02 | `artifacts:entities/mimic` | 1 roll, 1 top-level choices / total weight 1 |
| L03 | `artifacts:inject/archaeology/desert_pyramid` | 1 roll, 7 top-level choices / total weight 7 |
| L04 | `artifacts:inject/archaeology/desert_well` | 1 roll, 6 top-level choices / total weight 6 |
| L05 | `artifacts:inject/archaeology/ocean_ruin_cold` | 1 roll, 6 top-level choices / total weight 6 |
| L06 | `artifacts:inject/archaeology/ocean_ruin_warm` | 1 roll, 6 top-level choices / total weight 6 |
| L07 | `artifacts:inject/archaeology/trail_ruins_rare` | 1 roll, 13 top-level choices / total weight 13 |
| L08 | `artifacts:inject/chests/abandoned_mineshaft` | rarity-adjusted p=0.3, 1 roll, 11 top-level choices / total weight 12 |
| L09 | `artifacts:inject/chests/ancient_city` | rarity-adjusted p=0.15, 1 roll, 8 top-level choices / total weight 8 |
| L10 | `artifacts:inject/chests/ancient_city_ice_box` | rarity-adjusted p=0.2, 1 roll, 1 top-level choices / total weight 1 |
| L11 | `artifacts:inject/chests/bastion_hoglin_stable` | rarity-adjusted p=0.25, 1 roll, 7 top-level choices / total weight 21 |
| L12 | `artifacts:inject/chests/bastion_treasure` | rarity-adjusted p=0.65, 1 roll, 8 top-level choices / total weight 18 |
| L13 | `artifacts:inject/chests/buried_treasure` | rarity-adjusted p=0.25, 1 roll, 12 top-level choices / total weight 44 |
| L14 | `artifacts:inject/chests/desert_pyramid` | rarity-adjusted p=0.2, 1 roll, 10 top-level choices / total weight 14 |
| L15 | `artifacts:inject/chests/end_city_treasure` | rarity-adjusted p=0.3, 1 roll, 5 top-level choices / total weight 14 |
| L16 | `artifacts:inject/chests/igloo_chest` | rarity-adjusted p=0.3, 1 roll, 3 top-level choices / total weight 4 |
| L17 | `artifacts:inject/chests/jungle_temple` | rarity-adjusted p=0.35, 1 roll, 4 top-level choices / total weight 6 |
| L18 | `artifacts:inject/chests/nether_bridge` | rarity-adjusted p=0.15, 1 roll, 9 top-level choices / total weight 9 |
| L19 | `artifacts:inject/chests/pillager_outpost` | rarity-adjusted p=0.25, 1 roll, 10 top-level choices / total weight 10 |
| L20 | `artifacts:inject/chests/ruined_portal` | rarity-adjusted p=0.15, 1 roll, 10 top-level choices / total weight 10 |
| L21 | `artifacts:inject/chests/shipwreck_treasure` | rarity-adjusted p=0.15, 1 roll, 11 top-level choices / total weight 13 |
| L22 | `artifacts:inject/chests/simple_dungeon` | rarity-adjusted p=0.15, 1 roll, 4 top-level choices / total weight 4 |
| L23 | `artifacts:inject/chests/spawn_bonus_chest` | rarity-adjusted p=1.0, 1 roll, 1 top-level choices / total weight 1 |
| L24 | `artifacts:inject/chests/stronghold_corridor` | rarity-adjusted p=0.3, 1 roll, 8 top-level choices / total weight 8 |
| L25 | `artifacts:inject/chests/underwater_ruin_big` | rarity-adjusted p=0.45, 1 roll, 9 top-level choices / total weight 13 |
| L26 | `artifacts:inject/chests/village/village_armorer` | rarity-adjusted p=0.1, 1 roll, 4 top-level choices / total weight 4 |
| L27 | `artifacts:inject/chests/village/village_butcher` | rarity-adjusted p=0.05, 1 roll, 1 top-level choices / total weight 1 |
| L28 | `artifacts:inject/chests/village/village_desert_house` | rarity-adjusted p=0.05, 1 roll, 1 top-level choices / total weight 1 |
| L29 | `artifacts:inject/chests/village/village_plains_house` | rarity-adjusted p=0.05, 1 roll, 1 top-level choices / total weight 1 |
| L30 | `artifacts:inject/chests/village/village_savanna_house` | rarity-adjusted p=0.05, 1 roll, 1 top-level choices / total weight 1 |
| L31 | `artifacts:inject/chests/village/village_snowy_house` | rarity-adjusted p=0.08, 1 roll, 2 top-level choices / total weight 2 |
| L32 | `artifacts:inject/chests/village/village_taiga_house` | rarity-adjusted p=0.08, 1 roll, 2 top-level choices / total weight 2 |
| L33 | `artifacts:inject/chests/village/village_tannery` | rarity-adjusted p=0.2, 1 roll, 6 top-level choices / total weight 9 |
| L34 | `artifacts:inject/chests/village/village_temple` | rarity-adjusted p=0.2, 1 roll, 4 top-level choices / total weight 4 |
| L35 | `artifacts:inject/chests/village/village_toolsmith` | rarity-adjusted p=0.15, 1 roll, 2 top-level choices / total weight 2 |
| L36 | `artifacts:inject/chests/village/village_weaponsmith` | rarity-adjusted p=0.1, 1 roll, 2 top-level choices / total weight 3 |
| L37 | `artifacts:inject/chests/woodland_mansion` | rarity-adjusted p=0.4, 1 roll, 2 top-level choices / total weight 3 |
| L38 | `artifacts:inject/entities/cow` | Configured cow/mooshroom drop; configured chance, 1 roll, 1 top-level choices / total weight 1 |
| L39 | `artifacts:inject/entities/mooshroom` | Configured cow/mooshroom drop; configured chance, 1 roll, 1 top-level choices / total weight 1 |

### Update and retirement checks

Update the mod, slot libraries and visual addon deliberately. Recheck registered IDs, native common/client settings, serialization and explicit opt-outs, inventory/slot authority, loot hooks and denominator semantics, and ordinary/Punchy/equipped render ownership. Repeat an isolated generated-config reopen before changing file ownership. Keep campsite/world-height work separate from equipment introduction. The current resource and native-config findings do not qualify arbitrary ship physics, modded mob equipment or new encounter balancing.
