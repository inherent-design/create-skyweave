# Contribute to Create: Skyweave

Work from the repository root and read [AGENTS.md](../../AGENTS.md) for source ownership, naming, installation policy, and working conventions. Use a task checkout beside `main` when parallel work needs one. Preserve unrelated changes and coordinate shared-source writers.

## Prepare and choose a source

Follow [build setup](build.md#prepare-the-tools) for Java, Python, PyYAML, and the selected empack engine. Atlas is an [optional separate project](atlas-extraction.md); pack builds do not require its checkout or Node environment.

| Change | Source and contract |
| --- | --- |
| Dependency or compatibility update | `empack.yml`, `empack.lock`, and [patch maintenance](patches.md) |
| Installation file policy | `empack.bindings.yml` and [authoring](authoring.md#installation-file-policies) |
| Gameplay configuration | `overrides/`, [configuration authoring](authoring.md), and the owning domain guide |
| Quest content and translations | `authoring/quests/` and [journal authoring](journal.md) |
| Resource or model repairs | `resource-patches/`, `authoring/visual-patches.json`, and [visual resources](visual-resources.md) |
| Optional authoring application | Separate Atlas repository; see the [project boundary](atlas-extraction.md) |

Use the owning generator to refresh derived content. Retain third-party attribution and license terms. Adding a provider, changing a lock, or building an archive does not establish gameplay compatibility.

## Intake to delivery

1. Inspect the native selection and affected behavior. Run `empack manifest explain <dependency> --json` and `python3 scripts/inspect-patches.py --dependency <patch-input>`; the latter reads existing inputs and references without acquisition or writes. Use [content triage](content-triage.md) for newly introduced content.
2. Choose the editable source from the [patch map](patches.md#patch-source-and-delivery-map). Keep acquisition in Empack, direct static resources in `resource-patches/`, and higher-level recipes only where they perform real composition. Use `inspect-patches.py --output <path>` when a village or quest file may be generated.
3. Record keep/adapt/drop for affected patches in their existing rationale. Preserve upstream notices, meaningful transformation preconditions, provider sides, and saved identities; a newer artifact or successful download is not behavioral clearance.
4. Acquire the reviewed native inputs when needed, then run `python3 scripts/build-pack.py --prepare-only`. It regenerates the declared outputs and may acquire exact donor inputs. Review the Git diff, including intended removals; a late failure can leave earlier steps prepared.
5. Run the affected tests and `python3 scripts/build-pack.py --check-prepared`. Verification does not replace generated outputs, but can acquire a missing pinned input. Native changes require their affected functional checks; do not repeat unrelated whole-pack matrices.
6. Build through the [same wrapper](build.md), inspect export identities and client/server placement, and update current guidance. Commit the coherent source and generated changes. [Release preparation](releasing.md), installation, and any saved-world migration retain their own selected boundaries.

Exact-byte policy/profile bundles and source-specific archive repairs are [reviewed exceptions](patches.md#retained-delivery-exceptions), not additional user-facing patch systems. The same preparation implementation serves local builds and CI; there is no separate seven-command CI recipe to maintain.

## Trace a change to the installed pack

A dependency update can leave an unchanged patch incompatible with the pack. Compare the selection in `empack.yml` and `empack.lock` with the mod version and the intervals in [Resource Patches metadata](../../resource-patches/META-INF/neoforge.mods.toml). Check both endpoints. An exclusive upper bound rejects a release exactly on that boundary.

Follow a changed file through its [installation policy](authoring.md#installation-file-policies) to the affected client or server export. Which value does a new installation receive? Which local value survives an update? Check the answer before describing a new default to players or giving replacement instructions to server operators.

For a release, follow the README through installation, first launch, and recovery. Compare the candidate exports with those instructions and identify any step verified only from source. Keep pack-specific fixes here and report upstream mismatches with the version and behavior that exposed them.

## Check the change

Run the checks relevant to the edited owner. The [verification index](verification.md) records their coverage and limits; [release preparation](releasing.md) owns distribution gates.

- For pack scripts and resources, run `.venv/bin/python -m unittest discover -s tests -v` after preparing the Python environment. Run the owning builder/check for changed generated content.
- For authored configs and quests, run the documented [authoring checks](authoring.md). Preserve local file policies, stable IDs, and saved-world identity.
- For Markdown, install the repository-local tooling with `pnpm install --frozen-lockfile`, then run from the repository root: `pnpm exec prettier --prose-wrap never --write <files>`, then repeat with `--check`. Check moved links, anchors, script paths, and navigation.
- For Atlas application changes, follow its [verification guide](atlas-extraction.md); prose edits do not need game-world scans.

Use isolated, authorized fixtures for native tests. Keep startup, an inspected source path, an actual gameplay result, and visual verification distinct. Source builds do not authorize installing into a personal client, stopping a server, replacing a world, or publishing.

## Documentation and interface changes

Start from the reader's task and the actual source revision. Keep a compact coverage map of docs, descriptive metadata, controls, scripts, and workflows affected by the change. Rewrite, assess against source and the ordinary journey, then revise each changed document before moving on; keep a reasoned no-change result where existing material works.

Complete one useful path before introducing advanced alternatives: install and launch for players, edit and validate for authors, or build and publish for maintainers. Use navigation to connect detailed references rather than repeating whole contracts. Retain distinct decisions, verification, migration limits, and historical failures; repeated subject matter alone does not make evidence redundant.

Trace important interface claims from their producer through the displayed result. Missing comparison data is not a successful unchanged check, saving a file is not applying it in-game, and cancellation does not establish rollback. Preserve drafts, stable IDs, structured fields, partial effects, and a useful recovery path while changing labels or layout. Use the existing browser fixtures for changed interactions and check narrow layouts where copy affects reflow.

Assess a journey as source-informed reconstruction unless someone actually performed it without that knowledge. State the commands and inputs exercised, separate source inspection from browser or game execution, and preserve original failures when a correction is tested. [Pack verification](verification.md) and [Atlas verification](atlas-extraction.md) retain those results; a passing link or formatting check alone does not establish correct examples or usability.

## Submit work

Use Conventional Commits and the proportional body convention in [AGENTS.md](../../AGENTS.md#writing-and-commits). Describe concrete behavior, changed defaults, validation, and remaining limits. Keep reusable procedures and implemented contracts in the repository; retain private task transcripts and captures in the selected task store.

Do not commit credentials, personal worlds, downloaded JARs, or decompiled sources. Publication requires selection of a coherent, checked release and its own authorization; use [release preparation](releasing.md).
