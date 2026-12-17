# EMI catalog families

Reliable EMI supplies the expandable “+” groups in the recipe viewer. Skyweave’s reviewed families organize architectural material palettes and functional variants; they do not change recipes, ingredients, material costs, or functional behavior. Native member names, components, recipes, and uses remain authoritative.

The [grouping policy](emi-grouping-policy.md) chooses a browsing lens by domain: furniture and recognizable mechanisms by object type, ordinary architecture by finished material, and explicitly admitted Cookery dishes and fishing catches by their defining activity. A stack has one canonical owner. This source iteration is ready for DEV review under light checks; it is not owner acceptance or a new native UI/performance qualification.

## Source and ownership

Edit `authoring/emi-groups.json`. Schema 2 records stable `material/<name>` or `function/<name>` family IDs, readable labels, and finite member IDs. Ordinary families require at least two IDs; a reviewed component-variant family can use one ID, as Chalk does for its colored stacks. Each family is bounded at 1,024 IDs, and the complete source at 256 definitions including native overrides. These bounds limit authoring mistakes rather than determining page size.

`scripts/emi_groups.py` emits finite exact-ID native REMI regex groups and English translations into Skyweave: Visual Patches through `scripts/build-visual-patches.py`. These are client resources; no common gameplay tags or executable REMI dependency are introduced. Unknown optional providers have no matching stacks. Native zero/one-member handling remains intact.

Use the complete current native index when reviewing coverage, including hidden flags, component-bearing stacks, provider item names, and existing group ownership. Registry or model names alone are discovery leads. Preserve useful native groups for vanilla palettes, ingredients, tools, Create casings, and similar roles rather than replacing them indiscriminately.

The catalog replaces earlier provider/style/form families with the domain-specific owners below. Generated Additional Placements/Rechiseled forms belong to the same material as their base block. Retired Bridges IDs are absent. Material names describe finished native palettes; distinct named materials such as industrial iron and ordinary iron remain separate. Ambiguous materials and distinctive machinery remain individual.

Native REMI assigns each stack to one effective family. Review native and personal groups alongside pack definitions. An expanded family keeps its representative header alongside the individual children, so the header icon can repeat a child icon; that is not membership in two families. Separate partial families with similar representatives remain a classification problem even when their member IDs are disjoint.

Pack material/functional groups use priority `100`, ahead of default-priority built-ins, because native REMI assigns each stack to the first matching group. Unclaimed members retain their native group unless that definition is explicitly retired.

`nativeOverrides` replaces competing shape definitions at their original resource IDs with a matcher that accepts no item; this removes the group without hiding its former members. Other overrides extend reviewed native ingredient/container families using exact IDs, without changing common gameplay tags.

Native replacements retain their built-in priority `0`, so an extension does not raise a native family over an existing personal higher-priority rule. Preserve the native resource ID when extending it so existing enable/disable choices still apply.

This resource pack does not replace personal configuration or creator files. User-authored overlapping families need a higher priority number to take precedence, or a native disable/priority override for the pack group. Inspect existing choices before adoption. Current REMI configuration is under `config/remi`; legacy `emixx` files may still be read. Do not delete them or silently rewrite personal groups.

Old provider/shape family IDs are retired rather than aliased to a broader material. Their saved per-family settings remain on disk but cannot unambiguously determine the new material-family settings. Global grouping opt-outs still apply; review any personal family overrides before installation. Workstation and favorites grouping defaults remain unchanged.

