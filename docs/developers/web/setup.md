# Setup and maintenance

## Application tools

Run the commands in this guide from `web/` (`cd web` from the pack root).

The workspace targets macOS/Linux and a Minecraft 1.21.1 NeoForge installation. Use `.node-version` for Node and `package.json#packageManager` for pnpm. `mise.toml` pins the local Node/Python environment; Python 3.11 or later is needed by the scripts. Java 21 must include both `java` and `javac` for runtime capture.

```sh
pnpm install --frozen-lockfile
pnpm setup:python
```

`setup:python` creates `.cache/python` and installs the pinned NumPy requirement. It is needed for world sampling and Python tests. With mise and pnpm already available, `mise install` followed by `mise run setup` runs the equivalent setup. Java and Minecraft instances are configured separately.

The Node test runner executes files serially with a two-minute limit per file. This bounds the independent filesystem fixtures and their watcher load; assertions, scoped concurrency checks, and observation deadlines remain unchanged. Use the pinned Node environment, for example `mise exec -- pnpm verify`, rather than an unrelated Node already on PATH.

## Local paths

Defaults live in [`data/local.example.json`](../../../web/data/local.example.json). Create ignored `data/local.json` to override any subset. Paths support `~`; relative paths resolve from `web/`. The default pack path is `..`; the server default is `../../../instances/create-skyweave-dev/game`, under `~/production/mc/instances/` in the local checkout layout. Override these when using a different installation layout.

| Key | Expected input |
| --- | --- |
| `pack` | Empack directory with `empack.lock`, materialized `pack/mods` and common overrides |
| `server` | Installed server game directory with `mods`, `libraries`, accepted `eula.txt` and NeoForge `unix_args.txt` |
| `vanilla` | Minecraft 1.21.1 client JAR used for vanilla models and textures |
| `java` | Java 21 JDK `bin` directory |

For a non-Prism installation, create `data/local.json` with the following complete document, replacing the placeholder path with the existing client JAR:

```json
{
  "vanilla": "/path/to/minecraft-1.21.1-client.jar"
}
```

Run `empack sync --materialize --yes` in the pack directory before capturing additions or removals. A reference-only sync can remove an old artifact while leaving its replacement deferred; native exports require the replacement bytes. The exporter uses the complete locked server selection from the pack, verifies its bytes, and checks maintained resource JARs before capture. The configured server supplies the locked NeoForge libraries, accepted EULA and copied configuration; its installed mod set need not be synchronized. Use `python3 scripts/runtime.py --installed-mods` for an explicit comparison with that installed set. Build maintained resources using the pack's own build guide. The map does not install Minecraft, accept its EULA or synchronize play instances.

## First capture and refresh

```sh
pnpm data:refresh
pnpm data:check
pnpm dev
```

Open <http://127.0.0.1:4321>. `data:refresh` runs runtime capture, JAR extraction and compilation and workspace publication in order. `data:compile` uses the same service as the editor, without starting an HTTP host. It requires Java 21 and the configured Minecraft inputs, uses up to a 4 GiB Java heap, and allows ten minutes for the isolated server. `data:check` exercises the current pack's recipe, loot, coverage and journal assertions; it is intentionally specific to this pack.

For a manually separated capture, pass the same `--work` directory to both `scripts/runtime.py` and `scripts/extract.py`. The extraction inputs include that capture's audit configuration and log, not just its exported JSON. A custom runtime capture followed by default-path extraction can mix two different environments. Keep the capture until extraction and diagnosis finish, then compile and publish through the workspace owner. Prefer `pnpm data:refresh` for the standard workflow.

