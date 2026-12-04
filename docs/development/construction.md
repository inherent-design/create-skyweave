# Construction and physical markings

Offgrid 1.0.7 and Chalk 2.0.4 are selected for the current development pack on Minecraft 1.21.1 / NeoForge 21.1.265. Exact sources and versions remain in `empack.yml` and `empack.lock`. Clutter No More, Amendments, Supplementaries, and Fancy World Animations remain review candidates; successful provider admission does not select them.

## Placement and marking policy

Offgrid retains its native surface offsets, multipart overlays, blocklogging, layers, and freely surface-attached frames/paintings. Its six settings live in managed `config/offgrid/common.toml`. Eligibility remains native and selective; missing modded decorative families need data curation before promising universal support. Copycat material transfer, connected surfaces, and special Simulated variants need native-aware support rather than generic textured replacements. Offgrid's existing Create/Sable/SRM integrations remain the first owners; no new runtime Compat hook is added for this selection.

Chalk uses ordinary Use to draw on a full supported face; Sneak+Use selects an unlocked symbol. Its box supplies native color/glow selection. It adds no registered global keybind. Drawn marks occupy a non-colliding block adjacent to their support and store per-face data; they are not arbitrary freehand decals inside occupied blocks. Moving structures, foreign protection systems, and every modded surface are not qualified merely by successful placement on stone.

The pack disables Chalk's optional edible Strength buff through `defaultconfigs/chalk-server.toml`, retaining marking, dyes, symbols, glow, and native acquisition. This is a managed template for newly initialized world server configs. Existing per-world Chalk configuration is not overwritten by editing the default template. No sleep, insomnia, glider, or camping rule is changed; Comforts remains deferred.

## Compatibility ownership and current evidence

Supported shape groups, tags, recipe/loot choices, exclusions, and native rebinds belong in pack data/configuration. Static model corrections belong in Visual Patches. Missing material custody, neighbour lookup, packet authority, or renderer/lifecycle behavior belongs in a bounded native integration or optional Compat adapter after reproducing the relevant mismatch. Preserve source components and native facade physics; do not infer weight from the copied material.

The addition check used the installed 141-mod server-side cohort with only Chalk, Offgrid, and a disposable observer added. Native Chalk Use consumed exactly one durability, its placed mark survived block-entity serialization, and an Offgrid lantern overlay survived serialization. After normal shutdown, a second native JVM reopened the saved world and found both the same per-face mark and the lantern overlay. Both JVMs exited normally. The native server read `chalk.can_eat=false` from the authored default. The generated Offgrid config matches the six authored true values.

This establishes selected direct operations and saved reopening on that cohort. It does not establish full client shader output, authenticated multiplayer action admission, all moving/rotated assemblies, complete family coverage, or Flashback/DH reconstruction. These remain affected adoption checks in the fuller construction-compatibility work. The recorded preview was isolated; it does not establish compatibility for existing saves or authorize another user-facing instance.

Chalk's inspected normal Use path checks the target surface before drawing. Its separate symbol-selection response handler rechecks the held drawing item and symbol unlock, but does not repeat that surface/empty-space validation or the explicit reach/restriction guards present in its removal handler. The drawing helper can place the mark block at the supplied position. This is a source-observed server-authority/stale-selection concern, not a reproduced malicious-client test or a full multiplayer qualification. A useful optional follow-up is to revalidate current loaded target, reach/permission, surface eligibility, and source item when committing a symbol choice. The isolated local preview does not authorize or claim a server rollout or runtime repair.

### Symbol selection and retained sneak input

The local preview exposed a player-reported input issue: after Sneak+Use opens symbol selection, leaving the menu can leave sneaking active until Sneak is pressed again. Chalk 2.0.4 deliberately reports `LocalPlayer.isShiftKeyDown()` as true while its `SymbolSelectScreen` is open; that hook stops applying when the screen closes. The screen has no explicit sneak-key reset. The pack also configures InvMove's ordinary and disallowed-screen sneak policies as `Maintain`. These are relevant input owners, but source inspection alone does not establish which state remains latched after closing.

The issue remains open; no runtime repair or global sneak-policy change is included. Re-entering Sneak is the reported workaround. A focused follow-up should compare physical key release, the rebound Sneak mapping, and player input across selection, cancellation, and focus loss, with InvMove enabled and disabled and with native hold/toggle sneak settings. Any repair should target the stale transition while preserving intentional held/toggled sneak, ordinary inventory behavior, and the selected symbol.

## Amendments and Supplementaries candidate scan

[Construction candidate review](construction-candidates.md) records the inspected Amendments, Supplementaries, and FWA feature families, native overlap handling, and proposed patch owners. None is selected by that review. Use the candidate guide when deciding which features to trial; use the rules above for the installed Offgrid and Chalk behavior.

### Amendments content and overlap

See [amendments content and overlap](construction-candidates.md#amendments-content-and-overlap).

### Supplementaries content and overlap

See [supplementaries content and overlap](construction-candidates.md#supplementaries-content-and-overlap).

### FWA integration and proposed repairs

See [fWA integration and proposed repairs](construction-candidates.md#fwa-integration-and-proposed-repairs).
