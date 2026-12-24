# Inventory controls

Mouse Tweaks owns drag and wheel gestures. Inventory Profiles Next (IPN) adds manual sorting, transfers, slot locking and refill. Neither replaces the game's ordinary Shift-click transfer or crafting behavior.

## Move and inspect items

InvMove permits movement in ordinary inventories. Focused text fields, Ponder, books, advancements, unrecognized mod screens, and the journal keep it disabled. Opening an inventory retains sneaking and does not dismount a seated player.

Hold Shift over a shulker box to preview its contents. Clean Tooltips shows durability and enchantments without extra blank lines between sections.

## Authored defaults

| Interaction | Owner and behavior |
| --- | --- |
| Drag and wheel transfer | Mouse Tweaks; IPN scrolling and swipe movement are disabled to avoid overlap |
| Manual sorting | IPN, middle-click over an inventory; the three sort buttons remain available |
| Recipe lookup | EMI; the pack leaves R available |
| Tool replacement | IPN Auto Refill looks for a spare at six durability points remaining |
| Stack replenishment | IPN Auto Refill replenishes consumed stacks |
| Equipment profiles | Available for deliberately configured, manual gear switching |
| Armor refill and hotbar restocking | Disabled in the authored defaults |
| Continuous crafting | The checkbox is visible and starts unchecked when a crafting screen opens |
| IPN settings and overlay-editor inventory buttons | Hidden in source defaults; use the mod's configuration screen instead |

Open **Mods → Inventory Profiles Next → Config** to change these preferences. Seeded settings do not replace an existing player's choices. A source change does not prove an installed instance has it. Refill indicators keep their current magenta artwork; a quieter texture treatment is deferred.

## Recipe-viewer families

EMI's expandable families organize building palettes by material, furniture and repeated machinery by type, Cookery dishes by cooking, and fishing catches by journal-level collection. Seeds/crop starters, fungi, and vegetative starters have separate families; cocoa beans and pitcher pods are included. Each stack has one owning family, while its recipes, name, components, and native abilities stay unchanged.

Expand the “+” entry to browse its children. Larger palettes may span the available display area; search remains useful for narrowing them. Reliable EMI's settings retain your family enable/priority choices. This iteration is a DEV playtest candidate; report missing peers, confusing representatives, or navigation limits rather than treating the group as a crafting-equivalence claim.

## Crafting and automation

KleeSlabs lets you break the targeted half of an ordinary double slab. Additional Placements still owns rotated placement, and Offgrid still owns its mixed-material assemblies. KleeSlabs must be installed on the server for its breaking behavior; a client-only update cannot add it to a remote server.

Vanilla Shift-click on a crafting result makes as many outputs as the grid and inventory permit. Check **Continuous Crafting** to let IPN refill the grid and use its repeat controls on the current screen. Opening a new crafting screen resets the checkbox to off.

## Refill and reserved slots

You can use both kinds of Create sandpaper until they break. IPN skips early replacement for unenchanted items with a maximum durability of eight or less.

IPN watches the selected hotbar slot and offhand. It draws spares from main inventory storage. Other hotbar slots remain available for deliberate switching. A healthy spare of the same item takes priority. When only another material in the same category is eligible, IPN can swap it in and retain the worn tool in storage.

Hold **Left Alt** and click an inventory slot to edit its lock with the default bindings. **Auto Refill → Use Items From Locked Slots** starts off, so locked storage slots reserve their spares. A lock on a selected hotbar slot still allows refill there. Use **Ctrl+left-click** over a hotbar slot in survival inventory or **Ctrl+R** on the selected slot to toggle refill for that slot. The temporary **Right Control** tool control bypasses pre-break replacement while held and briefly after release. Ordinary replacement after a tool runs out can still occur.

## Known creative-screen issue

Compat's optional repair handles FTB Library's return to an existing creative inventory screen when native closing reset its client menu. It preserves survival/chest behavior and a newly active server menu. With the adapter disabled or on older builds, close and reopen the inventory to clear misplaced IPN controls. Texture changes cannot repair stale screen or container ownership.

Report the screen, game mode, and action sequence when an inventory interaction differs from these defaults.

## Pickup notifications

Loot Journal briefly lists your item and experience pickups in the lower-right corner. The pack seeds five visible entries, a nine-entry queue, and a four-second display. Nearby-player tracking and ray glow start off. Open **Mods → Loot Journal → Config** to change layout, merging, filters, effects, and themes; existing preferences remain yours.

Loot Journal replaces Pick Up Notifier. It can obtain ordinary pickup notifications from a vanilla server; exact partial-stack and direct-to-backpack accounting additionally depend on its server support. Client-only installation does not establish those enhanced paths. Resource packs can supply themes without changing item or inventory behavior.
