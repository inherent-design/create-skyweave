# Create: Skyweave Atlas

Use **Create: Skyweave** for the modpack and **Create: Skyweave Atlas** for this application. Follow the parent [naming and artifact identity policy](../AGENTS.md#naming-and-artifact-identity), including **Skyweave: Compatibility Patches**, **Skyweave: Resource Patches**, and **Skyweave: Visual Patches**. Keep display labels separate from provider/source keys and provenance IDs; regenerate projections through their owners when an authorized identity changes.

Maintain the internal Create: Skyweave progression map. Start with `../docs/developers/web/README.md` and read only the setup, data or verification sections needed for the task.

## Boundaries

- Authored YAML owns interpretation and scenarios; runtime exports own observed registered content. Generated projections are rebuildable, not editable authority.
- Keep assumptions, source inspection and runtime verification distinct. Potential reachability does not establish resource budgets or playability.
- Keep Minecraft instances and worlds read-only during routine app work. Publishing, applying recipe patches and syncing instances require task authorization.
- Keep extracted assets, third-party binaries, private paths, worlds and logs out of version control. The exporter stays in the disposable audit server.
- Preserve unrelated workspace changes. Do not treat the current uncommitted tree as disposable bootstrap output.

## Architecture and authoring

Keep Astro pages and shared layouts; use React islands for interactive workbenches and React Flow views. Reuse components, recipe adapters and semantic style tokens before adding variants. Keep item slots fixed in proportion, labels outside them, and input/output layouts usable at narrow widths. Graph views need usable detail, navigation and a minimap without mounting every recipe editor at once.

Run authoring through named, allowlisted jobs with bounded inputs, output and concurrency. Do not add arbitrary shell/Python execution or filesystem access. Keep source editing, generation, snapshot refresh and instance sync distinct. Use the existing workspace service, WebSocket client and revision-aware jobs; do not introduce parallel polling or another source/publication authority.

Quest mechanics, locale prose and shared explanatory text have separate owners. FTB Quests capability/dependency authoring owns the editor and generation pipeline. Keep frozen Questlog runtime definitions during the trial, without a second editor. Preserve readable text, stable IDs, reward scope and real completion evidence. Do not treat Questlog's column arrangement as a universal quest schema. Follow the pack's quest design and authoring guides for current capability boundaries.

Show source, uncertainty and missing coverage where they help decisions. Recipe diagrams represent exported data, not simulated game GUIs; do not imply that a placeholder output proves dynamic crafting behavior. Keep controls and prose direct, without introductory marketing sections.

## Interface design

Improve one interaction at a time. Use working previews and user discussion to approve substantial visual changes; references inform decisions, not approval. Balance content and whitespace before adding containers, decoration or copy.

Reuse shared UI across Astro, React and DOM consumers. Express spacing, alignment, typography and action states through semantic roles and composition. Derive values where meaning permits; equal values alone do not justify merging distinct roles. Recheck other consumers when extracting components, and remove superseded styles. Destructive actions must remain distinguishable beyond color alone.

Icons must earn their space through recognition, orientation or interaction. Prefer Material Symbols for interface icons, with consistent outlined/filled variants for meaningful distinctions. Evaluate exceptions deliberately; do not mix families casually or decorate every label. Share sizing and treatment through components/tokens, retain accessible action names, and keep game imagery separate.

Keep drafts, saved files, generated output and displayed snapshots distinguishable. Preserve edits on errors or stale-source conflicts. Place actionable feedback near its owner; transient notifications must not be the only record of failures or jobs. Use the game's versioned locale catalogue for language choices, readable text in editors, and shared keyed messages rather than duplicated prose.

## Verification

Run `pnpm verify` for application changes and `pnpm test:python` for Python changes. Use browser tests for interaction changes. Runtime exporter or adapter changes need relevant snapshot checks; a static build does not validate game behavior. Record commands, tested source or artifact identifiers, and limitations in `../docs/developers/web/verification.md`. Do not rerun expensive world scans for prose edits.

## Documentation

Write for the task and reader, following the parent writing guidance. Web guides live in `../docs/developers/web/`; pack schemas and release procedures remain in the parent development guides. README introduces the workspace; setup explains prerequisites and commands; usage describes controls; data and workspace define their contracts; verification retains tested inputs and limits. Avoid competing full explanations while allowing useful connective references. Preserve distinct decision, contract, and verification provenance rather than removing it because subjects overlap.

Check consequential copy against the real producer and renderer. Missing comparison data is unavailable evidence, not an unchanged result; saving source, generating outputs, and updating an installation are separate effects. Preserve drafts, revisions, partial writes, stable machine fields, and actionable failures while revising presentation. Use the existing browser tests for changed interactions and the owning generators for generated content.
