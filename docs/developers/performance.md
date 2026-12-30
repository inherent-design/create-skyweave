# Performance investigation

Use a fixed question, a small repeatable workload and a bounded recording. Start with the shipped pack and existing harnesses. Do not add a monitoring stack or tune several JVM flags before identifying what consumes time. These procedures cover startup, disconnect/teardown, GC, terrain generation and other server-side calculations, including contention with client rendering and background work. GPU timings need their own measurement; JVM samples cannot establish them.

## Scope and baseline

Use the installation or existing fixture selected for the investigation. Use the original DEV installations for authorized playtests; create another user-facing instance only when isolation is requested. Coordinate client restarts and temporary settings before interrupting play.

Do not pause or reconfigure a playing server, attach expensive diagnostics, stop its pregen, clear its caches or reproduce a watchdog failure without authorization. An already-started pregen stays unpolled unless the task requests status or a failure requires investigation. An owned fixture may use a finite isolated DH workload to measure contention.

Record the exact pack/Compat revisions, artifact/configuration hashes, Minecraft/loader and JDK build, collector, effective heap bounds, OS/architecture, CPU quota/core count, available memory, worker limits and active background jobs. Java 21 is the supported baseline; a production JVM on another release is a different environment, not proof of a Java bug. Reproduce on the observed JVM before comparing versions independently. Redact accounts, tokens, addresses and unrelated command-line arguments from shared evidence.

Do not equate process memory with Java heap. Also track RSS, host memory pressure/swap, thread counts and direct/native allocations where relevant. Do not add heap, native, mapped-cache and RSS values as if they were disjoint categories. Thread stacks, LOD/native buffers and operating-system file cache can matter even when heap occupancy is modest.

Name each platform's memory metric. On macOS, retain the accounted physical footprint alongside RSS and compression/swap deltas: a process can have substantial charged memory while little is currently resident. A large existing swap total alone does not prove that the measured phase is actively swapping. Record effective shader enablement and concurrent server activity, rather than assuming a selected shader-pack filename or a low server RSS describes the workload.

Separate fresh generated data, saved/reopened data, JIT warmup and operating-system cache warmth. State which condition was tested. Do not purge host caches just to label a run cold. Perform one bounded diagnostic run; use three comparable repetitions for a claimed improvement and retain individual results rather than only the best. Change one cause at a time.

## Distant island visibility and throughput

