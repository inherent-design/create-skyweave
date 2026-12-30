# Pack authoring

The pack owns quest source, configuration rationale, static resources, and model recipes. Edit these sources directly and use the [intake-to-delivery procedure](contributing.md#intake-to-delivery) to prepare and verify their outputs. Atlas is an [optional separate application](atlas-extraction.md), with its own environment and research; it is not required to author or build the pack.

The [Debug World guide](debug-world.md) owns curated native displays, profile configuration, regeneration and guarded installation. It is separate from Atlas world-generation surveys and the playable server world.

The [shader lab](../../tools/shader-lab/README.md) owns BSL/Colorwheel, Complementary/Euphoria and Photon shader generation, including texture-based Create window material changes. Its builder produces review ZIPs using the same Java engine as recipients. Published pack exports carry original inputs and managed recipes; clients assemble the complete shader choices before Iris opens them. Do not ship the lab’s merged review ZIPs as ordinary authored overrides.

## Furniture restriction sources

`authoring/content-retirements.json` controls the construction cuts. The compiler checks provider artifacts and emits recipe and advancement overrides plus `retired_construction_items` and `retired_construction_blocks` tags. The Compat Deco and DnD adapter enforces those tags independently of furniture providers.

## Conditional resource packs

`authoring/resource-bundles.json` registers optional packs inside the Resource Patches JAR. Their canonical files live under `resource-patches/packs/<id>/`; they are isolated from the JAR's always-active root `data` and `assets`. Each record declares its resource side, owning Compat switch, and qualified content digest. The Resource Patches builder validates the complete registry and emits the shared JAR; use that producer for future conditional recipes, tags, or supporting assets instead of starting an independent archive script.

Adding a registry entry packages its files; it does not invent a native feature or register another pack automatically. Reuse the corresponding Compat admission/registration owner, preserve its supported providers and Off path, and qualify the effective repository side and resource priority. The digest describes all relative filenames and their content, so additions, omissions, and changed bytes require deliberate readmission.

The Parachutist equipment, Red Bull, and assembly-icon packs use this owner. Compat consumes their qualified directories inside Resource Patches, preserving the existing pack IDs and priority. Equipment and Red Bull enter server data only with their respective switches; icons enter client resources only with the equipment switch. A present but mismatched bundled pack is refused rather than silently replaced by an older external file. Changes to the qualified data require matching Compat admission.

Use the [Resource Patches manifest](../../resource-patches/META-INF/neoforge.mods.toml) for the required Compat range and [the lock](../../empack.lock) for the selected artifact. This branch requires at least `0.59.1-worldgen-intake.2`. If a bundle changes, update the admitted digest and review the dependency floor together. The pack no longer exports the three external ZIPs or their managed bindings. Keep one canonical bundled source. The registry currently selects no compatibility exports.

### Island ore rules

Start with [Skylands intake](skylands-intake.md) and [the current preset](worldgen.md#island-ore-placement). Edit the [server bundle](../../resource-patches/packs/island-ores/data/create_skyweave/skyweave/) and update its [registry entry](../../authoring/resource-bundles.json). Compat verifies the bundled tree before exposing it. Skyweave then reads the effective data, including higher-priority replacements. No extra ZIP is needed.

The bundled policy lives under `data/create_skyweave/skyweave/ore_policy` and uses schema 1. `REVIEWED` applies explicit rules alongside known roots. `AUTOMATIC` also considers ordinary unlisted underground ores with recognized placement chains, stone predicates and ore outputs. An absent optional provider can leave a rule inactive. Inspect provider switches before diagnosing a missing attachment.

Each file in `ore_rules` names one placed feature and family. A higher pack can replace the same path as a unit. Two paths targeting the same feature conflict. Keep mod-specific rules optional where the provider is optional.

Check the effective ore folders across all selected namespaces. The current reader expects one policy in total. Adding another under a new namespace still conflicts. Isolate a separate set in a development profile, or override an existing file at its original key.

| Action | Profile | Result in the regional program |
| --- | --- | --- |
| `ADAPT` | Named entry in `ore_profiles` | Apply its geological band, cover and bounded search. Admitted veins use zero air-exposure discard. |
| `LEGACY` | Empty string | Use the reference band for a recognized root. Preserve native enablement and the same zero-discard policy for the admitted vein. |
| `NATIVE` | Empty string | Leave the root on its native placement path and keep its own exposure behavior. |

Profile schema 2 controls expansion, cover, thickness and alternatives. The deep profile keeps the lower anchor, permits expansion up to 16 blocks, requires 64 blocks of thickness and adds no cover on either face. Its three alternatives stay inside the source chunk. A rejected alternative does not earn another draw.

Rule schema 1 keeps the upstream count. Schema 2 requires an `ADAPT` root with a positive fixed `expectedCount` and higher `attempts` up to 256. Count drift or a changed placement chain needs review. The [bundle test](../../tests/test_island_ores.py) records the four tuned counts. Check the actual attached roots, zinc filter, extra badlands gold, exposed hosts and positions on reopen. Restore matching rules for previously admitted saves. Never edit a save marker to bypass a mismatch.

## Compat-owned registered content

The DnD/Deco catwalk bridge is an explicit content-ownership exception to pack-level static patch authoring. Its required new block/state/model/recipe definitions ship with Compat, alongside the native Deco/DnD/Create admission and saved-content contract. It does not need a second content artifact or a provider-free clone. Reference the providers' native geometry/artwork and reuse native authoring facilities; do not move its necessary definitions into an independently required pack export.

The pack still owns its existing six-material appearance aliases, curation/retirement inventory, and material-based EMI policy through the current producers. Keep the artifact pin, required content cohort, conditional retirement, and catalog entries aligned when updating the bridge.

## Quest source

FTB Quests is the sole authoring target. The [quest design reference](journal.md) owns capability progression, completion evidence and reward budgets. An optional editor must use the same compiler-owned sources and stable IDs; there is no separate quest database. Questlog runtime definitions and language resources remain frozen during the trial.

| Path | Content |
| --- | --- |
| `authoring/quests/book.json` | Native book defaults and chapter groups |
| `authoring/quests/chapters/*.json` | Chapter properties, quest positions/dependencies, tasks and rewards |
| `authoring/quests/locales/<locale>.json` | Localized object text and shared paragraphs |
| `overrides/common/config/ftbquests/quests/` | Generated native SNBT and ownership manifest |
| `empack.bindings.yml` | Exact managed policies for generated native files |

Schema 1 uses stable positive signed-long, uppercase 16-digit hexadecimal IDs for chapter groups, chapters, quests, tasks and rewards. IDs 0 and 1 belong to native default-group/file objects and cannot be authored. Source filenames and readable quest keys are separate from native IDs. Keep IDs when changing titles, positions or chapter membership; deleting/reusing an ID can reinterpret saved progress. Dependencies refer to quest IDs. Chapter groups organize the book, not recipe gates.

English owns the complete `objects` set. Each object has a title; quests can add `quest_subtitle` and `quest_desc`, and chapters can add `chapter_subtitle`. Description arrays contain literal paragraphs or `{ "shared": "key" }` references. Locale `shared` maps own the referenced text. Sparse additional locales inherit missing fields from English; arrays replace whole arrays and explicit empty optional fields remain empty. Resolve shared paragraphs in the selected locale. Unknown objects, missing references and invalid native fields fail compilation.

The supported native contract includes inventory item/list/tag tasks, advancement and criterion tasks, block interactions and explicit manual acknowledgements. Rewards support items, experience points and levels with native claim scope and collection settings. Additional supported native properties remain available as JSON; unsupported fields fail rather than being silently discarded. See `scripts/quests.py` for the exact version-pinned allowlists. Runtime team/player progress is never authored source.

## Save, generate and build

The separate Atlas editor’s Save validates the coordinated source set in staging before replacing changed files. Ordinary replacement failures roll back; the batch is not crash-atomic. Stale revisions reject the write and keep browser drafts. Generation uses saved source, rechecks source/tool/output revisions and commits native SNBT, translations, ownership manifest and binding policies together. Neither action installs files or changes Minecraft worlds.

From the pack root:

```sh
python3 scripts/generate-quests.py --preview
python3 scripts/generate-quests.py
python3 scripts/generate-quests.py --check
python3 scripts/audit-changes.py
python3 -m unittest discover -s tests -v
python3 scripts/build-resource-patches.py
```

Generated SNBT and the manifest remain in Git for review. The compiler follows the pinned native writer's defaults and omissions; verify save/reopen stability when updating FTB. It refuses edited, missing or unowned native files instead of importing unknown SNBT or overwriting in-game edits. Reapply intentional changes to `authoring/quests` or explicitly restore the previously generated bytes after review. The manifest authorizes removal only of previously owned outputs. Foreign binding policies and comments are retained.

Run `empack sync --materialize` after changing file policies. Build and instance installation are separate operations. Generated FTB locale files are native SNBT; they do not require the resource JAR. The resource JAR still packages maintained resources and frozen Questlog translations. A successful build does not prove native task triggers, team claims, language switching or playable progression.

## Glass support resources

## Configuration register

The [world-runtime owner matrix](world-runtime.md#configuration-and-resource-owners) identifies coupled native/Compat/resource defaults and their application timing. Add tuning rationale and installation bindings through the existing owners; do not create parallel native settings or distribute fixture worker/profiling overrides.

`authoring/changes/*.json` owns configuration rationale, grouped by client, shaders, worldgen, structures, recipes, drops, journal and gameplay. Schema 2 records contain an exact `paths` list, `review`, `reason`, `reference` and an optional descriptive `family`. Files sharing the same decision share one record; each path has one rationale owner. The register neither applies settings nor stores installation-policy copies, file hashes or historical baseline revisions. Git owns authored-file history. `inherited` means individual settings still need review; `reviewed` describes the stated decision's scope, not complete file or gameplay qualification.

The checker rejects duplicate JSON keys or file records in the register, repeated client-option keys, and common/side override files that target the same installation path. Put a shared file in `overrides/common`, or put distinct client/server versions in their respective layers; do not rely on a common file being shadowed. Client and server counterparts may share a destination because they are installed separately.

`python3 scripts/audit-changes.py` checks rationale coverage, missing sources, and the installation policies in `empack.bindings.yml`. It covers client, common, and server settings, shader settings, client options, maintained recipes, tags, drops, host templates, and the inputs for villages and Prison. Quest files have their own content and generation checks.

Record village decisions against `authoring/villages.json` and [Prison decisions](prison.md#personal-supplies) against the corresponding `authoring/prison-*.json` inputs. The dimension type is also an input because the generator sets the height and keeps the other settings from that file. The audit identifies generated files by their exact paths. Check the generated contents separately.

```sh
python3 scripts/generate-villages.py --check
python3 scripts/prison_spatial.py --check
```

The checker is read-only. Ordinary config edits need no digest updates; review their Git diff and maintain the rationale when the decision changes. `--validate` checks only the rationale source structure for staged editor saves. Exact archive digests, patch preconditions, native-edit protection, artwork approvals and runtime provenance still belong to their owning tools: Git cannot establish downloaded bytes, a playing installation's state or an editor's unchanged inputs. Dependency selection, live-instance settings, worlds, LOD caches and private seeds remain outside this register.

## Installation file policies

The [shared ownership policy](../../AGENTS.md#installation-file-ownership) is managed-first. Pack-owned gameplay rules, compatibility rules, generation tuning, compiled quests, shader recipes and resource artifacts should follow pack updates. Declare seed exceptions for player preferences, operator/host settings, credentials, installation identifiers and genuinely native-owned mutable files. Keep caches, logs and installation-generated runtime state out of distributions.

empack defaults files under `config/` to seed. Every distributed configuration therefore has an explicit policy in `empack.bindings.yml`, the sole policy owner. The register can describe an ownership `family` and the reason for an exception; the audit derives the effective policy from the bindings and rejects missing declarations. Quest generation owns exact managed FTB paths and preserves unrelated policies. Resource/data artifacts and authored shader recipes remain managed.

| Register family | Policy | Ownership and update procedure |
| --- | --- | --- |
| `pack-rules` | Managed | Gameplay, generation, compatibility and authored definitions follow pack updates. Preserve local changes through explicit reconciliation; a control in a config UI does not change ownership. |
| `shader-recipes` | Managed | Authored build recipes are separate from generated shaders, build receipts, shader selection and shader preferences. |
| `client-preferences` | Seed | Local UI, input, inventory, map and rendering preferences belong to the player. Compare changed defaults on dependency updates; do not force a user's choice back to the pack default. SSRD's common file also contains its saved client distance, so it remains a seed until upstream offers supported separation. |
| `host-settings` | Seed | BlueMap listener/map settings, the Analog Audio file server, loader window/thread options, C2ME host tuning, DH installation identity and Powergrid's host-selected solver remain local. Reconcile intentional default changes explicitly. Never copy generated IDs or machine-selected values back into authored defaults. |
| `mixed-preferences` | Seed | YiGD combines gameplay policy with client grave-rendering preferences. Retain both until a supported split exists; compare pack gameplay changes manually rather than discarding player presentation choices. |
| `consent` | Seed | Crash-report consent remains the installation owner's decision. |

Inspect actual readers, UI saves and startup/runtime writers. A file being JSON or TOML, having an editor, or receiving regenerated comments does not by itself settle ownership. empack compares bytes: harmless native normalization can still cause a managed-file conflict. Qualify save/reopen and repeated launcher preparation before converting a path. Do not solve conflicts by weakening checks, discarding player choices or making all configs seeds. For mixed ownership, prefer existing supported separation; otherwise document a justified exception and its update procedure.

Use the actual native parser when validating configuration syntax. The original AnalogLib 0.1.0 reader review found a client file with a `.toml` suffix that uses LampLib's line-based category parser and bare enum names; strict TOML rejection alone does not establish a broken native config. Lithostitched's `.json` file contains native-supported comments. Preserve these native formats and validate them with their owning readers.

Managed native TOML inputs use the pinned reader/writer's canonical representation. Preserve native comment bytes during formatting cleanup: a writer can restore trimmed whitespace and cause a managed-file conflict without changing a value. Requalify both first-load normalization and subsequent no-value-change saves when a dependency changes. Cable Facades' version-1 migration merges its former `added_blocks` into `blocks`; compare the resulting union rather than only the version number. ADQ 1.1.1 leaves the authored custom templates unchanged on load/reload; its world quest state is separate. Check its special legacy-template rewrite conditions on updates. Powergrid 0.6.2 can change `NATIVE` to `JAVA` when the native solver is unsupported; that is a meaningful host fallback, not a formatting normalization.

Better Villages' managed properties require Compat's optional unchanged-write adaptation; verify that the selected Compat artifact includes it before publishing. Real setting changes still use Library Ferret's native writer. The all-null Jade sort-order list and comment-only ModernFix mixin list are also native-generated files rather than authored defaults.

Managed installation reports modified-file conflicts rather than silently replacing user edits. Existing seed-to-managed transitions also require an explicit decision; a changed binding alone does not safely adopt previously user-owned files. Compare old defaults, new content and local edits, then use the installed empack version's supported reconciliation options. Preserve meaningful feature opt-outs and unrelated settings. Test unchanged and edited seeds, managed edits and repeated preparation.

Inspect each ownership conflict before resolving it. Use `instance install` or `instance ensure` with `--replace config/path` only to adopt the reviewed release bytes or remove a conflicting file no longer included, `--preserve config/path` to keep a deliberate local deviation, or `--merge config/path=/path/to/reviewed-file` to retain local choices while incorporating selected defaults. These options are relative to the release's game content root. Re-run preparation to confirm the decision is stable. Removing an authored seed from a release preserves its local copy; it does not authorize deleting native-generated preferences or user data.

A deliberate local refresh is separate from installation. With the instance stopped, compare files against a verified snapshot and apply approved defaults. Preserve installation-specific DH `serverId`, BlueMap credentials and host JVM settings. World-generation changes retain generation-identity protections; changing ownership never authorizes a world migration, reset or silent reinterpretation of terrain. Player preferences copied into authoring remain defaults when their files are explicitly seed-owned.

## Update reconciliation

1. Run the audit before an update and retain the Git revision being compared.
2. Compare changed mod defaults and schemas with the authored config. Source equality alone cannot establish that an upgraded mod still recognizes a setting.
3. Edit the smallest relevant file. For a recipe, edit its maintained resource; for a quest, edit mechanics or locale source rather than generated JSON.
4. Update the owning rationale when the decision changes, using a shared path group where appropriate. Edit installation policy only in empack bindings. Keep unrelated inherited keys distinguishable from deliberate tuning.
5. Generate, run checks and inspect the resulting exports. Test affected behavior in an isolated instance when source checks cannot establish it.
6. Commit the source, generated quest files and rationale together. Schedule installation separately, preserving worlds and player progress.

This provides repeatable quest output and traceable config decisions. General config generation, automatic upstream merges and an in-browser diff editor remain outside the current implementation.
