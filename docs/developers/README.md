# Developer documentation

This index groups the maintained technical guides by responsibility. Player and server instructions remain in the [documentation home](../README.md); implementation details, audit coverage, proposals, and verification limits belong here. Dependency intent remains in `empack.yml`; `empack.lock` owns exact resolved content and digests.

Read [contributing](contributing.md) for setup, source ownership, checks, and submission conventions. [Project description](project-description.md) owns the short repository summary. Choose the task below. Start with [new-content triage](content-triage.md) when changing an integration; use the owning reference and its evidence rather than treating an index entry as qualification.

## Build, inputs, and compatibility

| Guide | Responsibility |
| --- | --- |
| [Build from source](build.md) | Prepare tools and export local snapshots |
| [Packaging reference](packaging.md) | Source/output owners, identity, metadata, and bootstrap contracts |
| [Maintain an installation](installations.md) | Preserve local state and update reference/candidate installations |
| [Prepare a release](releasing.md) | Release-mode builds, notes, automation, and authorized publication |
| [Dependency and patch maintenance](patches.md) | Coupled updates, patch ownership, checks and removal criteria |
| [Visual resource maintenance](visual-resources.md) | Generated model/texture recipes, source repairs, options, and local profiles |
| [New-content triage](content-triage.md) | Review mod/resource additions and changes across rendering, animation, inputs, recipes, and moving machinery |
| [Compatibility constraints](compatibility.md) | Dependency interactions and supported boundaries |
| [Animation and model compatibility](animation-compatibility.md) | Renderer ownership, item fitting and native comparison requirements |
| [Input ownership and controls](keybinds.md) | Binding inventory, contextual interactions, overlap findings, keyboard layouts, and proposed defaults |
| [Client messages and onboarding](client-messages.md) | Welcome/update/support prompts, dismissal ownership, useful warnings, and proposed defaults |
| [Complete control remap](input-remap.md) | Pre-Compat defaults, filming controls, and registered/custom dispositions |
| [Pack verification](verification.md) | Artifact checks, evidence ownership and coverage limits |
| [Pack authoring](authoring.md) | Journal generation, locale editing and categorized configuration audit |

## Gameplay and progression

| Guide | Responsibility |
| --- | --- |
| [Journal design and definitions](journal.md) | Capabilities, reward budgets, conditions and update checks |
| [Journal integrations](journal-integrations.md) | EMI/JEI, translation and Ponder findings |
| [Teams and world progress](team-world-progress.md) | Initial spawn, deferred team/home policy, FTB Quests trial and dimension access |
| [Prison dimension](prison.md) | Planned protected liminal dimension and island-linked travel |
| [Progression review](progression.md) | Routes, overlaps and remaining play checks |
| [Culinary integration](culinary.md) | Flour/dough interoperability, milling decisions, trays, drink policy, and runtime repair boundaries |
| [Equipment evaluation](equipment.md) | Equipment families, Artifacts effects/acquisition and renderer decisions |

## Worlds, structures, and building

| Guide | Responsibility |
| --- | --- |
| [Debug World](debug-world.md) | Generated districts, native placement checks and safe fixture installation |
| [World generation](worldgen.md) | Spacing policy and biome compatibility |
| [Island generation reference](island-generation.md) | Biome eligibility, archetypes, descriptor combinations and shaping/placement controls |
| [Terrain and structure candidates](worldgen-candidates.md) | Selected projects, exclusions and integration review |
| [Building authoring](building-authoring.md) | Isolated Mighty workshop, deterministic templates, owner review, and inactive village admission |
| [Structures](structures.md) | Sky Villages placement, loot and delivery integration |
| [Encounters and settlement population](encounters.md) | Illager, guard and biome-variant settings, spawn paths and integration limits |
| [Building weights](weights.md) | Classification policy, multipart decisions and native verification |
| [Construction and markings](construction.md) | Selected Offgrid placement, Chalk defaults, and integration ownership |
| [Refurbished Furniture review](refurbished-furniture-review.md) | Pending keep/adapt/drop proposals for decorative overlap, power, mail, processing, and storage costs |
| [Construction candidates](construction-candidates.md) | Amendments, Supplementaries, and FWA feature overlap and proposed trials |

## Rendering, filming, and runtime

| Guide | Responsibility |
| --- | --- |
| [Replay Studio](../../tools/replay-studio/README.md) | Separate empack filming snapshot, optimizer exclusions, and replay/world ownership |
| [Performance investigation](performance.md) | Bounded startup, teardown, GC, terrain and server-work profiling |
| [World runtime](world-runtime.md) | Coupled workstreams, ownership and candidate adoption |
| [Longshot interactions](longshot-interactions.md) | Extended-range review, distant terrain authority, loading policy, and qualification boundaries |

## Authoring application and retained decisions

| Guide | Responsibility |
| --- | --- |
| [Web map and authoring](web/README.md) | App setup, editor controls, data pipeline and verification |
| [Upstream findings](upstream.md) | Known reports and candidates for submission |
| [Decision history](decisions.md) | Accepted pack policies and supporting evidence |
