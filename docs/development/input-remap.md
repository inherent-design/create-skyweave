# Complete input map

The workflow tables summarize authored controls in `overrides/client/options.txt` and the existing custom preference files. They are source defaults, not every player’s saved keys or a new physical-input qualification. The detailed post-fix ledger is retained as historical review evidence. [Input ownership](keybinds.md) owns dispatch constraints and maintenance; [registered inputs](keybind-inventory.md) preserves the dated native capture. Existing players keep seeded choices until deliberate reconciliation.

## Controls by workflow

**Mod** on native mappings means NeoForge CONTROL: Command on macOS, Control on Windows/Linux. Custom libraries retain their own modifier semantics. Effortless undo/redo declare CONTROL explicitly and use that platform modifier through the qualified optional Compat repair. Native physical-Control fallback remains upstream behavior only for mappings without a declared modifier. Function keys can require Fn. Preserve fixed native F3/debug, narrator, text/IME, clipboard, and OS shortcuts rather than interpreting every shared key as a defect.

| Workflow | Authored controls |
| --- | --- |
| Core play | Native WASD, Space, Shift, Control, Attack/Use, E inventory, Q drop, F offhand, 1–9 hotbar, T chat, slash command and Tab player list. |
| Combat and equipment | V feint; Mod+V Radar designation; Helium Flamingo retains native Sprint fallback; H canopy deployment; Y Accessories; B backpack; = backpack tool cycle; − spyglass. Native equipment, target, and server admission stay authoritative. |
| Equipment toggles | Shift+H shrinking; Mod+P sinking; Mod+K goggles; Mod+L invisibility; Mod+N attractor. |
| Navigation and communication | G Ping; F12 operator Wayfinder; M map; Grave quests; Shift+Grave tracker visibility; Mod+T teams. |
| Player presentation | I Inspect; J emote menu; U orbit camera; F5 native perspective; Mod+U custom camera; Shift+U editor; F9 Punchy settings. |
| Building | Left Alt CNM shape chooser; Mod+Left Alt Effortless radial; F4 modifier settings; Mod+Z/Y undo/redo. Right Alt Create alternate/toolbox/schematic and Copycat fill. Period Simulated tool rotation. |
| Tools | Mod+F4 Analog Audio input mode; Mod+Semicolon rope camera lock; Mod+E Exposure controls. Retain native item Use, mounting, movement and target rules. |
| Capture | F6 Pixelshot camera; Shift+F6 camera menu; Mod+F6 screenshot; apostrophe Isometric selection. Arrow rotation and Page Up/Down zoom require the active orthographic camera. |
| Graphics | Shift+F12 Veil editor; F7 Keybind Atlas; O shader selection; K shader toggle; F8 shader reload; Mod+O Outline settings; F11 fullscreen. |
| Target information | Backslash Jade config; Mod+Backslash overlay; Mod+[ fluid; Mod+] narrate; Shift+[ recipes; Shift+] uses. No numeric keypad required. |
| Inventory | Native transfers; Mouse Tweaks drag/wheel; IPN middle-sort/buttons; EMI R/U/A, Ctrl+F search and Ctrl+O visibility through its native modifier interpretation. Existing profile chords remain custom, not typed sequences. |
| Refill | Physical Right Control replaces Left Alt for temporary tool-replacement bypass. Inventory slot-lock editing retains Left Alt in its different screen context. |

Right Alt deliberately separates Create's existing contextual group from the plain/modified Left Alt building controls. It is not proof all arbitrary offhand/tool combinations are exclusive. Qualify actual held tools, target transitions, and AltGr/platform layouts. No Ctrl+B binding is added; preserve the native narrator shortcut. R stays free of new world actions because IPN uses it as a profile/config chord prefix. An unassigned Helium Flamingo mapping preserves its native Sprint fallback; do not mistake it for an inactive feature.

Moves' U, Mod+U and Shift+U mappings use the qualified native-priority repair. Orbit still requires the native custom camera to be active; Mod+U enables it. F6 belongs to Pixelshot, and Shift+F12 opens Veil’s rendering editor; F7 opens Keybind Atlas. Direct emotes remain menu-accessible instead of adding another default shortcut bank.

## Platform shortcut boundaries

Review every new shortcut against the platform and the actual consumer. The source check rejects a small set of known reservations; it does not certify every OS, keyboard layout, custom dispatcher, or user-defined shortcut.

