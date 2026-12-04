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

Cookery: Stock-Aid suggests normal and flexible wok and stockpot recipes from available ingredients. It does not cook, and other station families are not supported. The review book is available through `/give @s cookery_stock_aid:cookbook`; normal survival acquisition has not been added.

The tray contains nine real item slots, ordered left to right. Auto source mode uses inventory when the tray is empty and switches to tray-only while it holds ingredients. Clearing the tray restores inventory matching. Manual choices stay selected through tray edits; older books retain their choice until you select Auto.

Use the labeled controls and icon tooltips to inspect recipes, change filters, manage favorites, or return tray items. The missing-type slider runs from 0 to 3. Base and vessel icons show the actual recipe requirements. A base-tilt preference in settings runs from 0° to 90° and defaults to 42°; close and reopen the book after saving it.

Tray contents, favorites, and source choice persist with the book. Remembered recipe selection lasts only for the session. Return all tray items before removing or downgrading Stock-Aid; do not discard a book containing ingredients.

These instructions describe the selected source. Check the installed pack’s release before expecting these additions in an older installation. [Culinary integration](../development/culinary.md) owns configuration, recipe policy, and verification limits.
