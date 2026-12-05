# Create: Skyweave 0.27.0

## Harvesting and cooking

- Add RightClickHarvest with no hoe requirement or hunger cost, radius harvesting enabled, and reward experience. No hoe harvests one target; wooden hoes reach two positions, stone five, iron nine, golden/diamond thirteen, and netherite twenty-five. Tool durability, permissions, and protection checks remain native.
- Include Compat’s consistent picking for berries, supported Cookery crops, rice, fruit/stems, and columns. Preserve column bases and rice roots. Grapes remain shears-only.
- Disable Cookery sickle crafting, recipe discovery, and special use. Preserve existing items, ordinary breaking, and creative/testing access.
- Add Cookery: Stock-Aid 0.1.0 with Diegesis 1.0.0-beta.21. Its nine-slot cookbook suggests normal/flexible wok and stockpot recipes; it does not cook. Auto selects inventory for an empty tray and tray-only for a nonempty tray. Favorites, items, and source choice persist with the book; recipe selection is session-local. The review item uses `/give @s cookery_stock_aid:cookbook`; survival acquisition is not added.

## Equipment and combat

- Include responsive Parachutist deployment during ascent, apex, or descent, with a three-tick takeoff buffer. Failed attempts no longer consume the native debounce; successful deployment retains its five-tick debounce and native safety/movement rules.
- Include Compat’s Better Combat partial-mining item-use correction. Mining no longer introduces a false item-use delay when Use was already eligible. Actual attack timing, HIT/MISS, feints, shield delay, and the displayed attack meter remain native.

## Settings and dependencies

- Update to public re:form 0.6.0, Skyweave: Compatibility Patches 0.48.0 (prerelease), and Lootr: Styled 0.4.0. Keep one coherent re:form installation; the selected consumers admit stable 0.6.x releases and reject older/private development inputs.
- Include shared setting facts/icons, unavailable-document recovery, and corrected grouped-footer layout. Saving and applying remain distinct; each setting retains its owner’s application timing.
- Retain the selected Sodium/Sodium Extra betas, Flashback NeoForge Fixed 1.0.21, direct Iris/Colorwheel/IrisSearch sources, standalone Veil/ImGuiMC, and Analog Audio selection. These renderer and acquisition exceptions remain deliberate.
- Align Shader Lab’s public Compat runner and Replay Studio’s derived public settings/cookbook dependencies with the playable pack. Studio still excludes its documented optional optimizers.

## Capture tools and controls

- Add client-only Pixelshot 21.1.2 and Isometric Renders 0.4.7+1.21 to the playable pack and Replay Studio. Pixelshot uses its NeoForge build; Isometric Renders uses the existing Sinytra Connector and owo-lib. The server needs neither capture mod.
- Set fresh-install controls to F6 for the Pixelshot camera, Shift+F6 for its menu, Mod+F6 for a high-resolution screenshot, and apostrophe for Isometric area selection. Move Veil’s editor to Shift+F12. Mod means Command on macOS and Control on Windows/Linux. Camera rotation uses arrows, zoom uses Page Up/Down, and panorama/preset cycling remain unassigned.
- Existing installations retain saved bindings. Review Options → Controls to adopt these keys and free Veil’s old F6 assignment. Pixelshot camera/export preferences remain local after their initial seed.
- Add filming instructions for still-image capture and `/isorender` output. Startup and registered-control checks passed; rendered output with shaders, moving constructs, and replays remains for playtesting.

## Documentation and update guidance

- Add harvesting/cookbook instructions, refresh the exact content inventory, correct stale compatibility text and links, and clarify build prerequisites and metadata ownership. Reorganize maintained guides around player and maintainer tasks, and use the transferred inherent-design repository links. Prison dimension changes are design notes, not installed content.
- Update both client and server to a coherent pack before multiplayer use. Preserve worlds, player data, book contents, preferences, and installation-local settings; no world reset is required by this release. Review managed-file conflicts rather than overwriting local edits silently.
- Return all cookbook tray items before removing or downgrading Stock-Aid. Older books retain their manual source choice until Auto is selected. Later metadata-admitted Diegesis betas are runtime attempts, not qualified combinations.
- Producer native checks cover the changed adapters and cookbook slices; source/archive checks do not establish every physical input, full-pack protection interaction, recipe, renderer, lifecycle, or accessibility case. Preparing this release does not sync or restart installed instances.