| Input group | Policy and evidence |
| --- | --- |
| Command+H, Command+Grave | Avoid macOS app hiding and app-window cycling. Shrinking uses Shift+H; tracker visibility uses Shift+Grave. |
| Command+Comma | Avoid the standard app-settings convention. Rope camera lock uses Mod+Semicolon, keeping crouch free during rope use. GLFW's default menu does not itself install a settings command. |
| Modified F2/F11 | Minecraft checks screenshot/fullscreen by base-key identity before ordinary modified dispatch. Jade lookups use Shift+[ / Shift+] for recipes/uses. |
| Other Mod letters, punctuation and navigation | No matching reservation in GLFW's default Cocoa menu for the retained map. App-specific meanings such as print, open, paste, or text navigation are not automatically global shortcuts. Retain expected GUI editing and verify focus ownership separately. |
| Function keys and compact navigation | Fn/media mode, Show Desktop, accessibility shortcuts and compact keyboard mappings can intercept or alter delivery. Controls remain rebindable; title registration does not prove physical delivery. |
| Windows/Linux and alternate layouts | No authored Alt+F4/Tab/Escape/Space window commands or Windows-key chords. Linux desktop bindings, AltGr, IME and customized system shortcuts still require local checks. Native CONTROL maps to Command on macOS; a physical Control+arrow test is a different chord. |

