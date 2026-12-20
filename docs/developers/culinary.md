# Culinary integration

The selected Cookery 1.7.0 and Tavern 1.2.0 retain their cooking, farming, brewing, furniture, and food-effect systems. Resource Patches owns the selected recipe, ingredient, and drink-data changes. Visual Patches owns held bucket bindings. The native configuration files own their supported gameplay switches; optional Compat adaptations own behavior that resources cannot express.

The selected [furniture policy](construction.md#furniture-policy) retires Refurbished cooking/cutting stations, its food line, and all freezing recipes. Cookery and Create retain their existing culinary roles; no replacement furniture recipes are introduced. The [original audit](refurbished-furniture-review.md) remains comparative research.

## Fishing

Hands-On Fishing owns the selected rod assembly, cast, fight, and landing. Starcatcher supplies the preferred collection interface; Tide retains its fish, equipment, journal data, and void-fishing rules. Diegesis and the declared native dependencies remain required. Starcatcher's Delight and inventory bundling are deferred.

The managed server configs disable Tide's competing vanilla-rod override and both foreign minigames. Automatic Starcatcher guide/rod grants and Tide journal grants/discovery toasts are disabled. Starcatcher's native guide key and crafting remain available. Keep Hands-On's journal: it exposes native angler progression and is not just a duplicate catalogue. Collection records, team sharing, golden rules, tackle, fish life, and native difficulty retain their owners. Client display and unit preferences are not distributed as gameplay rules.

Resource Patches declares the initial fishing population profile. Its 512-block regions, 0.35 resident fraction, and 0.03 visitor multiplier are configurable playtest defaults, not measured catch probabilities or a balance result. Compat combines only native-eligible lazy factories, deduplicates imported species, and keeps non-fish budgets separate. [The adaptation contract](https://github.com/inherent-design/skyweave-compat/blob/main/docs/developers/fishing.md) owns its exact domains, reload behavior, and opt-outs.

Cookery's legacy `c:raw_fishes` recipe tag forwards the providers' standard `c:foods/raw_fish` classification. This retains their ingredient exclusions and existing vanilla fish; live-fish buckets are not ingredients. Native cooking creates its declared meal or cooked-fish output without carrying raw trophy measurements into it. Keep trophy or golden specimens separately when choosing ingredients.

Resource Patches supplies schema-2 length-first profiles for prospective specimens. Native Tide anchors and explicit SC/game estimates feed one saved length/mass, while HOF challenge remains independently calibrated. The expanded read-only SC collection stores exact longest/heaviest snapshots per model epoch; native guide services and historical values remain available. Native reward services consume the declared bounded rank mapping, with existing tournaments retaining their original scoring basis. Ordinary recipes, food effects, knife/yield/bone services, and actual inventory delivery retain their native owners. Fillet remainders retain lineage and proportional mass; whole-body length is labeled. These are candidate game estimates, not empirical biological measurements or a claim of unchanged reward distributions. The linked Compat contract owns the schema, lifecycle, legacy, reload, and opt-out details.

## Ordinary wheat flour and dough

Create wheat flour and Cookery flour belong to `c:flours/wheat`; `c:flours` and Cookery's `c:flour` expose that family to existing recipes. Create dough and Cookery raw dough belong to `c:foods/dough/wheat`, with the generic food-dough and legacy dough tags bridged without cycles. Flour and dough remain separate families. Raw wheat, Create cinder flour, and Confectionery's flavored intermediates are not ordinary wheat substitutes.

Cookery raw dough is the preferred ordinary output. Create mixing and fan washing produce it, preserving their native input, 1,000 mB mixing-water cost, output count, and processing behavior. Its native hand-use still stretches dough into noodles. Tagged Cookery chopping-board recipes continue to accept ordinary dough; their three-noodle cutting yield differs from the one-noodle hand-stretch yield and is unchanged.

Eight shapeless recipes under `create_skyweave:crafting/dough_from_wheat_flour_1` through `_8` combine one to eight ordinary wheat flour with one water bucket and yield the same number of Cookery raw dough. Vanilla crafting returns the empty bucket. They preserve the native batch choices, accept either flour or a mixture, and have matching flour-based recipe discovery. The misleading `minecraft:flour_from_N_wheat` recipes and rewards, plus Create's duplicate one-flour crafting recipe, are disabled.

Both dough items remain valid for Create bread/slime recipes, Factory cake paste, Power Grid board assembly, and the pack's leads and two hook recipes. Output and transitional items, fluid costs, processing timings, and other ingredients stay with their native recipe owners. Existing Create dough remains usable; this is ingredient interoperability, not an inventory migration or automatic conversion of saved items.

Cookery's dropped flour converts to dough in water through `FlourItem`, outside recipe data. Its requested removal is saved for an optional runtime repair and is not accomplished by these tag changes. Create's fan-washing route also uses persistent water; it remains deliberately available. Do not describe the selected policy as requiring consumable water for every dough route.

## Harvesting and sickle acquisition

RightClickHarvest supplies the selected right-click harvesting path, with JamLib and the existing Architectury API. Resource Patches disables only Cookery's `kaleidoscope_cookery:sickle` crafting recipe and its recipe-book unlock. The sickle remains registered, visible, and present in existing worlds and inventories for compatibility testing. This data change does not disable its interaction or migrate/delete items; any runtime restriction belongs to Compat's separately qualified sickle setting.

The managed `config/rightclickharvest.json5` uses the owner-selected no-hoe, no-hunger policy with radius harvesting enabled and native `REWARD` experience (0–2 XP per successful harvest). Warning defaults remain unchanged. Resource Patches removes the temporary Cookery tomato/chili/rice exclusions while preserving other upstream blacklist entries. Explicit NeoForge removals allow cocoa, sugar cane, and cactus in radius harvesting. These tag changes accompany Compat's expanded-crop adapter; disabling that adapter requires reviewing the tags together, including restoring native perennial protection where needed. Grapes retain their native shears-only path.

Initial defaults were generated by the actual selected RightClickHarvest and JamLib in a disposable NeoForge server, which stopped normally. The selected Compat enables `rightclickharvest.expanded_crops` and `kaleidoscope_cookery.disable_sickle` by default. Expanded harvesting routes sweet/glow berries, Cookery tomato/chilli and tea picking, root-aware rice, cocoa, melon/pumpkin fruit or matching attached stems, and sugar cane/cactus/bamboo/kelp through shared RCH harvesting rules. Perennials retain native picking states and yields; rice resets its full plant from the root while retaining water, and columns retain their base. Native RCH permission/event, reward, loot, tool, and protection handling applies to admitted targets. Kelp-body upward placement with held kelp remains available; empty-hand interaction can harvest. The sickle setting disables its special use without removing existing items; false restores upstream behavior. The retired `perennial_harvest` key has no alias and must not be retained. Dedicated native event/loot tests cover these hooks; physical clicks, client prediction, whole-pack protection interactions, and natural regrowth remain playtest checks. The [latest published pack notes](../RELEASE_NOTES.md) retain their release scope; source selections and successful candidate checks do not update installed players.

The selected `rightclickharvest.hoe_footprints` policy is enabled by default. Without a hoe, harvest one target. Wooden hoes cover the clicked crop and one block farther along the player's cardinal facing; stone hoes cover a five-position cross; iron hoes cover a full 3×3 square; golden and diamond hoes cover a 13-position diamond within 5×5; netherite hoes cover a 25-position diamond within 7×7. The admitted crops, native picking adapters, fruit/stem routes, and columns share these horizontal footprints. Native item durability and per-target wear remain unchanged; a batch stops when its held tool breaks or is replaced. Blacklists and permissions still apply. Turning off RCH's radius option retains single-target behavior. Sickle weed clearing remains disabled along with its special harvesting action; ordinary left-click breaking is unchanged.

## Milling decisions

The Cookery animal millstone is retired from normal fresh-survival acquisition. Resource Patches disables its crafting recipe, all 85 original milling recipes, the station recipe unlock, and the animal-mill advancement. Dough stretching remains under Cookery's root advancement, so it does not depend on the retired station. The selected artifact's data resources contain no other millstone-producing recipe, loot, trade, or structure placement; block/item registration and the existing insertion-conservation repair remain unchanged.

Two culinary routes move to Create milling:

| Input | Output | Processing work |
| --- | --- | --- |
| One item in `c:seeds` | One `kaleidoscope_cookery:oil` item | 150 |
| One `kaleidoscope_cookery:rice_panicle` | Three `kaleidoscope_cookery:rice` | 150 |

Both replacements require Create and Cookery. They retain the original input breadth and deterministic quantities. Oil remains an item for Cookery's oil-pot system, not a new fluid. The 150 work value matches Create's early wheat milling workload; elapsed time depends on native rotational speed, not the animal mill's cadence.

The other 83 Cookery milling routes are removed rather than imported into Create. Create's existing wheat recipe is unchanged: one guaranteed Create flour, a 25% chance of two extra flour, and a 25% seed chance, averaging 1.5 flour and 0.25 seed. Other valid Create milling/crushing recipes and addon contributions keep their native inputs, yields, timings, and power requirements. Existing flour/dough interoperability is unchanged.

The original Cookery 1.6.0 review found no native config switch for its millstone or Create fallback. The bridge runs **from Create into Cookery**, not in reverse: a mill obtained through creative/commands or retained in an existing world can still process loaded Create milling recipes. Resource removal does not disable this runtime bridge. The selected policy closes normal acquisition and does not migrate or destroy placed machines, unregister saved IDs, or add a Compat prohibition.

When updating Cookery, enumerate its exact native milling IDs and acquisition/discovery resources again. Compare the original recipes with the explicit overrides; new upstream routes require review. Create 6.0.10 declares 47 core and 199 conditional integration recipes, but conditions and populated tags decide what actually loads. Keep this dated source comparison distinct from the native loaded-manager and actual machine checks.

## Drying and wetting trays

The one-rotten-flesh-to-one-leather drying recipe is disabled. JRFTL's selected four-flesh prepared-flesh chain remains the leather shortcut. No new prepared-flesh tray recipe is added.

Other tray routes remain for review: drying tea, kelp, wet sponge, and mud; wetting all 16 concrete powders, leather to rotten flesh, dried tea/kelp, clay or dirt to mud, sponge, and copper to fully oxidized copper. They preserve their native one-to-one quantities. Fuel-free sponge drying and fast copper oxidation are conveniences with progression implications, not selected removals. Native durations are 1,800/900 ticks for drying/wetting, subject to weather/exposure, loading, and server tick rate. Roofs and stacked islands can affect native sky checks.

## Food, drinks, and taps

The managed Cookery common file explicitly retains native Satiated Shield settings for gameplay testing. Always-edible foods, buff refresh, Sulfur, Mustard, and other Cookery effects remain available. Tavern effects including Zenith, Shriek Attack, and active incense are also retained; these are gameplay mechanics, not just presentation.

Screwdriver's existing drink-effect resource now contains an empty effect tier, preventing new Upside Down grants while retaining the drink. This avoids new permanent `Grumm` renaming from that route. Previously serialized signature cocktails and an already applied effect need the separately selected runtime guard; data reload does not erase them or restore prior mob names.

| Tap behavior | Current authored policy |
| --- | --- |
| Renewable lava-cauldron filling | Disabled by managed native `InfiniteLavaFromTap=false`. |
| Molotov production | Retained independently of the lava-fill switch. |
| Water cauldrons and waterlogged water | Retained. |
| Melon juice | Retained. |
| Hive honey | Native five bottles per full hive remains until the requested optional three-bottle repair is adopted. No native yield setting exists. |
| Dragon-head breath | Requested disabled; requires the saved optional behavior repair. The direct breath-bottle placement switch is a different feature. |

Rice consumption/ingredient bowls, placed-versus-held saturation, signature potion effects, placed-bottle components, knife durability, bound-animal equipment, oil-pot custody, boards, and moving seats are runtime concerns. Their source/upstream reports are not broad native pack qualifications. Keep these fixes separate from food/effect balancing and do not silently disable their whole stations.

## Pending Kaleidoscope additions

[World Liquor 1.2.0-fix](https://modrinth.com/mod/kaleidoscope-world-liquor/version/aUPIRrev) is an intake candidate, not a selected dependency. It extends Tavern 1.2.0 with drinks, a freezer, cabinets, stools, lights, and wall records. Its ordinary recipes, furniture, serving, and effect balance belong to the existing culinary playtest audit. New furniture families also need EMI grouping review rather than flat catalog expansion.

Three drinks require an explicit gameplay decision before adoption: Highball grants ten minutes of creative flight from three yellow-tagged ingredients; Jerk invokes a strength-five, block-damaging TNT explosion; Long Island Iced Tea teleports the living player to their respawn location. The native `enableModdedEffects=false` setting only restricts the random-effects pool; it does not disable these effects. Treasure Sense scans a five-by-five chunk area using `getChunk` every second while active, then filters targets to 24 blocks. Review loaded-chunk behavior and Lootr container coverage before treating it as a harmless outline effect. Existing Screwdriver and tap policies remain independent.

[Texture Expansion 2.8.0](https://modrinth.com/mod/kaleidoscope-texture-expansion/version/WZtNFTrW) remains held. Its actual NeoForge metadata requires Farmer's Delight, which is absent from the selected pack, as well as Cookery. It supplies recipes and shared-namespace overrides, not just textures: all 23 matching Cookery 1.7.0 recipe resources change gameplay fields after visual fields are excluded, and some Farmer's Delight IDs move to Cookery stations. For example, beef-meatball soup changes from two meatballs and three lettuce for one soup to four meatballs and two lettuce for three soups. Cookery already exposes the stockpot visual fields used by the add-on; that does not qualify its ingredients, yields, absent-addon references, Book display, or native data loading. Do not add Farmer's Delight or replace existing culinary recipes merely to obtain these visuals.

## Bucket presentation and seats

Visual Patches binds all six Tavern juice buckets to the existing Refined Buckets body, normal/first-person meshes, and Punchy definitions. It references Tavern's six static native fluid surfaces, preserves GUI/frame/ground models, and changes no fluid, consumption, vessel, or item-use behavior. Cookery's oil is an item/oil-pot system in this selection, not another registered juice bucket.

Cookery includes Sable seat-retention and destruction tags. Tavern 1.2.0 does not. The selected Compat’s default-on `kaleidoscope_cookery.optional_furniture_tags` adaptation makes nine Quark-only references optional in Cookery’s original contribution to its item-content tag and Carry On’s blacklist while Quark is absent. It preserves foreign contributions, ordinary required entries, and Quark-present behavior. [The upstream finding](upstream.md#cookery-conditional-furniture-tags) records the original failure; [the adapter contract](https://github.com/mannie-exe/skyweave-compat/blob/v0.48.0/docs/development/adapters.md#cookery-optional-furniture-tags) owns admission and retirement. This tag repair is separate from moving-seat behavior.

Both native seat entities validate the block at their current position and suppress ordinary movement, so adding a tag alone is not qualification of moving-seat lifecycle or rider frames. Review current Sable/Aeronautics/Simulated/Beyond ownership before adding a competing seat adapter. Land seating remains distinct from translation, rotation, tilt, disassembly, and reopening.

<a id="cookery-17-candidate-review"></a>

## Cookery version migration

Cookery 1.7.0 is selected. Its resource comparison against the earlier 1.6.0 baseline found 51 added recipes, no removed recipe IDs, and two changed recipes. The additions are 45 syrup-stockpot recipes, five raw-skewer recipes, and the kitchen shelf. Apple, chorus-fruit, glow-berry, and sweet-berry skewers each use two fruits and one stick; the caterpillar skewer uses one caterpillar and one stick. The shelf uses four barrels around one dispenser. The pack retains these native costs.

Both fixed and flexible dough-drop soup recipes change their flour ingredient from `c:flour` to `c:flours/wheat`; their other ingredients and outputs are unchanged. This agrees with the authored ordinary-flour family and does not replace the selected milling or dough policies above. Recipe resources alone do not establish registry continuity, serving, container returns, rendering, or saved-item compatibility. Stockpot, shelf, and food controls retain their separate evidence scopes; coverage beyond the recorded controls remains a separate playtest task.

Retain the native 1.7 stove and oil-tool behavior for the alpha trial. Newly placed stoves start lit, whereas native 1.6 placement starts unlit. Extinguishing with a survival shovel still costs one durability point. This placement-default change does not introduce a pack fuel or ignition rule, and the trial does not rewrite existing block states.

Oil transfer now accepts the plural `kaleidoscope_cookery:kitchen_shovels` item tag in pots and enamel basins; stove extinguishing uses that tag when clearing stored tool oil. Stirring and serving retain the separate singular `kaleidoscope_cookery:kitchen_shovel` tag. Cookery's shipped tags still name its original shovel. A private test input adds a wooden shovel only to the plural tag to demonstrate the changed consumer; the pack does not add that entry.

The five candied skewers also retain native placement and retrieval. Secondary use places an upright block on a top face or a side block on a horizontal face; the bottom face refuses placement. A matching item adds one up to the native block limit, consuming one in survival and retaining the held stack in Creative. The native block action gives one item to an empty hand or publishes one loose item when a different item is held. Removing the last item removes the block. Limits depend on the item and upright/side form; the pack adds no replacement storage or interaction rule.

[The Cookery migration controls](verification/integrations.md#cookery-17-migration-controls) record stove/oil and skewer tests, including their FakePlayer and networking limits. They do not qualify all cooking or saved-item behavior.

## Cookbook integration

[The player guide](../cooking.md#cookbook) owns book acquisition, source modes, controls, and item recovery. Cooking: The Book owns its screen, nine-slot book inventory, recipe matching, and persistence; Diegesis provides its scene/runtime integration, and re:form owns the settings workflow. Resource Patches does not replace those behaviors.

[Dependency selection](patches.md#dependency-selection) owns provider admission and coupled update policy. Keep both-side Cooking: The Book installation coherent; preserve book UUIDs, item components, favorites, and source choices. The alpha namespace change from `cookery_stock_aid` to `cooking_the_book` deliberately has no automatic conversion or coinstallation route; old books and their contents may be lost. New books use the new namespace. Recipe selection is session-local. Return stored items before removal or downgrade; the Auto source state has no qualified downgrade conversion.

The selected public pair is Cooking: The Book 0.3.1 and re:form 0.9.1. The book requires stable re:form `[0.9.1,0.10.0)`; existing Compat and Styled ranges already admit that library patch. Preferences are native-owned: schema 2 preserves all six valid schema-1 choices and adds Book size 100, Tray size 100, and Tray gap 12. New documents default the drawer closed, while existing explicit drawer choices survive.

Do not distribute a replacement preference file or reset books, tray items, favorites, or source choices during adoption. Size changes apply when reopening the book.

Focused producer checks cover normal/flexible wok and stockpot suggestions, keyboard flow, item custody, settings save/fresh-reader persistence, and a dedicated-server writer/reconnect control. They do not qualify every recipe, remote lifecycle, localization, accessibility case, or whole-pack interaction. Record exact executed subjects and limits in [pack verification](verification.md); a metadata-admitted successor needs affected checks before adoption.

## Updating and verification

On updates, compare the exact recipes and discovery resources, common tag graph, native food/container registration, dropped-item action, Create fallback/event API, custom drink-data loader, tap behaviors, seat entities, and fluid registrations. Resource Patches declares optional ordering after Create, Cookery, Tavern, Factory, and Power Grid so its recipe/effect replacements win consistently. Reconcile each override against the selected upstream resource; retire native-equivalent repairs instead of keeping duplicate owners. Keep the exact Tavern source pin and bucket catalogue aligned with the selected dependency and rebuild through the existing visual generator.

Use native recipe/tag/crafting controls for both flours/doughs, mixed batches, water-bucket remainders, bread/slime and non-food consumers, disabled originals, tray policy, and effect-map loading. Review actual first-/third-person bucket use with the current animation/render stack separately from resource generation. Source checks and archive builds do not prove gameplay custody or shader correctness. Publication and installed-instance sync require their own owner selection.
