# Harvesting and the cookbook

RightClickHarvest picks mature crops with Use and replants supported crops. You do not need a hoe, and harvesting adds no hunger cost in the pack defaults. Successful harvests use the mod’s reward experience policy. Grapes keep their native shears-only interaction.

## Hoe harvesting

Use a hoe on a supported mature crop to harvest a larger area. The clicked crop is the center, except that a wooden hoe adds one crop farther along your facing direction. Empty or ineligible positions are skipped; protection and permissions still apply.

| Held tool             | Horizontal footprint                 | Positions |
| --------------------- | ------------------------------------ | --------- |
| No hoe                | Clicked target                       | 1         |
| Wooden hoe            | Clicked target and one farther ahead | 2         |
| Stone hoe             | Center and four adjacent positions   | 5         |
| Iron hoe              | 3×3 square                           | 9         |
| Golden or diamond hoe | Diamond within 5×5                   | 13        |
| Netherite hoe         | Diamond within 7×7                   | 25        |

Tools retain native durability and harvest wear. A batch stops when the held tool breaks or changes. Disabling radius harvesting returns to single-target use. Berries and supported Cookery pickable crops use the same footprints; supported columns retain their base, and rice harvesting retains and resets its root. Grapes are excluded.

Cookery’s sickle recipe and special use are disabled. Existing sickles remain in inventories and worlds; ordinary left-click breaking is unchanged.

## Cookbook

**Cooking: The Book** suggests normal and flexible wok and stockpot recipes from available ingredients. It does not cook, and other station families are not supported. Craft one ordinary book with one bowl in any crafting grid to obtain it. You can also cook one ordinary book in an oiled, heated wok: wait 200 ticks, stir three times, then sneak-use a kitchen shovel to collect it. This is a normal recipe, not a flexible-quality dish. For operator testing, the item ID is `cooking_the_book:cookbook`.

The tray contains nine real item slots, ordered left to right. New preferences start with the tray drawer closed; an existing saved drawer choice is preserved.

Auto source mode uses inventory when the tray is empty and switches to tray-only while it holds ingredients. Clearing the tray restores inventory matching. Manual choices stay selected through tray edits; older books retain their choice until you select Auto.

Use the labeled controls and icon tooltips to inspect recipes, change filters, manage favorites, or return tray items. The missing-type control offers 0, 1, 2, or 3 types. Ingredient amounts, base, and vessel information describe the actual recipe requirements. Recipe details also show nutrition for the recipe’s display item; cooking quality and other modifiers can affect the meal you actually produce. A base-tilt preference in settings runs from 0° to 90° and defaults to 42°; close and reopen the book after saving it.

Book size, Tray size, and Tray gap are separate settings, with defaults of 100%, 100%, and 12 respectively. Save the settings, then close and reopen the book to apply them; saving does not resize the current scene.

The suggestion list wraps and Search is inline. Filters opens on the right page in place of recipe details; dismiss Filters to return to the details. Quantity variants can share a suggestion card; choose an actual recipe variant before reading its details or favoriting it. Normal and flexible wok/stockpot details use compact ingredient grids with separate Base and Vessel rows. Grouping changes presentation, not recipe IDs, quantities, or cooking behavior. Acquisition recipes for the book are excluded from meal suggestions and favorites.

Nutrition defaults to two fixed hunger/saturation unit icons with exact numeric gains beside them, including fractions. Black contours follow the icons' shapes; they do not add square frames or empty hunger backgrounds. Turn Nutrition numbers Off in the cookbook settings and Save to use the proportional icon row instead. Existing preference values are preserved; a missing setting defaults to On. The optional row uses at most ten symbols and identifies overflow; its numeric tooltip remains uncapped.

Readiness remains in the recipe list, while the detail page marks missing ingredients in red without repeating an overall readiness banner.

Tray contents, favorites, and source choice persist with the book. Remembered recipe selection lasts only for the session. Return all tray items before removing or downgrading Cooking: The Book; do not discard a book containing ingredients.

### Moving from Cookery: Stock-Aid

Cooking: The Book uses different item, component, and configuration namespaces from the retired Stock-Aid project. There is no migration for old `cookery_stock_aid` books, their embedded tray items, or favorites. Return ingredients and back up the world before replacing that older mod, then create a new book; do not install both projects together. Existing Cooking: The Book items retain their own versioned format and do not require replacement for every pack update.

These instructions describe the selected source. Check the installed pack’s release before expecting these additions in an older installation. [Culinary integration](developers/culinary.md) owns configuration, recipe policy, and verification limits.
