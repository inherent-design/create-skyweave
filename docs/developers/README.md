# Developer documentation

This index groups the maintained technical guides by responsibility. Player and server instructions remain in the [documentation home](../README.md); implementation details, audit coverage, proposals, and verification limits belong here. Dependency intent remains in `empack.yml`; `empack.lock` owns exact resolved content and digests.

Start with [contributing](contributing.md) for the source layout, tools, and checks. Use [new-content triage](content-triage.md) before adding or updating an integration, then follow its domain reference. The [project description](project-description.md) maintains the public summary; this index supplies navigation rather than compatibility acceptance.

## Build, inputs, and compatibility

- [Build from source](build.md): Prepare tools and export local snapshots.
- [Packaging reference](packaging.md): Source/output owners, identity, metadata, and bootstrap contracts.
- [Maintain an installation](installations.md): Preserve local state and update reference/candidate installations.
- [Prepare a release](releasing.md): Release-mode builds, notes, automation, and authorized publication.
- [Dependency and patch maintenance](patches.md): Coupled updates, patch ownership, checks and removal criteria.
- [Visual resource maintenance](visual-resources.md): Generated model/texture recipes, source repairs, options, and local profiles.
- [New-content triage](content-triage.md): Review mod/resource additions and changes across rendering, animation, inputs, recipes, and moving machinery.
- [Compatibility constraints](compatibility.md): Dependency interactions and supported boundaries.
- [Animation and model compatibility](animation-compatibility.md): Renderer ownership, item fitting and native comparison requirements.
- [Input ownership and controls](keybinds.md): Binding inventory, contextual interactions, overlap findings, keyboard layouts, and proposed defaults.
- [Client messages and onboarding](client-messages.md): Welcome/update/support prompts, dismissal ownership, useful warnings, and proposed defaults.
- [Complete control remap](input-remap.md): Pre-Compat defaults, filming controls, and registered/custom dispositions.
- [Pack verification](verification.md): Current delivery coverage, known recipient failures, and attributable historical checks.
- [Pack authoring](authoring.md): Journal generation, locale editing and categorized configuration audit.

## Gameplay and progression

- [Journal design and definitions](journal.md): Capabilities, reward budgets, conditions and update checks.
- [Journal integrations](journal-integrations.md): EMI/JEI, translation and Ponder findings.
- [Teams and world progress](team-world-progress.md): Initial spawn, deferred team/home policy, FTB Quests trial and dimension access.
- [Prison dimension](prison.md): Spatial generator, saved-world boundary, personal node testing, and deferred progression.
- [Progression review](progression.md): Routes, overlaps and remaining play checks.
- [Culinary integration](culinary.md): Flour/dough interoperability, milling decisions, trays, drink policy, and runtime repair boundaries.
- [Equipment evaluation](equipment.md): Equipment families, Artifacts effects/acquisition and renderer decisions.

## Worlds, structures, and building

- [Debug World](debug-world.md): Generated districts, native placement checks and safe fixture installation.
- [Skylands intake](skylands-intake.md) and [world generation](worldgen.md) cover the effect of a change, the selected preset and the previous generator.
- [Island generation reference](island-generation.md): Biome eligibility, archetypes, descriptor combinations and shaping/placement controls.
- [Terrain and structure candidates](worldgen-candidates.md): Selected projects, exclusions and integration review.
- [Building authoring](building-authoring.md): Isolated Mighty workshop, deterministic templates, owner review, and inactive village admission.
- [Structures](structures.md): Sky Villages placement, loot and delivery integration.
- [Encounters and settlement population](encounters.md): Illager, guard and biome-variant settings, spawn paths and integration limits.
- [Building weights](weights.md): Classification policy, multipart decisions and native verification.
- [Construction and markings](construction.md): Selected Offgrid placement, Chalk defaults, and integration ownership.
- [EMI catalog](emi-catalog.md) and [grouping policy](emi-grouping-policy.md): Current resource ownership, acquisition/furniture/material priorities, and qualification limits.
- [Construction and furniture](construction.md#furniture-policy) and [earlier furniture audit](refurbished-furniture-review.md)
- [Construction candidates](construction-candidates.md): Amendments, Supplementaries, and FWA feature overlap and proposed trials.

## Rendering, filming, and runtime

- [Replay Studio](../../tools/replay-studio/README.md): Separate empack filming snapshot, optimizer exclusions, and replay/world ownership.
- [Performance investigation](performance.md): Bounded startup, teardown, GC, terrain and server-work profiling.
- [World runtime](world-runtime.md): Coupled workstreams, ownership and candidate adoption.
- [Longshot interactions](longshot-interactions.md): Extended-range review, distant terrain authority, loading policy, and qualification boundaries.

## Authoring application and retained decisions

- [Optional Atlas project](atlas-extraction.md): Separate application ownership and retained research boundary.
- [Upstream findings](upstream.md): Known reports and candidates for submission.
- [Decision history](decisions.md): Accepted pack policies and supporting evidence.
