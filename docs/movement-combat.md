# Movement and combat

Better Combat supplies melee combat. Omnidirectional Movement lets you sprint and sprint-jump sideways or backward. Use the ordinary attack, use, sprint, and movement controls.

Open **Options → Controls → Key Binds** to change controls. Iris keeps K for shader toggling and F8 for reload. G opens Ping; operators use F12 for Wayfinder. Effortless Building uses Mod+Left Alt for its radial (Command on macOS, Control on Windows/Linux) and F4 for modifier settings; Right Alt groups Create tool menus and Copycat fill. CBC cannon pitch uses Comma, Power Grid editor rotation and the held Simulated tool use Period in their separate contexts. Backpack tool cycling uses = and the spyglass shortcut uses −. Existing installations retain seeded preferences.

## Creative flight speed

Flyspeed provides `/flyspeed <multiplier>` for ordinary creative/spectator flight. Start with `/flyspeed 2`; use `/flyspeed 1` to restore the vanilla base speed. The selected version accepts 0–500, but high values can outrun chunks or be corrected by the server. It does not grant survival flight. The selected JAR has no Ctrl+scroll or P-reset shortcut; use the command. Flashback's enhanced-flight camera and CMDCam paths retain their own speed controls.

## Combat rules

Better Combat uses weapon profiles for attack range, swing shape, wind-up, and combos. Try successive sword attacks, then repeat with an axe and with a compatible weapon in each hand. Give the wind-up time to finish and watch when the target actually takes damage. Test an offhand shield and a placeable block as ordinary Use controls. [Better Combat features](https://github.com/ZsoltMolnarrr/BetterCombat#features).

Try sideways and backward sprinting with the sprint key, then repeat while attacking with a weapon. Omnidirectional Movement changes how sprinting starts and moves. Better Combat's attack timing and movement restrictions still apply. [Omnidirectional Movement](https://modrinth.com/mod/omnidirectional-movement).

The selected Compat corrects one false item-use delay after partial mining: if Use was already ready before mining reset the charge, mining alone does not block it. Actual attack wind-up, hits, misses, feints, the charge display, and ordinary shield delay retain Better Combat’s rules. This applies to item Use generally, including shields, food, and placement.

## Grappling

Skybound adds the Grappling Hook. Its two shaped recipes combine a rope coupling, chain, dough or leather binder, and either two iron pickaxes or two iron sheets; the head materials cannot be mixed. The sheet route rewards investing in a mechanical press. The pack sets its default maximum rope length to **64 blocks**. Throw speed and gravity remain native, so that length does not guarantee the same horizontal firing distance. Upgrades are available through smithing. Native smithing upgrade recipes and upgrade limits remain unchanged.

Existing hooks with an explicitly customized length retain that value. The new default applies when no per-hook length overrides it.

Hold the hook in either hand and press Use to fire. Press Use again to detach, or Jump to release with a jump. While attached, Crouch plus Forward/Back climbs or lowers the rope. These controls reuse the ordinary bindings; optional separate hook controls start unbound. Skybound controls airborne movement while its rope controller is active. Its bundled Create and Sable integrations handle moving attachment targets.

## Animation and camera

Better Combat owns the selected melee attack poses and timing. Touch’n Motion retains native contact and interaction poses. Fancy World Animations, Swinging Lanterns, and Amendments retain their selected world effects; Fresh Animations, Details, Objects, and related packs retain mob/object presentation.

Main does not include Punchy, Moves, Fluid & Foolish, Punched Backpacks, or their inspection, camera, face, and emote controls. Their former seeds are omitted; existing player preferences are preserved. CMDCam, Flashback, Isometric Renders, and the other selected filming tools retain their own controls.

The `punched-3D` branch preserves the optional visual stack for later review. No separately published visual edition has been selected. The [development animation guide](developers/animation-compatibility.md) records current ownership and verification limits.
