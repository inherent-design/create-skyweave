# Build the pack from source

Build exports when you need an installable snapshot of the selected source. Use the repository's Python wrapper: it prepares maintained resources, calls empack, and checks the pack identity delivered in each archive. Building does not install or launch a client or server.

## Prepare the tools

Run commands from the repository root. Use Java **21**, Python **3.11 or newer**, and the empack engine selected by `EMPACK_VERSION` in the validation and release workflows. Keep those workflow pins aligned. [Packaging](packaging.md#source-and-output-owners) explains the source and output locations.

### Python environment

The builders require PyYAML. Create a local environment before running them:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install PyYAML
python3 -c "import yaml; print(yaml.__version__)"
```

In Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. CI owns its exact Python dependency pin. Atlas is a separate optional project, not a build prerequisite.

## Build a client snapshot

Validate the author files, acquire the locked inputs, and build the Prism profile:

```sh
empack check --documents
empack sync --materialize --yes
python3 scripts/build-pack.py --profile prism
```

`sync --materialize` reconciles author intent and acquires selected files. It can use the network and changes project materialization and lock evidence. Review a changed lock before building; this command is not a gameplay compatibility test.

The wrapper writes a reference ZIP under `dist/`. Prism obtains Minecraft, loader libraries, and game assets separately. Local builds embed `DEV` as the displayed pack baseline. The [packaging reference](packaging.md#pack-identity) defines that identity and its validation.

For a client snapshot containing selected mods and resources, use:

```sh
python3 scripts/build-pack.py --profile prism --delivery bundled
```

Bundled delivery can carry explicitly selected local candidates. It contains no personal worlds or instance state and does not grant redistribution rights to third-party content.

A selected local DEV JAR is an additional build input, even when its path is recorded in the manifest and bindings. A clean clone or hosted runner cannot obtain an ignored file from Git. Obtain the exact producer handoff and verify its digest before building that candidate; do not substitute another JAR. Publish and verify an authorized public artifact before replacing the local selection for a public pack release. Local export checks do not establish clean-clone or hosted delivery.

## Local island build

Obtain the two producer JARs from the same reviewed build. The `skyweave` and `skyweave-compat` entries in `empack.yml` give the exact local paths and digests. Verify the bytes, place each file at its declared path, then run `empack sync --materialize --yes` before preparing resources. A missing or changed JAR requires a new handoff. Local snapshots cannot be reproduced by cloning this branch alone.

The pack builds one preset from the locked Skyweave loader and [pack settings](../../authoring/island-settings.json). When changing a producer, refresh the reviewed source and digests, sync, rebuild the pack, and [derive Replay Studio](../../tools/replay-studio/README.md) from that result. Use the exported installer in a fresh directory and check both first launch and reopening before handing off a snapshot. Set `shader-runner` in [Shader Lab](../../tools/shader-lab/README.md) to the same Compat artifact and both digests. For a local source, place the JAR at its declared path relative to each manifest. A shared filename alone cannot verify a build.

## Prepare or verify without exporting

The wrapper owns one preparation sequence for policy bundles, source-specific resource repairs, shared resources, visual resources, and animation profiles. CI calls that same implementation before tests and export.

```sh
python3 scripts/build-pack.py --prepare-only
python3 scripts/build-pack.py --check-prepared
```

Preparation can acquire pinned inputs and rewrite declared generated resources. Verification can acquire missing inputs, but compares rather than replacing generated outputs. Both commands report their result separately from build/export; if a step fails, inspect the named step and already completed changes before retrying. Builds regenerate through the same sequence rather than relying on a hidden earlier command.

The [patch map](patches.md#patch-source-and-delivery-map) identifies editable sources and generated owners. Ordinary selected dependency metadata comes from Empack; exact build-only donors and transformation approvals remain explicit. Development-only input detail is emitted under ignored `dist/patches/`, while required licenses and runtime resource metadata remain in shipped artifacts.

## Build the other distributions

The manifest's default profiles are Modrinth, Prism, and server. Select them explicitly when reviewing all playable outputs:

```sh
python3 scripts/build-pack.py --profile prism --profile modrinth --profile server
```

The `.mrpack` uses its compatible launcher for downloads. Prism and server references include their own verified Java bootstrap; recipients need Java rather than a global empack or Python installation. Server packaging prepares loader runtime files without starting a game server.

After preparing the parent, build [Replay Studio](../../tools/replay-studio/README.md) through its own builder. It derives the parent's selected content while excluding its documented optimizers. It has a separate consumer identity and must retain the exact parent Resource Patches payload. A normal pack build alone does not refresh Studio.

## Check an authored change

Choose checks for the changed owner. A dependency update also needs the affected runtime integration checks in [patch maintenance](patches.md); an export passing its integrity check does not establish gameplay or GPU compatibility.

| Change | Check or owner |
| --- | --- |
| Pack configuration | `python3 scripts/audit-changes.py` |
| Quest source | `python3 scripts/generate-quests.py --check` and [quest authoring](authoring.md) |
| Python tooling | `python3 -m unittest discover -s tests -v` plus the affected generator |
| Shader recipes or runner | [Shader Lab](../../tools/shader-lab/README.md) |
| Static resources or model composition | [Resource maintenance](patches.md#visual-patch-boundaries) and the owning generator's `--check` |
| Optional Atlas implementation | Work in its separate repository; see the [project boundary](atlas-extraction.md) |
| Distribution or identity | [Packaging checks](packaging.md#export-validation) |

Inspect the actual exported inventory after filename changes or worktree consolidation. empack preserves untracked authored inputs, so an obsolete JAR left in `pack/` can enter a local export alongside its replacement. Keep deliberately authored resource-only JARs and recovery evidence; retire only positively identified superseded copies. A clean lock alone does not exclude extra files.

## Choose the next task

- [Update a dependency or coupled patch](patches.md#dependency-selection).
- [Test a local candidate](installations.md#local-candidate-snapshots).
- [Update an existing reference installation](installations.md#update-a-reference-installation).
- [Prepare and publish an authorized release](releasing.md).
- [Understand generated identity, metadata, and bootstrap files](packaging.md).

<a id="source-layout"></a> <a id="installed-pack-identity"></a> <a id="maintained-resources"></a> <a id="project-metadata"></a> <a id="native-bootstrap-and-terminal-ownership"></a>

Source layout, identity, resource metadata, and bootstrap contracts are maintained in [packaging](packaging.md).

<a id="editable-installation-defaults"></a> <a id="existing-reference-installations"></a>

Installation policies and existing-instance updates are maintained in [installation maintenance](installations.md).

<a id="local-builds"></a> <a id="release-procedure"></a> <a id="ci-maintenance"></a>

Use the build procedures above for local exports and [release preparation](releasing.md) for automation and publication.

<a id="copycat-renderer"></a> <a id="terrain-and-rendering-mods"></a> <a id="distant-horizons-updates"></a> <a id="generation-profiles"></a> <a id="dependency-updates"></a>

Integration-specific update constraints belong to [dependency and patch maintenance](patches.md) and the [world-runtime adoption contract](world-runtime.md).

<a id="server-webmap"></a>

Use [server webmap setup](../server.md#webmap) and the [BlueMap integration reference](compatibility.md#bluemap-model-parsing) for map operations and renderer limits.
