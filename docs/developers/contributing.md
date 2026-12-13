# Contribute to Create: Skyweave

Work from the repository root and read [AGENTS.md](../../AGENTS.md) for source ownership, naming, installation policy, and working conventions. Use a task checkout beside `main` when parallel work needs one. Preserve unrelated changes and coordinate shared-source writers.

## Prepare and choose a source

Follow [build setup](build.md#prepare-the-tools) for Java, Python, PyYAML, and the selected empack engine. The [Atlas](web/setup.md) has its own Node/pnpm environment.

| Change | Source and contract |
| --- | --- |
| Dependency or compatibility update | `empack.yml`, `empack.lock`, and [patch maintenance](patches.md) |
| Installation file policy | `empack.bindings.yml` and [authoring](authoring.md#installation-file-policies) |
| Gameplay configuration | `overrides/`, [configuration authoring](authoring.md), and the owning domain guide |
| Quest content and translations | `authoring/quests/` and [journal authoring](journal.md) |
| Resource or model repairs | `resource-patches/`, `authoring/visual-patches.json`, and [visual resources](visual-resources.md) |
| Authoring application | `web/` and the [Atlas development guide](web/README.md) |

Use the owning generator to refresh derived content. Retain third-party attribution and license terms. Adding a provider, changing a lock, or building an archive does not establish gameplay compatibility.

## Check the change

Run the checks relevant to the edited owner. The [verification index](verification.md) records their coverage and limits; [release preparation](releasing.md) owns distribution gates.

- For pack scripts and resources, run `.venv/bin/python -m unittest discover -s tests -v` after preparing the Python environment. Run the owning builder/check for changed generated content.
- For authored configs and quests, run the documented [authoring checks](authoring.md). Preserve local file policies, stable IDs, and saved-world identity.
- For Markdown, run the existing formatter from `web/`: `pnpm exec prettier --prose-wrap never --write <files>`, then repeat with `--check`. Check moved links, anchors, script paths, and navigation.
- For Atlas application changes, follow its [verification guide](web/verification.md); prose edits do not need game-world scans.

Use isolated, authorized fixtures for native tests. Keep startup, an inspected source path, an actual gameplay result, and visual verification distinct. Source builds do not authorize installing into a personal client, stopping a server, replacing a world, or publishing.

## Documentation and interface changes

Start from the reader's task and the actual source revision. Keep a compact coverage map of docs, descriptive metadata, controls, scripts, and workflows affected by the change. Rewrite, assess against source and the ordinary journey, then revise each changed document before moving on; keep a reasoned no-change result where existing material works.

Complete one useful path before introducing advanced alternatives: install and launch for players, edit and validate for authors, or build and publish for maintainers. Use navigation to connect detailed references rather than repeating whole contracts. Retain distinct decisions, verification, migration limits, and historical failures; repeated subject matter alone does not make evidence redundant.

Trace important interface claims from their producer through the displayed result. Missing comparison data is not a successful unchanged check, saving a file is not applying it in-game, and cancellation does not establish rollback. Preserve drafts, stable IDs, structured fields, partial effects, and a useful recovery path while changing labels or layout. Use the existing browser fixtures for changed interactions and check narrow layouts where copy affects reflow.

Assess a journey as source-informed reconstruction unless someone actually performed it without that knowledge. State the commands and inputs exercised, separate source inspection from browser or game execution, and preserve original failures when a correction is tested. [Pack verification](verification.md) and [Atlas verification](web/verification.md) retain those results; a passing link or formatting check alone does not establish correct examples or usability.

## Submit work

Use Conventional Commits and the proportional body convention in [AGENTS.md](../../AGENTS.md#writing-and-commits). Describe concrete behavior, changed defaults, validation, and remaining limits. Keep reusable procedures and implemented contracts in the repository; retain private task transcripts and captures in the selected task store.

Do not commit credentials, personal worlds, downloaded JARs, or decompiled sources. Publication requires selection of a coherent, checked release and its own authorization; use [release preparation](releasing.md).