Sources: [Apple keyboard shortcuts](https://support.apple.com/en-us/102650), [VoiceOver shortcut](https://support.apple.com/guide/voiceover/turn-voiceover-on-or-off-vo2682/mac), [GLFW Cocoa menu](https://github.com/glfw/glfw/blob/3.4/src/cocoa_init.m), and [Windows keyboard shortcuts](https://support.microsoft.com/en-us/accessibility/windows/keyboard-shortcuts-in-windows). The pinned LWJGL 3.3.3 macOS ARM64 library reports GLFW 3.4.0. Host shortcut preferences are non-exhaustive evidence; default, menu and custom shortcuts can exist outside their explicit entries. No OS shortcuts are disabled by this map.

## Filming and authoring

Filming/editing controls are first-class, not removed to make a conflict count green. Give one camera controller each shot: exit Moves orbit/custom camera before running a CMDCam path; automatic handoff is not qualified. Flashback starts/finishes recording through its real pause-menu controls and opens replay/edit/export from its native entries; this pass invents no global recording API.

| Action | Authored control |
| --- | --- |
| HUD / screenshot / perspective | Native F1 / F2 / F5. |
| Pixelshot camera / menu / high-resolution image | F6 / Shift+F6 / Mod+F6. Native IN_GAME context; arrows rotate and Page Up/Page Down zoom only in its orthographic mode. Veil’s developer editor moves to Shift+F12. |
| Isometric area selection | Apostrophe; crouch+selection clears; `/isorender` remains the command route. |
| Moves orbit / custom camera / editor | U / Mod+U / Shift+U. |
| CMDCam roll left / right / reset | Mod+Left / Mod+Right / Mod+Down. |
| CMDCam zoom in / out / reset | Mod+= / Mod+− / Mod+Up. |
| Add camera-path point | Mod+Enter. |
| Play/stop camera path | F10. |
| Clear camera-path points | Mod+Backspace; clears the native path, so use deliberately. |
| Flashback marker 1 / 2 / 3 / 4 | Mod+Home / Mod+End / Mod+Page Up / Mod+Page Down. |
| Named live paths | Existing /cam save and /cam load commands; see [filming](../players/filming.md). |
| Native replay editor | Keep its native screen-local timeline/input. Source review confirms P pause; other playback, navigation, clipboard/delete and text-capture behavior still need their actual editor checks. |
| Circuit and quest editors | Preserve native screen-local tools, clipboard, selection, save/undo/redo and focus precedence; all registered entries are listed below. |

Compact keyboards can expose navigation keys through Fn+arrows or equivalent native inputs; hardware/OS interception is not certified by registration. Keep accessible native menus/commands where verified and support rebinding; do not promise every operation has a menu fallback.

## Qualified runtime contract and remaining limits

This source map uses the selected Compat’s input repairs. Their first public delivery was Compat 0.42.0 with re:form 0.2.0; that is historical provenance, not the current dependency pair. [Dependency selection](patches.md#dependency-selection) owns current admission. The pack explicitly enables `punchy_moves.keybinding_modifiers`, `effortlessbuilding.keybinding_modifiers`, `powergrid.keybinding_modifiers`, and `inventory_profiles_next.text_input_protection`. Optional provider versions, physical sides and explicit opt-outs retain their native admission. Turning off a repair does not automatically install a different keymap: restore suitable upstream bindings deliberately before using affected raw consumers.

Moves activation and perspective observation now follow native context/modifier priority; deferred dynamic bindings retain their modifier suffix through native saving and reload. The U camera group depends on that contract. Effortless uses Mod+Left Alt for its radial, with release/focus/context cleanup, and explicit Mod+Z/Y history bindings. Power Grid keeps its screen-local editor keys and physical tool modifiers, including semantic Shift. No shared global matcher or semantic Control-to-Command rewrite is introduced.

The runtime release carries its own bounded native before/after, persistence and lifecycle qualification. This pack's source map and loaded registration have separate evidence; neither implies every tool, camera combination, OS input path, layout, shader or multiplayer interaction is qualified. Unrelated Backpack, Exposure, Punchy legacy and hard-coded Moves paths are not covered by these repairs. Preserve native field focus and test the actual adapted consumer when changing a binding.

Punchy restores `config/punchy/triggerable-keybindings.json` after deferred resource registration. Its explicit legacy unassignments must agree with options.txt on a fresh installation; the native writer retains player edits. I inspection and the J emote menu remain available. Unique legacy clips retain deliberate Controls assignment as a review point, rather than an invented shared menu.

Existing installations keep seeded values. Review the changed stable IDs and reconcile options and native resource-key stores explicitly. Do not replace an entire personal options file merely to update bindings, or overwrite unrelated display/resource/preferences. Authoring a new map does not itself sync a personal instance.

## Complete native ledger

[The retained remap ledger](verification/inputs.md#complete-native-ledger) records the original 224 native mappings, 61 IPN definitions, and 25 EMI definitions. It preserves the before/after decisions and source context; it is not a current registration capture. The workflow table above and [input ownership](keybinds.md) describe later source choices.

## IPN custom definitions

See the [retained IPN definitions](verification/inputs.md#ipn-custom-definitions). The configured libIPN store remains authoritative; chords are held combinations, not typed sequences.

## EMI custom definitions

See the [retained EMI definitions](verification/inputs.md#emi-custom-definitions). Preserve its own alternative bindings and screen focus rules.

## Other input surfaces

| Surface | Pre-Compat decision and remaining qualification |
| --- | --- |
| Mouse Tweaks | Keep right-drag, both left-drag variants and wheel transfer. IPN scrolling/swipe remains disabled. Verify one owner per gesture. |
| InvMove | Preserve admitted ordinary inventory movement and focused-text protection; unknown screens remain off. |
| Carry On | Preserve native empty-hand sneak+Use with target/permission/exclusion rules; unassigned custom carry does not remove this workflow. |
| Skybound | Preserve Use/Jump/Crouch/movement fallbacks; offhand weapon and upgraded rocket/ender activation remain a specific qualification gap. |
| Create/Ponder | Preserve tooltip hold-W, native scene controls and InvMove exclusions; Right Alt tool grouping does not alter Ponder. |
| Mounted/held controls | Retain native cannon, train/linked-controller, joystick, ship, rope and seat rules. Verify actual possession/target transitions. |
| Fixed native input | Keep F3/debug, narrator, HUD/screenshot, text/clipboard/IME and OS ownership. Test F3+F4 against the new F4 mapping. |
| Resource-defined bindings | Test explicit unassignment, registration, reset, reload/restart and custom stores. General inspection/menu remain; unique variants are not declared equivalent. |
| Flashback ImGui / camera | Screen-local input differs from KeyMappings. Test text capture, hold transitions and one camera owner; no global interception. |
| Widgets and editors | Keep Escape/back, Enter, Tab/Shift+Tab, arrows, pointer capture and editing with actual focused descendants/modal owners. |

### Fzzy configured screen controls

These are retained library screen controls. “default” preserves its native rule, not a global wildcard. Runtime/platform interpretation remains library-owned. The TOML metadata version is not an action.

| Entry | Input | Modifiers | Decision |
| --- | --- | --- | --- |
| `pageUp[0]` | keyboard: page.up | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `pageDown[0]` | keyboard: page.down | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `home[0]` | keyboard: home | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `end[0]` | keyboard: end | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `copy[0]` | keyboard: c | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `paste[0]` | keyboard: v | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `cut[0]` | keyboard: x | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `save[0]` | keyboard: s | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `undo[0]` | keyboard: z | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `contextMouse[0]` | mouse: mouse.right | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `back[0]` | keyboard: backspace | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `search[0]` | keyboard: e | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `info[0]` | keyboard: f1 | ctrl=default, shift=default, alt=default | Keep screen-local. |
| `fullExit[0]` | keyboard: escape | ctrl=false, shift=true, alt=false | Keep screen-local. |
| `find[0]` | keyboard: f | ctrl=true, shift=false, alt=false | Keep screen-local. |
| `find[1]` | keyboard: f3 | ctrl=false, shift=false, alt=false | Keep screen-local. |
| `contextKeyboard[0]` | keyboard: f10 | ctrl=false, shift=true, alt=false | Keep screen-local. |
| `contextKeyboard[1]` | keyboard: menu | ctrl=false, shift=false, alt=false | Keep screen-local. |
| `act[0]` | keyboard: enter | ctrl=false, shift=false, alt=false | Keep screen-local. |
| `act[1]` | keyboard: keypad.enter | ctrl=false, shift=false, alt=false | Keep screen-local. |

## Validation and adoption

Recapture the exact packaged client after resource reload. Registration/custom decoding supports only those claims, not gameplay, focus or layout correctness. Exercise new native modifiers, filming/editor actions, tool contexts, F3, mouse/device alternatives, hold/release, reset/reload, existing edited preferences, and custom writers. Keep unresolved limits explicit rather than equating a low duplicate count with correct operation.

Do not copy source defaults over personal options. A separately authorized reconciliation compares old/new defaults and existing preferences, preserves unrelated values, surfaces real conflicts and uses actual dynamic-store owners. Source authoring does not publish or synchronize a personal installation. Apply later Compat-dependent refinements only against exact qualified capabilities.