The same refresh is available as **Capture & rebuild map** in Edit map data. The workspace admits one mutation per pack and one native worker; pure source queries remain available while work runs. Run one authoring server per pack; it does not lock separate shell processes or other dev servers. Do not run concurrent captures or command-line compiles while the editor is saving. See [named jobs](workspace.md#named-authoring-jobs) for process limits and cancellation.

World sampling is optional and has its own timestamp:

```sh
pnpm data:world
pnpm data:compile
```

This reads existing Overworld chunks under the configured server's `world/`. For a consistent survey, use a stopped world or a consistent copy made while the server was stopped. To select that copy without changing the configured server:

```sh
pnpm data:world --world /path/to/world-copy
pnpm data:compile
```

`--samples 0` scans every stored chunk; the default is four per region. Full scans can take substantially longer. Metadata and region changes detected during a scan are recorded, but an in-progress world read is not an atomic snapshot. No chunks are generated and no world or LOD files are written. Keep new-world refreshes pending while an unattended pregen is running; do not treat acceptance as completion.

New captures include the exact seed, dimension/generator identifiers and the recorded Create: Skyweave generation identity when present. Older captures lack that identity and are labelled as legacy. Without a survey, the map omits terrain-derived acquisition routes; explicit YAML gathering assumptions still apply.

For village placement and resources, use a separate disposable-world survey:

```sh
pnpm data:structures
pnpm data:compile
```

This refreshes runtime/assets, then tests four fixed seeds with six controlled villages and 25 natural candidate cells per seed. Two valid natural starts per seed are fully generated. It uses up to 6 GiB of Java heap and a 15-minute limit per world. A shorter check is `pnpm data:structures --seeds 1 --samples 2 --natural-samples 1` (on one line). It requires the same installed server inputs and accepted EULA as runtime capture. Do not run it alongside another capture. Temporary worlds and server logs are removed on success or failure. The compact `data/generated/structures.json` snapshot is retained; World surveys shows its counts and limitations. This never opens or changes the playing world.

## Commands and checks

| Command | Purpose and requirements |
| --- | --- |
| `pnpm dev` | Loopback development server with local editing endpoints |
| `pnpm data:runtime` | Isolated game export; Java and installed server required |
| `pnpm data:extract` | Asset/resource extraction; completed runtime capture and its audit config/log required |
| `pnpm data:compile` | Rebuild browser projection from existing evidence and authored YAML |
| `pnpm data:check` | Check the current generated pack snapshot |
| `pnpm check:unused` | Unused files, dependencies and exports through Knip |
| `pnpm verify` | Formatting, Knip, JavaScript tests, Astro/TypeScript checks and static build |
| `pnpm test:python` | Path resolution and Anvil reader tests; Python setup required |
| `pnpm test:browser` | Browser integration tests; populated snapshot and Playwright browser required |
| `pnpm test:static` | Exercise an existing static build with no workspace service |
| `pnpm preview` | Serve an existing static `dist/` build without editing endpoints |

`pnpm build` runs type checks before building; `verify` invokes it once. The root [web CI workflow](../../../.github/workflows/web-ci.yml) runs `verify` and the Python suite without Minecraft binaries or generated data. A successful CI shell build does not verify a game snapshot.

Browser tests can use installed Chrome:

```sh
PLAYWRIGHT_CHANNEL=chrome pnpm test:browser
```

Alternatively, install Chromium with `pnpm exec playwright install chromium`, then run `pnpm test:browser`. `mise run verify` combines app and Python checks; browser and game-dependent checks remain explicit.

Browser tests start their own foreground dev server on port 4322 with `--ignore-lock`. Keep that port free. The normal editor runs on port 4321; tests do not reuse its potentially stale middleware. Restart a running normal dev server after changing workspace middleware.

The [pack authoring editor](authoring.md) uses the configured pack's generator and audit scripts. It requires no runtime export to edit journal source. After changing `data/local.json`, reload source in the editor.

For browser checks, `ATLAS_TEST_PORT=4359 pnpm exec playwright test` selects a separate loopback port when the usual test port is occupied. The harness refuses to reuse an existing server; do not stop unrelated previews to obtain a port.

## Diagnosis

| Failure | Check |
| --- | --- |
| Empty map on fresh checkout | Configure inputs and run `data:refresh` |
| Vanilla client JAR missing | Set `vanilla` in `data/local.json` |
| Java compile or server startup failure | JDK 21, installed NeoForge libraries, pack/server alignment and `.cache/runtime.log` |
| Missing `complete.json` | Capture failed; resolve the log error and repeat refresh |
| Missing audit config/log during extraction | Run `data:refresh` to recreate its inputs |
| World view has no survey | Run `data:world`, then `data:compile` |
| YAML revision conflict | Reload from disk and reapply the intended edit |
| Recipe scenario rejected in game | Inspect the target mod's codec; YAML validation cannot validate arbitrary game recipes |

[Data pipeline](data.md) owns implementation behavior and source limitations. [Verification](verification.md) owns actual check results.

## Named authoring jobs

The local service exposes registered previews, validation, capture, generation, and export actions. [The worker reference](workspace.md#named-authoring-jobs) lists their inputs, output limits, cancellation behavior, and extension requirements. Browser requests cannot supply a command, working directory, or arbitrary filesystem path.

Inspect Activity and committed stages after a failure or disconnect. A successful source save remains saved if later generation fails; cancellation does not roll back earlier stages. Save drafts and finish jobs before restarting a host whose loaded code changed. Direct YAML edits need `pnpm data:compile`; Reload map data only rereads existing compiled output.

## Output and cleanup

### Artifact maintenance

From `web/`, use `pnpm artifacts:plan` to preview and `pnpm artifacts:prune` to preview and apply cleanup. Both commands use the app's retention implementation and explicitly include all validated scopes in this local store, including legacy pack identities. They print JSON receipts containing counts, logical byte totals, retained generation IDs and retention reasons. Redirect output to a receipt file when keeping an audit. Actual free-space gain can differ from logical bytes removed.

The policy is **current generation, or latest two when no current generation exists**, independently per pack and projection namespace. Pins and required dependencies remain protected. Recent publication and completed reads do not add retention windows. The [workspace reference](workspace.md#artifact-reads-and-retention) owns the provenance and collection rules.

For habitual cleanup, run `pnpm artifacts:watch` explicitly. It performs an immediate preview/apply pass and repeats every 30 minutes until interrupted. This interval schedules checks; it is not a file-age retention rule. Busy or invalid stores are reported and deferred. The command does not install a daemon, stop an Atlas host, alter source data, or change Minecraft instances. A single pass is also suitable after a completed authoring session. Save drafts and finish jobs before closing other Atlas hosts attached to the store.

The scoped service operations remain `artifacts.retention`, `artifacts.prune` and `artifacts.pin`. Retention requires the `generation.run` grant for `artifact-retention`; pinning also requires review-write access to `artifact-pins` and read access to the selected projection. Ordinary app operations do not sweep other scopes. The CLI-only store operations authorize every discovered scope before collecting shared bytes. Another live host, active readers/writers, unexpected files or unverifiable ownership prevent cleanup. Preserve the store and inspect the reported failure rather than deleting its directory.

| Location | Lifecycle |
| --- | --- |
| `data/authored/`, `tools/`, `scripts/`, `tests/` | Maintained source; retain |
| `data/generated/` | Ignored evidence and survey snapshots; retain while their claims are needed |
| `public/generated/` | Extracted icon inputs, legacy generator output and reviewed media; not authoritative live projections |
| `.cache/audit-server`, `.cache/exporter-classes`, `.cache/runtime.log` | Disposable capture outputs; retain until extraction and diagnosis finish |
| `.cache/workspace/` | Owned staging, process markers and scoped generated artifacts; preserve active generations while the host is running |
| `.cache/python` | Local Python environment; recreate with `setup:python` |
| `dist`, `.astro`, `.wrangler`, `test-results`, `playwright-report` | Build/tool/run outputs; disposable when not in use |

Live projection aliases require an active workspace generation; old files in `public/generated` are not a fallback. Run `pnpm data:compile` after CLI capture or survey imports, or rebuild saved sources in the app. Do not hand-edit generated snapshots. Removing `public/generated` also removes textures; `data:compile` alone cannot recreate those. Use a full refresh after cleaning capture dependencies. Retain evidence while it supports a documented claim; remove redundant run output.

## UI dependency updates

Astro, its React integration, React/React DOM and `@xyflow/react` are coupled. Check their official documentation, peer ranges and Node requirements together; keep runtime and type packages aligned in the lock. The item grid and authoring controllers remain TypeScript, so a graph upgrade does not require converting other pages to React. Keep `client:only="react"` graph islands browser-owned.

Keep TypeScript compatible with Astro's checker. The current stable checker rejects TypeScript 7.0; use the pinned 6.0 release until a supported checker migration is available. Keep Node typings on the configured Node major rather than adopting newer runtime APIs through types alone. Review Three.js runtime and type updates together, including rendering migration notes.

`pnpm check:unused` runs Knip across application sources, scripts and tests and is part of `pnpm verify`. The server-rendered resource index loads its filesystem projection reader through Node, outside Astro SSR bundling, so source-relative tool identities retain their original URLs. Keep this boundary when upgrading Astro or Node; do not disable identity checks to accommodate a relocated bundle. Framework plugins discover Astro and Playwright entry points. Keep exceptions narrow and explained; a browser URL imported by a test is not a Node filesystem import. Review findings before removing exports or marking files as entry points. Do not exclude whole source areas to get a passing result.

After changing these dependencies, run `pnpm verify`, the browser suite and a private-data-free shell build. Check recipe nodes, fixed slots, narrow layouts, minimap/keyboard navigation, focus/disclosures across culling, Back navigation, and repeated graph visits. Compare representative loading and interaction costs; do not assume a renderer upgrade improves performance. [Data](data.md) owns the component and projection boundaries, and [verification](verification.md) owns results.

## Optional generation comparison

This is a legacy Sky Archipelago 1.3.6 probe. The selected pack uses 1.4; revalidate its reflected API before enabling it. It is not part of the standard capture path or current generation acceptance.

`pnpm data:runtime --worldgen` adds the maintained Sky Archipelago probe. It reads only the configured server world's `level.dat`, decodes the seed and generator, and compares native spacing, island descriptors and column profiles without opening that world. The normal disposable flat audit server still runs. The receipt stores a seed hash, not the playing seed. It compares the original DYNAMIC 32 to 1500 configuration with its seed-equivalent CONSISTENT value.

This probe targets the installed Sky Archipelago 1.3.6 API, including a reflected private method. Revalidate it after upgrades. It does not generate Sky Archipelago chunks, validate structures, or replace a world survey. A normal capture without `--worldgen` does not refresh this optional receipt; check its version and input provenance before using it as current evidence.

## Refresh resource-pack reviews

Edit judgments in `data/authored/resourcepacks.yml`; update dated evidence in `data/research/resourcepacks/`. This is a manual research snapshot, not an installation queue or automatic scraper. Recheck the linked catalogs and project pages, choose an exact Minecraft 1.21.1 file, and compare its published SHA-512 with the downloaded bytes before recording inspection evidence.

To collect selected existing test media, edit `local-media.json` in that research directory and run `pnpm media:collect`. The equivalent allowlisted job is `resources.media` (no inputs; 30-second limit). Original archives stay in place; changed hashes fail rather than overwrite files. Restart the dev server after new captures are copied. See [media ownership](data.md#resource-pack-research).

Use a temporary directory under `.cache/resourcepacks` for downloaded archives:

```sh
python3 scripts/inspect_resourcepack.py .cache/resourcepacks/candidate.zip \
  --format 34 --fusion --compare .cache/resourcepacks/baseline.zip
```

Repeat `--compare` for each installed baseline. Omit `--fusion` when the target client lacks Fusion; check the pack's minimum Fusion version separately. The inspector prints JSON without extracting files or modifying an instance. Preserve source URLs, exact file metadata, inspection output and review date in the research data. Recheck installed-JAR asset matches when changing that evidence; the CLI's overlap comparison only covers the archives supplied to it.

Use images from the author's project gallery, label them as source images, and check the thumbnail and full-size URLs. A source gallery is not an in-pack render test. Research data changes reload the page during `pnpm dev`. Generated map data and scenario-editor domains stay excluded from Vite's page reloads to protect drafts. The workspace watcher reports source revisions separately. Run `pnpm verify`, `pnpm test:python` and `PLAYWRIGHT_CHANNEL=chrome pnpm test:browser`. Remove temporary downloads and browser output after recording results in [verification](verification.md).

### Static resource previews

After materializing the locked client assets and generating the existing texture catalogue, run from the pack root:

```bash
web/.cache/python/bin/python scripts/build-resource-objects.py --materialize-inputs
python3 web/scripts/export-models.py
web/.cache/python/bin/python scripts/build-resource-objects.py
```

These standalone commands prepare inspection caches; they do not replace the workspace's active projection. Use **Refresh previews** in the local workbench to publish a checked generation. **Preview tools** exposes explicit input-fetch and static-export steps when their prerequisites need refreshing.

The optional static model export needs the exact mapped client and locked loader libraries; see [resource authoring](models.md#stack-and-static-export-maintenance). Source editing, shipping generation and installation remain separate. Generated previews and candidate archives stay in ignored cache/output directories.

## Deployment preparation

The application is not deployed. The root [web deployment workflow](../../../.github/workflows/web-deploy.yml) is manual and only builds the empty application shell and runs Wrangler's dry run. `wrangler.toml` configures static assets with no route, account or domain, and disables public Workers and preview URLs. There are no editing endpoints in the static output.

A local build materializes the active map, object, and texture workspace projections. `dist/workspace-snapshot/manifest.json` records scope, input identities, public intent, and unavailable projections. Native inputs and job records are excluded. A checkout without admitted generations builds an empty read-only shell. Existing reviewed media remains included; review its rights and the selected projection content before publication. See [static-delivery contract](workspace.md#socket-and-static-delivery) for the materialization contract. Run `pnpm test:static` after building to check read-only pages without a workspace host. `pnpm deploy` is an actual publication command; it is not part of setup or CI.

If a build reports **Unadmitted file in public projection**, its message identifies the projection and logical file. The public export refused that generation; it did not delete the local evidence. Review it with the owning producer before exporting. Do not widen the public allowlist or clear retained data to make the build pass. A source-only shell build can check application code separately, but does not verify or publish the local dataset.