The [integration records](verification/integrations.md#emi-domain-lens-catalog-16-december-2026) distinguish the broader light-check iteration from the earlier native UI sweep and its limits.

## Catalog boundaries and review inventory

The source contains 193 pack families (87 material palettes and 106 functional/acquisition families), 9,277 distinct pack-owned item IDs, and 26 native replacements. Exact IDs in `authoring/emi-groups.json` are the maintained membership inventory; this table describes its boundaries rather than duplicating that source.

| Collection | Current boundary |
| --- | --- |
| Architecture | Cross-provider finished-material palettes, including vanilla/Macaw's/Rechiseled/AP/Create/DnD/Ultramarine forms. Include base, cut, and layered blocks as well as slabs/stairs. A diamond paving pattern does not make an andesite path Diamond. |
| Copycat | 89 effective building items across Create, Copycats+, Linear Bearing, Aeroworks, Simulated Copycats, and Propulsion. Grouping does not qualify their rendering or placement. |
| Furniture | Complete chairs, stools, floor chairs, tables, desks, sofas, cabinets, kitchen cabinetry/drawers, sinks/basins, baths, toilets, coolers, crates, jars, and related object families across suitable providers. Type precedes wood/color; no second material owner. |
| Mechanisms and logistics | Flywheels, fans, cogwheels, millstones, crushing wheels, boilers, display boards, containers/vaults, package handlers, and other repeated objects. Native abilities remain distinct children. Unique production machinery stays individual. |
| Cookery | 106 prepared dishes/servings and nine drinks. Defining cooking recipes plus reviewed special/served outputs supply membership; raw meat, dough, dried tea ingredients, seeds, and furniture do not inherit the umbrella. |
| Fishing | 241 effective catch IDs across eight groups: basic, lakes/rivers, ocean, underground, Nether, lava, void, and air/End skies. Tide supplies explicit journal categories. Starcatcher guide dimension/fluid/biome labels receive shallow reconciliation; there is no new habitat solver. Shared vanilla catches follow Tide's category. Rods, bait, buckets, and incidental junk stay outside these catches. |
| Propagation | 16 seeds/crop starters including cocoa and pitcher pods, five fungi/wart, and ten vegetative starters; native saplings retain tree propagules. Raw carrots/potatoes intentionally have the planting owner. These are viewer memberships, not new gameplay seed tags. |
| Equipment and components | Proper native tools, reviewed armor slots, backpacks, Chalk colors, tackle boxes/boats, wingsuits, parachutes, and appropriate repeated equipment. The porcelain tool-tag repair feeds native tool groups; no tool roster is frozen in viewer resources. |
| Former groups | Every current member from both the earlier 469-family source and the rejected 90-family iteration is accounted for. Retired Bridges items remain absent; the sole remaining individual former member is polished Ebony plank stock, with no second architectural Ebony peer after furniture moves to type families. |

The largest current family is Bricks at 278 IDs. That is a source count, not a one-page usability claim. No numerical/alphabetical subdivisions or duplicate shape groups are used to conceal its size. Owner review should check large palettes and representatives as well as the newly covered families.

The Buckets and Ingots native extensions remain. Seeds is retired in favor of reviewed propagation families; Food and Flowers retain only their remaining members so they do not present partial competing collections. Native tools, component handlers, and other useful roles continue to use their original definitions. New family IDs do not inherit unrelated old family preferences.

Bottled letters, unopened messages, and broken bottles remain individual because their actions/states differ. Starcaught buckets remain individual rather than implying standard bucket capacity. Decorative food displays, ivy, bonsai, and lotus are separate semantic decorations, not meals or plantable stock. A model, suffix, or recipe is never permission to change gameplay tags.

## Adding or changing a family

1. Inspect exact provider registrations, item names, effective item tags, hidden/generated/component entries, native groups, and actual index settings. A block tag or model filename is not proof of an item’s EMI membership.
2. Apply the selected material/functional policy and identify concrete members/exclusions. Preserve functional forms and meaningful material distinctions. Use the existing family ID for a compatible change, and avoid duplicate ownership across pack families. Keep the label and icon/representative member recognizable in the native UI.
3. Check native group overlap and configuration priority, optional-provider behavior, zero/one-member results, and existing user choices. Exact finite membership prevents an incidental future suffix match from silently adopting a new block.
4. Generate Visual Patches with its owning builder and run `python3 -m unittest discover -s tests -p 'test_emi_groups.py'`. Review resolved member IDs, unexpected omissions, and relevant native index counts.
5. Use the selected verification route. Light authoring passes compare complete effective-ID/component coverage, old-member transitions, generated resources, and the coherent export before DEV owner review. A selected native sweep additionally exercises search, expansion/collapse, components, recipes/uses, transfer, favorites, drag, permitted cheat contexts, and relevant reload/OFF boundaries. Record what actually ran; source counts alone are not UI acceptance.

Regenerate through the visual builder rather than editing its ZIP. Keep current source inputs, membership checks, and executed evidence separate. Client resource presence without REMI is harmless; it does not establish behavior with an unsupported REMI version.

## Existing viewer integrations

EMI is the selected browsing interface. JEI remains installed because EMI's JEMI runtime bridge imports provider categories; the installed Create, Power Grid, Rechiseled, and Hands-on Fishing artifacts expose JEI plugins. Do not remove the bridge source or add a competing adapter without comparing effective categories and recipes.

| Selected component | Responsibility |
| --- | --- |
| EMI with JEI/JEMI | Item/recipe browsing, favorites, recipe trees, and imported JEI integrations. A custom recipe still determines whether tree planning is valid. |
| EMI Loot | Loot-table information for supported chest, block, and entity paths; custom conditions and late mutations need their own verification. |
| Reliable EMI | Stack groups, creative-tab browsing, and related viewer presentation. |
| Distraction Free Recipes | Visibility of the item sidebar, independent of family membership. |
| Just Enough Structures | Structure browsing, previews, and structure/loot integration; previews do not prove actual world placement. |

Content mods also bundle viewer plugins. Source inspection found native EMI entrypoints for Starcatcher, Cookery/Tavern, Travelers' Backpack, Copycats+, Accessories, and other selected content. Annotation presence establishes an integration entrypoint, rather than full gameplay/transfer qualification. Existing client logs separately show multiple selected plugins loading through EMI and JEMI.

Compat's own EMI plugins preserve canopy recipe presentation/component remainders and hide Refurbished items disabled by the synced content policy. The canopy recipe intentionally declines automatic recipe-tree planning where a representative output cannot safely describe arbitrary component-bearing results. Keep that distinction when reviewing an addon that claims better tree support.

For new add-ons, identify the missing information or broken interaction first. Compare current native/JEMI categories, exact Minecraft/loader compatibility, component semantics, server-data fidelity, and optional dependencies. Native EMI support can improve an existing JEI bridge path, but must justify replacement or coexistence without duplicate recipes, hidden categories, or unsafe transfer assumptions. Do not add both versions of the same effect, trade, or loot information feature by default.

## Recipe viewer visibility

Distraction Free Recipes (DFR) controls when the recipe viewer’s item list appears. The pack enables hiding the list until a search, keeps the search hint and visibility toggle button, and leaves reduced search-box opacity off. Reliable EMI’s families organize the entries inside that list; their membership and recipe semantics remain independent.

DFR 2.0 is standalone, so TxniLib is no longer selected. Preferences now live in `config/distraction_free_recipes.json` as a client seed. The new native reader does not import the old TOML file. When upgrading an installation with customized settings, preserve any existing new JSON file; otherwise carry the four old values across before launch: `Enable Distraction-Free Mode` → `enabled`, `Lower Opacity ?` → `lowerOpacity`, `Show Help Text` → `showText`, and `Show Toggle Button` → `showToggleButton`. Retiring the old pack seed does not authorize deleting a player’s old configuration or overwriting their preferences. The authored JSON retains the previous pack defaults.