Players need to see distant islands before reaching them. Keep the 256-chunk radius and two-block maximum horizontal detail. The [Skylands playtest](../graphics.md#distant-horizons-defaults) starts with distant previews and keeps processing work during fast travel. Two DH workers run at 50% duty time. This setting limits worker activity. Measure frame times, memory pressure, and missing terrain separately. Repeat the same route with the real-chunk fallback when isolating a regression.

Compare foreground frame/tick tails and allocation stalls alongside time to first coherent horizon, completion distance, island detection, top/underside silhouette, water boundaries, and saved-world agreement. Separate missing generation from delayed loading or rendering. A reduced maximum horizontal resolution does not necessarily reduce the real-chunk generation work performed by INTERNAL_SERVER; it primarily reduces requested display detail. Keep existing world and LOD data, and do not infer that a config edit re-encodes every saved tile immediately.

Compare direct LOD generation against saved Skyweave chunks at the same coordinates. Keep signed build limits, stacked layers, underside gaps, vertical biomes, fluids, and light. Check an edit, a cold reopen, and a dimension change before trusting the cache. Use an actual renderer observation to assess the visible result.

## Choose the endpoint

| Question | Workload and measured endpoint | Useful distinctions |
| --- | --- | --- |
| Startup delay | Java process start to dedicated-server `Done`; client process start to a responsive title screen | Launcher/empack preparation, mod loading, resource/shader reload and world loading are separate durations |
| Dedicated disconnect delay | Controlled disconnect to server removal/save acknowledgement and client return | Client UI/network teardown is not server shutdown; record both clocks and avoid inferring one from the other |
| Integrated-world exit | Leave a disposable singleplayer world and wait for return to title | Includes world saving, chunk/LOD unload and integrated-server termination; do not compare directly with dedicated disconnect |
| Server shutdown | Graceful stop to process exit after saving | Separate drain, serialization, LOD database close and worker termination |
| GC stutters | Fixed movement or machine workload with tick/operation timestamps and JFR GC events | Correlate pauses, allocation stalls and safepoints; a long tick without a matching GC pause has another cause |
| Terrain generation | Fixed seed, region and requested chunk status | Metadata, exterior columns, completed snapshots, STRUCTURE_STARTS and FULL are different workloads |
| Structure lookup | Exact query, origin, search scope and cold/warm start state | Count candidate checks and actual chunk requests; test DH idle/active only in isolated fixtures |
| Heavy server calculation | One reproducible operation at known input size | Pathfinding, machine/physics updates, searches, serialization and database work need separate cases |

Use monotonic time within a process for intervals. For cross-process events, preserve timestamps, timezone and synchronization limits. Log timestamps alone cannot establish sub-millisecond latency. Minecraft's periodic average tick-time events are not an individual-tick histogram; do not derive p95/p99 tick latency from averages.

## Dedicated-server interaction latency

Audit the actual client and server together before treating an existing performance bench as equivalent. Check effective render/simulation distances, DH generation and synchronization, shader enablement, collectors, heap bounds, background map rendering, and worker policies. A bench's retained no-generation control can conceal work present in the playing client. First measure a no-player server, then a stationary player in saved terrain, and finally the reported interaction; record loaded/ticking chunks, entities, background requests, and useful completed work.

For mining, distinguish input and client prediction, normal block-breaking progress, the final action packet, server network receipt, game-thread dispatch, authoritative removal/drop creation, response publication, and client application. Correlate packet sequences and one operation at a time. Measure round trips on the client and dispatch/handler intervals on the server; do not subtract unrelated JVM monotonic clocks to invent one-way transport latency. Tick-batched acknowledgements and entity tracking can delay publication after a fast handler, and client dispatch can add another frame or tick. Preserve native prediction and acknowledgement ordering rather than bypassing it to improve a timer.

Record individual tick work and intervals between tick starts. Player-login callbacks and scheduled tasks can execute between tick hooks, so a short tick-work histogram alone can miss a long server stall. Correlate that gap with bounded CPU, park/monitor, class-loading, and GC evidence. “Can't keep up” reports accumulated scheduling lateness, not a single tick's duration. Inclusive climate, density, or event-bus frames identify a call path, not exclusive blame or additive per-mod cost.

Use already-generated terrain and preserve personal construction. An automated mining fixture must validate every changed position before writing, stay in loaded terrain, retain original states and player records, and verify restoration after normal disconnect/stop. Record test changes to native statistics explicitly. Keep original negatives and distinguish completed save/stop events from actual JVM exit; a remaining non-daemon thread still owns a live process. Retire only an exactly identified owned diagnostic process after the supported shutdown path and relevant evidence have been reconciled.

## Measure phase costs

Start with one diagnostic pass on the actual selected cohort. Use timestamps and observed state transitions to separate phases; process creation, a submitted launch request, and a responsive menu are different endpoints. Keep client-only multiplayer, integrated singleplayer, and the dedicated server as separate roles.

| Phase | Endpoint and useful measurements |
| --- | --- |
| Launcher preparation | Preparation start to exact instance ready; acquisition bytes, verification/staging time, and any pending work. State whether content was already cached. |
| JVM and mod loading | JVM start through discovery, transformation, registration, and common/client setup; CPU stacks, allocation, class loading, registry sizes, and heap/process peaks. |
| Resources and models | Reload start through model construction, texture/animation atlases, dynamic resources, and shader preparation; winning resources, generated variants, bake/upload work, and heap/native/graphics costs. |
| Settled menu | Responsive title screen followed by a declared settling interval; baseline retained data, background activity, and first-use costs when opening relevant menus. |
| World entry | Connect/load request to a usable player view; synchronization, recipes/tags, chunk/LOD work, and transient peaks. Name whether the terrain was already generated. |
| Steady play and exploration | A reproducible scene or route; frame/tick tails, loaded chunks/entities/constructs, completed generation/meshing, queues, allocation, and retention. Separate stationary play from admitting new work. |
| Release and reentry | Disconnect/leave, drain, menu, and a useful reconnect or reopen; remaining world references, caches/buffers, queue retirement, and repeated-cycle growth. |

For each phase, report elapsed time, observed heap peak and post-collection floor where available, committed/max heap, process footprint, host pressure, and completed useful work. Mark missing GPU, native, frame, or registry observations as unavailable. A phase's observed demand is not its minimum viable heap: qualify a lower limit across the relevant transitions and a sustained workload before recommending it.

Inventory resources before selecting removals. Count registered states, generated variants, winning models/textures, recipe/index data, and active resource packs where the actual reader exposes them. Archive entry counts and uncompressed sizes describe a catalogue, not loaded or retained bytes; dynamic providers and resource overrides need separate accounting. Many costs cross ownership boundaries, so a worker thread name or a large array class does not identify the mod retaining that memory.

Use allocation stacks to investigate object creation and retention paths to investigate lifetime. Rank within-recording allocation-counter deltas alongside sampled classes/stacks; attached recordings can include prior history in their first allocation samples. Keep inclusive stacks, shared resources, and repeated wrappers from becoming additive per-mod percentages.

## Run reversible comparisons

Name the cold/warm boundary: fresh JVM, first resource demand, new chunk generation, saved-chunk reopen, or same-session reuse. Cached downloads and ordinary OS caches do not make a fresh JVM cache-cold. Keep the seed, generation identity, route, completed chunk statuses, and useful saved state with each world comparison; a warm reopen and generating another area answer different questions.

Record one baseline question, then change one discriminating input. Keep collector and heap fixed while comparing a model-loading switch; keep resources and background generation fixed while comparing heap limits. An initial pilot can reject a broken or unpromising candidate. Use the comparable repetitions described below only for candidates that merit a numerical improvement claim.

Before a stopped-instance edit, retain exact configuration bytes, effective values, and a hash-bound list of selected files. Preserve all other preferences, resource-pack order, worlds, and instance identity. Check the installation before launch; empack deliberately refuses an instance check while its managed runtime is active. Do not bypass that refusal or turn it into another restart merely to obtain a green status.

Treat a switch such as ModernFix dynamic resources as a compatibility experiment. Compare startup and settled memory, first rendering or lookup of previously unseen content, ordinary resource reload, and useful affected interactions. Exercise the actual custom model/resource providers. Reduced startup work that moves unacceptable stalls or missing models into play is a trade-off or failure, not an equivalent improvement.

For resource-pack or mod candidates, record the removed capability and dependencies explicitly. Use keep, adapt, or removal-candidate findings; an investigation does not authorize deleting saved content or publishing a reduced pack. Prefer bounded caches, correct retirement, deduplication, and lazy work when they preserve the selected behavior. Recheck useful output when changing queue sizes, worker counts, generation, simulation, visibility, or fidelity.

After a run, wait for the same launched process and wrapper to finish before changing settings. Restore the selected baseline or name the deliberately retained trial state, then verify exact inputs and ordinary preparation while stopped. Coordinate shared desktop access for graphical checks and release it promptly when handing a client to the player. Do not signal unrelated Java processes or assume that a window disappearing means retirement is complete.

## Combined runtime workloads

Individual-mod profiling, native setting sweeps and focused implementation tests are valid ways to identify and improve a local cost. Record their tested scope and useful outputs. Keep the actual modpack as the primary acceptance environment for changes spanning terrain, DH, water, Sable, rendering and interactions. Use one owned fixture lineage with deterministic scenes and phase markers rather than a full matrix of separately copied mod installations. Focused absence, opt-out and physical-side checks remain necessary when an optional boundary changes. An in-stack switch or controlled workload can isolate a timing question without removing the interactions being qualified.

Measure useful completed work beside foreground tick/frame/operation tails, queue age, completion bursts, memory retention and cleanup. Follow induced dependencies: a ray may initiate chunk promotion; a terrain update can enqueue DH meshing/upload; a close can wait on those callbacks. Record the real loading, generation, ticking and physics states separately. A lower CPU reading with starved output or reduced reach, visibility, fidelity or simulation is not an equivalent optimization. Discuss capability trade-offs explicitly.

Separate unchanged-capability comparisons from the cost of newly enabled features or a changed generator. Repeat comparable pairs or interleaved runs at least three times before claiming an improvement, retaining variance and actual output checks. Reuse existing JFR/capture helpers after refreshing their artifact paths, effective settings and event coverage. Keep compact metrics for each run and only the raw traces needed for causal evidence, failures and representative comparisons; do not copy old recordings into each new task. Qualify long-session plateau/release and useful save/reopen data separately from a successful title boot or normal exit.

## Recording tools

Java Flight Recorder and the JDK's `jcmd`/`jfr` commands are the first tools. Minecraft also exposes `jfr start`, `jfr stop` and `--jfrProfile`; [Mojang's introduction](https://feedback.minecraft.net/hc/en-us/articles/4415128577293-Minecraft-Java-Edition-1-18) describes its CPU, allocation, tick and chunk-generation events. Verify command support and event names against the installed version. A generic `jcmd` recording does not necessarily activate Minecraft's own profiling callbacks, so missing custom events must be reported rather than treated as zero work.

For a bounded running-JVM recording, use the matching JDK and a fixture PID verified by executable and working directory. Replace `/absolute/...` and `12345` below with the actual writable output paths and that one PID; these are placeholders, not a process-selection command:

```sh
PROFILE_JDK=/absolute/path/to/jdk
target_pid=12345
run_dir=/absolute/path/to/private/performance/case-timestamp
mkdir -p "$run_dir"
"$PROFILE_JDK/bin/jcmd" "$target_pid" help JFR.start
"$PROFILE_JDK/bin/jcmd" "$target_pid" JFR.start name=skyweave settings=profile duration=90s maxsize=128m filename="$run_dir/profile.jfr"
```

The path is interpreted by the target JVM. Use an absolute writable path, the same OS account and one known target PID; do not attach to every Java process. Duration and size bound this recording. Wait for recording completion before reading the file: its existence alone does not mean it has been finalized. Choose the duration to contain the operation; a timer ending before disconnect/shutdown cannot explain its tail. For startup, attach is too late: add `-XX:StartFlightRecording=name=skyweave,settings=profile,duration=90s,maxsize=128m,filename=/absolute/path/profile.jfr` to the selected JVM's next launch instead. Capturing an earlier launcher phase requires separate timestamps.

When native Minecraft events are needed, verify whether the selected version emits them for explicitly enabled `.jfc` events or requires its profiling commands or startup flag. Select one recording route, arrange a bounded stop, and verify actual coverage. Do not start an unattended indefinite recording on a personal server. Enable detailed allocation events or an alternative sampler only when the initial capture cannot discriminate the suspected cause; document the additional overhead.

[Oracle's JDK 21 diagnostic command reference](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html) owns JVM command syntax. Inspect available views and events before using version-specific names:

```sh
"$PROFILE_JDK/bin/jfr" summary "$run_dir/profile.jfr"
"$PROFILE_JDK/bin/jfr" help view
"$PROFILE_JDK/bin/jfr" view --width 180 hot-methods "$run_dir/profile.jfr"
"$PROFILE_JDK/bin/jfr" view --width 180 gc-pauses "$run_dir/profile.jfr"
"$PROFILE_JDK/bin/jfr" print --json --events jdk.GCPhasePause "$run_dir/profile.jfr" > "$run_dir/gc-pauses.json"
```

An absent view/event or an empty sample is a coverage limitation. CPU samples describe sampled execution, not a precise accounting of all wall time. Waiting and blocked threads need their wait stacks and task dependencies. Use up to three spaced thread dumps during a controlled stall only when necessary; dump size and capture overhead must remain bounded. Do not repeatedly rerun an identical failing experiment without new evidence.

Set a disk budget before recording: free space must cover the planned traces, logs, native writes, and a declared reserve. Check it again before each launch and stop admitting captures if the reserve cannot be maintained. Use bounded recordings and reuse exact inputs rather than copying installations or caches. Heap dumps can be several gigabytes and are not part of routine timing runs; class histograms and forced collections can also perturb the result.

Inspect recording metadata before retaining or sharing it. The profile preset can include environment variables, system properties, process command lines and JVM arguments. An owned fixture can exclude `jdk.InitialEnvironmentVariable`, `jdk.InitialSystemProperty`, `jdk.SystemProcess` and `jdk.JVMInformation` in its recording settings. If scrubbing an existing recording, verify that the selected CPU, allocation, GC and lifecycle observations remain equivalent afterward.

For repeatable startup captures, prepare and verify the private `.jfc` before launch, preserve existing JVM arguments, and add only the selected recording flags. Inspect event coverage and excluded metadata in the completed recording. Native Memory Tracking requires startup enablement, adds overhead, and does not account for every third-party native or graphics allocation; use it as a separate diagnostic when that gap matters. Keep instrumentation identical within a measured pair and check an ordinary uninstrumented launch before adopting a candidate.

### Diagnostic snapshots

Separate timing windows from class histograms, explicit collection, heap snapshots, thread dumps, and texture readback. Record the operation's pause/collection semantics and the before/after state. A histogram including unreachable objects is not a retained live-set measurement; a live histogram or heap dump may force collection and must not silently improve the next timing sample.

Use the selected runtime's native reports before adding an observer. NeoForge's `/neoforge dump registry <registry> true true` writes sorted IDs to `dumps/registry/` and requires owner-level command permission; use an explicitly selected test world and preserve existing output files. Minecraft's `F3+S` writes texture-atlas images and sprite indexes to `screenshots/debug/`; this reads textures back from the renderer and belongs outside timed play. Registry IDs, block-state/property combinations, loaded objects, sprite counts, pixel-byte estimates, and actual graphics residency remain separate quantities.

Verify custom JFR event gating against the selected Minecraft version. In 1.21.1, chunk generation, region I/O, and average server-tick event hooks test whether their event type is enabled; a private `.jfc` can enable those events without starting a second unfiltered recording. Verify actual emitted events and privacy exclusions afterward rather than treating configuration as coverage.

Keep full heap captures conditional on a useful question, a conservative serialized-size allowance, private storage, and an analysis route. Compression is not a guaranteed output bound; heap snapshots can contain account/session data and should not be attached to public issues. Preserve the declared free-space reserve and stop admitting new work before it is exhausted.

Old-object sampling can sometimes identify a retaining path without a full heap dump. Verify support on the actual JDK and collector, enable sampling before the allocations of interest, and keep the recording bounded. Collect root paths in a separate diagnostic window after actual world teardown; samples emitted during teardown may correctly point to a still-running server or worker. Preserve emission timestamps so those samples cannot be mistaken for post-close retention. A sampled path establishes that reference chain, not the retained size of the owner or a complete census of roots. Do not change collectors just to obtain a desired diagnostic without declaring a separate experiment.

### Source and upstream follow-up

Match the installed artifact to the correct project, Minecraft branch, source revision, and issue resolution before borrowing an upstream fix. Distinguish open-source implementation, public API documentation, author comments, and inaccessible support channels. Treat repeated scans, registration/property expansion, lookup contexts, and cache/reload/close lifetimes as separate leads; source inspection proposes an experiment, while unchanged/changed runs establish its effect.

Preserve resource priority, model overrides, stack/components, hand/action context, and invalidation when considering reuse. A feature-off control can expose a cost but changes capability; it does not qualify adopting that loss. Start with one discriminating comparison and retain negative results before expanding the implementation scope.

## Heap and collector decisions

Keep the documented [server collector baseline](../server.md#set-memory-and-measure-stalls). Begin with measured heap use after representative collections, allocation rate, longest pauses, allocation stalls and host memory pressure. `used` heap before collection is not the retained live set, and one short capture is not a cache-leak diagnosis.

Compare a small explicit set of heap limits on the same workload only if memory pressure or GC cost is implicated. More `-Xmx` can reduce collection frequency but consume host headroom; raising `-Xms` can change startup/commit behavior and is not a universal stutter fix. Record effective JVM values, not just launcher intentions. Do not force full GC between gameplay samples or use heap dumps in a routine timing run.

On the dedicated server, begin with the G1 defaults, as [Oracle recommends](https://docs.oracle.com/en/java/javase/21/gctuning/garbage-first-garbage-collector-tuning.html). Compare collectors separately from heap/cache changes. ZGC's shorter-pause objective is not a promise of greater terrain throughput, and flags differ across JDK releases. Cache limits should follow retained-size and hit/eviction evidence; an unbounded cache is not an optimization. Client and server heap/collector decisions require separate measurements.

For a client flight comparison, start from the exported Prism instance. Verify the heap, collector, and available processors in the running JVM. Match the renderer, route, frame cap, observer, cache state, and warm-up. Measure first coverage separately from losing terrain that was already visible. Report allocation stalls, collection pauses, and frame intervals separately. A smaller heap or a processor limit is a stress test. Label it alongside the pack run.

The current launch policy retains these settings. Changes take effect on the next JVM launch; ordinary pack preparation preserves existing launcher preferences and the native server argument file.

| Setting | Retained value and owner | Decision and override |
| --- | --- | --- |
| Client heap | 512 MiB initial, 12 GiB maximum in `templates/client/instance.cfg.template` | The owner-selected cap is 12288 MiB. Earlier 8 GiB measurements remain historical workload evidence; the larger cap does not establish a stutter fix. Players control both bounds in Prism; the initial heap remains unchanged. |
| Client collector | Java 21 generational ZGC in the Prism template | Keep both existing flags. The observed short pauses do not prove a terrain-throughput or FPS improvement; startup resource loading still has allocation stalls. |
| Dedicated-server heap | `-Xmx12G` in the server JVM Seed template; Java chooses the initial heap | Fresh installations receive the 12 GiB maximum. Existing operator bytes survive preparation, repair and updates. Reserve host headroom; this cap is not a measured stutter fix. Earlier 2/4 GiB fixtures cover startup only. |
| Dedicated-server collector | Java 21 default G1 | No measured basis for a collector replacement or generic tuning bundle. The client's ZGC arguments do not apply here. |
| CPU, pre-touch and diagnostic flags | No added distribution flags | Fixture worker limits, processor counts, JFR, GC logging and error paths are diagnostic inputs only. |

[The earlier JVM observations](verification/integrations.md#jvm-diagnostic-observations) record startup allocation waits and an explicit full collection. They support only those workloads; they are not new measurements of the current heap policy.

## Terrain and lookup procedure

Reuse Compat's existing isolated `tools/probe.py --benchmark`, terrain survey and native structure fixtures. Its repository owns exact commands and result schemas. Retain the same registry inputs, world seed, generation identity, coordinates and requested status. Do not use a different island to claim a sampler speedup.

Use representative void, ordinary land, HOLLOW/NOISE, river/lake, ocean and structure-bearing inputs. Separate planning/cache-miss cost from warm sampling and cold chunk generation from reopening saved chunks. Count actual work: candidate/accepted clusters, sampled columns and spans, biome queries, interior evaluations, native cleanup, structure fits/accepted starts, generated chunks and serialization. Throughput needs a named unit and completion criterion, not just elapsed time.

Use existing phase counters where sufficient. If attribution remains unclear, add bounded aggregate timers or optional per-chunk JFR events in the owning integration; do not log every voxel or make per-column timing a permanent cost. Record whether measurements include BlueMap rendering, DH generation or both. Test a no-background-work control before attributing latency to contention. None of this requires changing the playing server's pregen.

For a foreground-only DH 3.3.3 control, explicitly set `generatorPlan = "DISABLED"` under `[common.worldGenerator]` in the owned fixture and verify its effective configuration. DH can still process ordinary chunk updates; this is not a DH-free control. Count actual saved chunks and statuses after stopping: native dependency halos can exceed the requested FULL-chunk targets. For BlueMap 5.7, set the render-worker limit in `core.conf`, bound the map's X/Z render area, and record tile work separately from resource loading and static web assets. Verify completed output rather than treating queue admission or a completed wrapper future as proof that all background work drained.

For `/locate`, a timeout does not establish rarity. Capture the watchdog report first, identify the command and blocking stage, then test a bounded fixture. Compare saved/unknown candidates, selected/rejected placements, policy on/off and DH idle/active. A source fast path must preserve real starts and native references. Do not increase spawn rates, erase burial checks, disable the watchdog or simply enlarge its limit to conceal expensive lookup.

## Progress and shutdown ownership

For a queue, distinguish loop passes, not-yet-due retries, rejected submissions, useful dispatch and completed durable output. A nonempty queue may contain no eligible work. Preserve its ordering, debounce, coalescing, capacity and close behavior when testing a worker wait/wakeup change. Lower CPU with missing or starved updates is a failure.

For shutdown, identify the exact awaited pool, active/queued/completed work and completion result. Correlate worker stacks with any task queue owned by the blocked caller. A native completion-aware wait reaching its deadline does not mean the deadline itself is the cause. Test busy and idle exits separately. Do not cancel futures, skip persistence or shorten a timeout to make the foreground measurement smaller. Render-task experiments must preserve the actual thread, current GL context and buffer lifetime; a normal process exit alone does not prove those contracts.

Keep fatal JVM diagnostics outside a disposable runtime with an explicit `-XX:ErrorFile=/absolute/capture/path/hs_err_pid%p.log`. Retain the collector, flags and native frame before cleanup. A crash during loading cannot qualify a later shutdown intervention. Likewise, a parent observer timeout does not establish a game deadlock: record the exact owned PID and command, check its actual terminal state, and collect a bounded owned-process stack only when needed. A wrapper's zero exit code must be accompanied by the requested native completion receipt.

Save/reopen claims require nonempty useful data and its identities or quantities after reopening. An empty database passing an integrity check proves neither work preservation nor world equivalence. Keep an in-memory result, graceful stop, second-JVM readback and real network dispatch as separate evidence boundaries.

## Client culling

MoreCulling uses `CHECK` for leaves, an item-frame LOD distance of 256 blocks and a three-face culling distance of 16 blocks. Enclosed leaf geometry may be omitted while detailed framed items retain their side geometry nearby. These are seeded client preferences; changing the authored defaults does not replace an existing player's selection. Compare canopy edges, custom framed models and shader shadows before claiming visual equivalence or a performance improvement.

EntityCulling performs terrain-occlusion tests within its tracing range; it does not hide every entity beyond that distance. Native Minecraft/Sodium frustum visibility is separate. Its client tick optimization also considers whether an entity was rendered, so an entity outside the camera view can receive reduced client ticks without being behind terrain. The server continues its ordinary simulation.

Review the selected implementation before adding exceptions. NeoForge EntityCulling 1.12.2 obtains block-entity bounds from the registered renderer and bypasses renderers whose `shouldRenderOffScreen` returns true. Create and Simulated use these contracts for many extended machines and connections. Large geometry alone does not establish a missing exception. Client ticks for block entities are not governed by the entity tick-culling list.

That bypass is not a master switch for rendering cost. Native NeoForge still checks renderer bounds against its frustum, while Sodium has separate visible-section and global block-entity lists; global entries do not inherit ordinary section-visibility filtering. Renderer-specific distance admission, explicit item-frustum checks and Flywheel's separate batched/instanced path remain relevant. Record the actual selected Flywheel/Colorwheel backend rather than inferring GPU culling capabilities from `backend = "DEFAULT"`.

Prefer tick-only exceptions when hidden hook attachments, projectile flight/sound or short-lived attack animation clocks must continue. Use visibility exceptions when the renderer draws beyond the tested bounds; correcting those bounds can retain more useful culling than exempting the whole type. Ordinary mobs, player attachments and resource-pack model replacements do not justify blanket exemptions. Compare turning away/back, hiding the origin while exposing extended geometry and moving/rotated Sable frames; retain the original control and distinguish source findings from native observations. Keep EntityCulling exception lists with their existing native configuration owner.

The authored exceptions preserve client ticks for `grapplemod:grapplehook`, `illagerinvasion:invoker_fangs` and the 14 CBC shot/shell/autocannon projectile types. `simulated:launched_plunger` is exempt from visibility culling, which also preserves its client ticks. CBC bursts, smoke/gas emitters, ordinary mobs and workstation renderers retain their existing settings. These choices follow the selected native implementations; in-game presentation and cost remain separate checks.

## Concise result contract

Keep each run with its selected task's private evidence, following the [work and evidence convention](../../AGENTS.md#work-and-evidence), or in an existing ignored harness run directory. The case name describes the question. A manifest records revisions/hashes, environment, inputs, workload endpoints, completion/timeout and recording coverage. Keep one compact machine-readable summary and one short human conclusion; link raw `.jfr` and relevant logs rather than pasting them into chat.

The summary should contain measured elapsed time/throughput, operation or tick latency where available, GC count/total/longest pause, allocation information if captured, heap/RSS observations with their provenance, relevant phase/candidate/cache counters and at most ten ranked hotspots or blocking stacks. Include counts/units and missing fields as unavailable. Do not invent percentiles, precise memory peaks, CPU percentages or a speedup from stack appearances alone.

Separate observation, explanation and proposed change. Preserve the exact failing error, source boundary and a reproducer with a stopping condition. For a comparison, show baseline/candidate repetitions and the tested snapshot. Successful tool invocation is not performance validation. Promote only useful reproduction/maintenance instructions into docs; raw recordings and private paths are not public documentation.

Compress or remove disposable copies after preserving the evidence needed to reproduce a meaningful finding. Keep personal backups, world data and unrelated investigations untouched. Review JFR event names, native profiler lifecycle, chunk-status boundaries, counters and JVM flags when upgrading Java, Minecraft, NeoForge, C2ME, DH or Compat. A new dependency version requires remeasurement only at affected boundaries, not another unrestricted pack-wide benchmark.
