# Packaging and installed identity

This reference defines how authored pack sources become distributions. Use [building](build.md) for commands, [installation maintenance](installations.md) for existing instances, and [release preparation](releasing.md) for publication.

## Source and output owners

| Source | Responsibility |
| --- | --- |
| `empack.yml` | Pack ID, release version, authors, description, runtime, dependency intent, and export profiles |
| `empack.lock` | Exact selected content, hashes, and recorded relationships |
| `empack.bindings.yml` | Selected file placement and installation policy |
| `overrides/common/` and `overrides/client/` | Shared and client-only authored content |
| `templates/` | Launcher defaults and server files |
| `authoring/` | Quests, configuration rationale, models, textures, and visual input declarations |
| `resource-patches/` | Resource-only mod metadata, game data, and supporting assets |
| Separate Atlas repository | Optional authoring application; excluded from game distributions |
| `tools/shader-lab/` | Shader input selection and author-build tooling |

Author manifests use schema 6, locks schema 3, and bindings schema 1. The lock retains the resolved Java policy. Regenerate metadata with empack; changing a schema number is not a conversion. [Installation policies](authoring.md#installation-file-policies) define managed and seed ownership.

Generated JARs and archives are ignored by Git. Keep worlds, credentials, server lists, raw logs, and host-specific paths out of distributed overrides. The ignore rules retain shared editor settings, locks, and Minecraft tags while excluding generated data and local credentials.

## Generated resources

`scripts/build-pack.py` prepares Parachutist policy bundles, resource-pack repairs, Resource Patches, Visual Patches, and animation packs before invoking empack. Raw empack consumes those prepared files; it does not run the wrapper's preparation. Use each generator's `--check` to compare existing output without replacing it. Unchanged output keeps its timestamp.

Resource Patches contains shared data and journal assets. Quest definitions ship from common configuration, while client presentation settings ship from client configuration. Visual Patches combines the selected models, textures, and compatibility resources. Its owners are `authoring/visual-patches.json`, `authoring/texture-resources.json`, `authoring/resource-selections.json`, and the enabled model recipes. Source-only donor archives stay outside the enabled resource stack; generated output carries the needed textures and notices. Unknown input versions, changed model structures, or missing approval fingerprints stop generation for review. See [visual maintenance](patches.md#visual-patch-boundaries) and [model authoring](visual-resources.md).

Repair ZIPs keep the selected provider filenames and replace those files through explicit client overrides. Retain their original archives and check the repairs with `python3 scripts/build-resource-pack-repairs.py --check`. Resource builders omit Finder/AppleDouble and Windows desktop metadata, use stable archive ordering, and avoid rewriting unchanged output.

## Pack identity

`empack.yml` owns the pack ID `create_skyweave` and release version. `scripts/pack_identity.py` reads empack's schema-2 build explanation and requires a current lock and selected profiles. `scripts/build-resource-patches.py` stamps an in-memory metadata copy; it does not edit the authored descriptor.

The generated `[modproperties.skyweave_resource_patches]` table has these exact fields:

| Key | Type | Value |
| --- | --- | --- |
| `skyweave:identity-schema` | Integer | `1` |
| `skyweave:pack-id` | String | `create_skyweave` |
| `skyweave:pack-version` | String | `DEV`, or the manifest version in release mode |

A version is a 1 to 128 character ASCII token matching `[A-Za-z0-9][A-Za-z0-9.+_-]{0,127}`. Normal local/branch builds use `DEV`. `--release-tag` must equal `v` followed by the manifest version and cannot select `DEV`. Use the same identity mode when checking prepared resources. Duplicate authored identity properties are rejected.

Stamping preserves the resource mod's `skyweave_resource_patches` ID, own version, stable filename, dependencies, and unrelated properties. A display-name edit does not rename IDs or installed files. The [naming policy](../../AGENTS.md#naming-and-artifact-identity) owns canonical names and presentation fallbacks.

Compat's client footer combines the installed baseline with its loaded mod version. A modified installation retains its baseline; absent or invalid properties use the standalone label. Resource/language reload invalidates the branding cache. These properties do not change terrain identity, server authority, or early loading screens.

## Export validation

The wrapper checks the Resource Patches JAR carried by each export, rather than trusting the source directory:

- Modrinth exports carry one JAR in overrides and, in release mode, a matching `versionId`.
- Reference exports carry one consumer recipe with the matching pack/version and one hash-verified Resource Patches asset.
- Bundled exports carry one direct JAR. A competing direct/reference owner is rejected.
- Studio uses its independent consumer identity but carries the exact prepared parent JAR.

Missing, stale, duplicated, mismatched, or escaping resource selections fail validation. Archive integrity and content/side checks remain separate from gameplay. Local edits can change bytes without changing filenames; released checksums identify published assets. Where only compressed template headers vary across Python environments, compare the decompressed template content as well as retaining the archive identity.

## Reference bootstrap

Prism and server references include `.empack-tools/empack-bootstrap.jar`, preparation/launch records, an immutable `release.json`, and content-addressed assets. Keep them together. Prism stores the consumer under `.minecraft/.empack-consumer/`; the server stores it at the instance root's `.empack-consumer/`.

The invocation binds the release digest and exact exporting engine. The bootstrap first checks for a matching `empack` or `empack.exe` beside its JAR, then its private cache, and then the official release. It does not select empack from `PATH`, follow a latest-version pointer, or replace a global installation. Prism supplies its selected `$INST_JAVA`; server scripts use `JAVA_HOME` or PATH Java. Bootstrap UTF-8 settings apply to its own JVM, not the game's authored arguments.

Updating game content alone does not refresh these launcher files. [Installation maintenance](installations.md) covers that operation. Reimport an incompatible old launcher layout rather than mixing release schemas. empack owns Unix console input, foreground process groups, interrupt forwarding, and terminal restoration. Recheck those behaviors through the generated bootstrap when changing the engine; the pack has no separate terminal wrapper. Windows unattended checks can use `EMPACK_NO_PAUSE=1`.

## Descriptive metadata and images

Keep project identity, capabilities, authorship, and licensing consistent across the manifest, descriptors, README, and indexes. The separate Atlas repository owns its application metadata and deployment. `LICENSE` and `NOTICE` distinguish original work from third-party terms. Change the owning source and regenerate its output; a metadata change does not upgrade dependencies or update installed clients.

| Surface | Editable image source |
| --- | --- |
| Resource Patches mod-list logo | `resource-patches/pack.png` |
| Visual Patches resource-pack icon | `authoring/visual-patches/pack.png` |
| Prism modpack icon and publishing source | `templates/client/icon.png` |
| Seeded game-window icon | `overrides/client/icon.png` |
| Compat mod-list logo | The Compat repository's `src/main/resources/logo.png` |

Resource/Visual Patches may share artwork while retaining separate files. Prism can replace the seeded game-root icon at launch. The Prism icon key is `create-skyweave`; do not overwrite a generic shared launcher key. Publishing uploads are separate from the build workflow.

Visual metadata lives in `authoring/visual-patches/pack.mcmeta`. Minecraft 1.21.1 uses resource format 34; the format and description do not replace the filename-derived title in its resource-pack list. Preserve filenames unless an authorized migration updates saved pack selections. [Attribution](../../NOTICE) and the embedded notices remain required when regenerating assets.
