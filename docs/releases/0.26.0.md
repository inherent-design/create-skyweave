# Create: Skyweave 0.26.0

## Settings and controls

- Update to public Skyweave: Compatibility Patches 0.47.0, re:form 0.5.0, and Lootr: Styled 0.3.0. Compat opens directly into workspace Home, retains navigation on Home and settings pages, and uses clearer setting descriptions and compact entry metadata. Current-world settings remain a separate, guarded editing context.
- Retain draft, Undo/Redo, save, and application ownership through the re:form migration. Keep one shared re:form 0.5.0 installation; older Styled 0.2.1 requires 0.4.1 and cannot be mixed with this release.
- Disable Flashback's tip-of-the-day popup in fresh defaults. Existing player-owned preferences remain preserved.

## Gameplay and content

- Update Create Propulsion to 2.0 and its authored configuration, Kaleidoscope Cookery to 1.7.0, Create Radars to 5.1.3, Create: Connected to 1.3.4, and Traveler's Backpack to 10.1.42. Retain the reviewed portable workstations, cold storage, cooking, and native propulsion behavior.
- Add Macaw's Bridges 3.1.2 and MezzConfig GUI 0.7.1. Update JEI to 19.76.1.484 and remove obsolete JEI search configuration.
- Repair Propulsion platinum crushing recipes and condition optional block loot so absent providers do not leave invalid item references. Retire obsolete wing/casing resource overrides.

## Visuals, audio, and compatibility

- Select Sodium 0.8.14-beta.3 and Sodium Extra 0.9.6-beta.2 with standalone Veil 4.4.0 and ImGuiMC 2.0.5. Retain original Iris 1.8.14-beta.1, Colorwheel 1.3.2, and IrisSearch 1.8.4 downloads through the documented provider-metadata workaround.
- Retain Compat's Veil fluid-normal and Grassrise Sodium adaptations, and include its qualified native construct-ownership correction. Standalone Veil does not replace the Sable JAR or rewrite its nested libraries.
- Update Analog Audio to 0.1.6, Flashback NeoForge Fixed to 1.0.21, and RAY's 3D Rails to v3.8. Keep the native-owned audio and replay controls; experimental animation, VFX, and unfinished Compat work remain separate.
- Update Controlling, CreativeCore, Curios, EMF, ETF, ModernFix, Questlog, and Snow! Real Magic to the reviewed locked selections. Exact versions and sources are listed in [the mod list](MODLIST.md).

## Build and distribution

- Prefer automatic compatible dependency selection while retaining exact resolved versions and digests in the lock. Keep explicit overrides for documented metadata, compatibility, or acquisition failures.
- Correct the Atlas resource-pack status check to recognize automatic provider selections and validate declared URL inputs against the lock.
- Align the playable pack, Shader Lab runner, and derived Replay Studio with the same public Compat/re:form/Styled cohort. Replay Studio preserves its optimizer exclusions and replay-level settings.
- Keep unfinished Atlas authoring work outside this release. Previously accepted model sources and the existing Atlas remain available.

## Updating existing installations

- Stop the client and server before updating, and retain a backup of the installation and world. Preserve generation identity, LOD data, access lists, host settings, and explicit feature opt-outs. This release performs no world reset or automatic regeneration.
- Propulsion 2.0 changes its configuration schema. Use the supplied configuration through the normal update process, and review any managed-file conflicts rather than copying old keys over it.
- Native preferences and seeded settings are preserved. To disable Flashback tips in an existing profile that retains its own config, turn off the tip-of-the-day preference explicitly.

## Verification boundaries

- The public Compat runtime's 1,277 classes match its qualified development candidate. Its settings writer/reopen and dedicated admission checks, and the provider's affected UI checks, retain their original scopes. The combined development client reached normal sound and texture initialization with the selected renderer betas.
- Release checks cover source tests, maintained resources, dependency/side placement, and distribution integrity. They do not establish a new full-world, multiplayer, shader-performance, or complete animation/replay qualification.
