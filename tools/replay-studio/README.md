# Replay Studio

Replay Studio is a separate empack project for recording, editing, and exporting Create: Skyweave footage. It inherits the playable pack's exact content, world generation, shaders, resource packs, controls, and compatibility fixes. It does not install into DEV or share a writable game directory with it.

The modpack release includes a separate Replay Studio Prism ZIP and its checksum alongside the playable distributions. Import it as a new instance; keep editing projects and filming worlds with that installation.

## Build a snapshot

From the repository root, use the [pack build environment](../../docs/developers/build.md#python-environment), including empack, Python, and PyYAML:

```sh
empack sync --materialize --yes
python3 scripts/build-pack.py --profile prism
python3 tools/replay-studio/build.py
python3 tools/replay-studio/build.py --check
empack --workdir tools/replay-studio check
```

Prepare the parent through its normal wrapper first so Studio inherits the maintained resources and repaired visual inputs. Studio refuses a missing or incorrectly stamped parent Resource Patches JAR. Release automation passes `--release-tag v<parent-version>` after building the parent in release mode. Studio keeps its own consumer version while inheriting the parent's resource identity; the exporter verifies both identities and the exact carried JAR before staging it for publication.

`--prepare-only` refreshes derived authoring files without acquiring dependencies or exporting. The builder reads the root manifest, lock, bindings, authored overrides, and client templates. It pins provider roots to the parent lock and keeps exact transitive selections and their content types. `--check` and normal builds reject a changed dependency closure, selected version, or expected file bytes before export; explicitly declared local candidates retain their separate digest checks. `empack.yml`, `empack.bindings.yml`, and `empack.lock` retain the Studio snapshot; generated overrides and local artifacts remain ignored. Update the root pack deliberately, then regenerate Studio. Do not independently update Studio's providers to different versions.

### Derive and verify the selected content

Studio inherits the root Compat selection and explicitly enables `flashback.distant_horizons_levels` for its replacement replay-level lifecycle adapter. Source derivation and artifact checks do not establish correct LOD rendering in a particular replay; that remains an in-game check.

On first preparation, the builder copies the root authoring baseline and asks empack to remove the excluded providers. This retains exact provider evidence and records the participation change through empack. Native descriptor checks precede the removal; empack's separate warning about unknown provider relationships remains visible. empack owns subsequent reconciliation and materialization; do not hand-edit its lock. Dependency-owned files in parent overrides remain empack placements rather than becoming duplicate authored inputs in Studio. If changed parent pins make `sync` refuse retained dependents while `update` refuses the changed authored intent, preserve the previous Studio manifest, bindings, and lock, then use the first-preparation derivation route again. Identify obsolete generated provider placements from that original lock and verify their bytes before retiring them; keep authored overrides, user data, and all other providers. The existing no-lock preparation path copies the exact parent baseline and records exclusions through native empack removal. Reconcile and materialize the resulting profile, then require the parent-lock check before export. The source baseline inherits the selected re:form, Lootr: Styled, Skyweave: Compatibility Patches, and Cooking: The Book inputs from the root manifest, including explicitly selected local candidates. Materialize and verify the derived lock separately; a Studio snapshot does not publish local inputs or establish an editing-session qualification.

Before exporting, compare the derived lock and actual mod inventory with the parent selection. Regenerating intent does not necessarily upgrade retained selections or remove a retired dependency from the lock. Apply targeted updates and removals through empack, then regenerate and check Studio; do not hand-edit the lock. Older generated JARs can also remain under `pack/mods/` or `overrides/` and enter an archive alongside their replacements. Delete positively identified obsolete generated copies rather than retaining them as evidence. Keep only useful unique evidence and actual current or rollback inputs. Inspect the finished archive as well as the source files.

## Install or update Studio

The Prism export uses reference delivery and snapshot updates. Import the whole ZIP into a new Prism instance, or preserve the entire exported launcher layout before using empack's `instance install` with `--layout prism` and the embedded release's verified SHA-256. Keep **both** `.empack-tools/` and `.minecraft/.empack-consumer/` in the instance: its pre-launch command needs the consumer release and assets even after game files are installed. Copying only the game files, `instance.cfg`, and launcher helpers leaves an incomplete bootstrap. Verify the actual pre-launch command as well as `instance check`. Do not merge it over a playing instance.

## Still-image capture

Studio inherits Pixelshot and Isometric Renders from the parent selection, including their client-only placement, native preferences, and new-only shortcut seeds. See [screenshots and object renders](../../docs/filming.md#screenshots-and-object-renders). Pixelshot uses its native NeoForge build; Isometric Renders uses the reviewed Fabric/Connector route and the parent owo-lib. Do not install a second Fabric API or ship the disposable input collector. Startup/binding checks do not establish shader, replay, or moving-construct render correctness.

## Rendering choices

`selection.json` owns the excluded dependencies and configuration paths. Studio excludes GLA, Slipstream, Dynamic FPS, C2ME, EntityCulling, MoreCulling, ImmediatelyFast, ModernFix, Lithium, FerriteCore, and Sodium Extra. BlueMap is omitted because it is a dedicated-server service.

Sodium and Iris remain because the selected shader/Colorwheel stack requires them. Flywheel remains part of Create. EMF, ETF, Modefite, the animation stack, dynamic lighting, DH, and the visual correctness adapters retain their content roles. Studio disables Sodium's optional entity, fog, and block-face culling shortcuts and visible-only texture animation, Flywheel's distance-limited updates, and EMF's distance and shadow-pass animation skipping. Ordinary engine frustum/depth tests and mandatory renderer internals remain; this is not a replacement renderer with every optimization removed.

Flashback starts with zero extra dummy frames and AAC audio. Dummy frames render before **every saved frame**; eight multiplies the scene-render count by nine. They can help temporal shader effects, but do not guarantee complete chunk loading. The installed Flashback audio writer's Opus sample-format incompatibility is avoided by AAC. Export preferences remain player-owned after the initial installation.

Dynamic FPS 3.11.4's NeoForge renderer can skip Flashback's manually requested export draws while unfocused or hidden. Flashback clears its target before drawing, so skipped draws can be encoded as black frames. The observed black export and installed code support that diagnosis; no controlled native reproduction has been run for Studio.

## Worlds and replay projects

The content and generation providers retain their root-pack versions. The build checks provider relationships and native required mod IDs, including nested JARs and the established Connector/FFAPI bridge. The removed optimizers do not intentionally remove gameplay content. These checks support expected world compatibility; they do not prove an actual saved-world load. World-load and render qualification are separate from these build checks.

With Connector selected, the native metadata check includes the explicit `provides` aliases in NeoForge descriptors, matching Connector's loader view. The pinned Forgified Fabric API declares `fabric` and `fabric-api`; these satisfy Fabric mods such as FlightSpeed without adding a fabricated provider or changing the parent lock. Plain NeoForge checks keep those Connector-only aliases separate, and universal JARs retain their NeoForge dependency closure.

Use **copies** of existing Skyweave worlds for filming. Keep their per-world configuration and generation identity. Do not use a new pack ID as permission to reset, convert, or regenerate a world. Native C2ME storage is replaced by ordinary chunk handling, but existing-world loading without that implementation still needs a native check. Studio does not copy worlds automatically.

Copy `flashback/replays/` and `flashback/editor_states/` together. The editor-state UUID links a replay to its camera tracks and scene edits. Copy project skins and other referenced custom assets when present; replay ZIPs alone are not complete editing projects. Never copy an active temporary recording or export staging folder as a completed replay.

Flashback records absolute DH data-directory references in replay metadata. Moving a replay does not embed distant terrain or make those databases independent. Preserve the referenced world/LOD data; copied replays can still refer to DEV's existing paths. Relocating those databases and qualifying safe ownership is a separate operation. Missing paths can remove distant scenery even when nearby replay chunks are present.

Photon retains the pack's unsupported-on-Apple limitation. Removing optimization mods does not establish support for a shader, moving machinery, or replay payload that was already unsupported.

## Test a local candidate

An explicitly selected development candidate can override a retained dependency through `selection.json`'s `dependencyOverrides`. Local candidate files must remain inside the parent project and match their declared SHA-256. The builder inspects their native dependencies and copies them into Studio's local artifacts; the exported consumer carries their exact bytes. This does not change the parent pack's pin or publish a release. `featureOverrides` applies Studio-specific boolean startup settings while retaining other authored choices.
