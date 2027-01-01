# Maintain an installed pack

Use this guide when an authorized operation must update an existing reference installation or test a local candidate. Building source does not update an installation. Stop the affected game first and preserve worlds, player data, book contents, settings, access lists, LODs, and recovery records.

## Update a reference installation

1. Verify the target published distribution and its checksum. Read its migration notes and select the complete matching dependency set.
2. Stop the client or server cleanly. Review local edits and retain a usable backup before changing managed content or launcher files.
3. Stage the verified consumer `release.json`, content-addressed assets, and generated launcher files together outside the playing installation. Retain the previous consumer and launcher files before replacing them.
4. Preview installation of that exact release and reconcile managed-file conflicts and any seed-to-managed changes. Conflict arguments name release destinations such as `config/example.toml`, without `game/` or `.minecraft/` prefixes. Use only decisions for conflicts present in this preview; do not repeat stale replacement arguments after they have been resolved.
5. Install the reviewed release through empack, then align its consumer payload and launcher files. Prism keeps the consumer under `.minecraft/.empack-consumer/`; server references keep it at the instance root's `.empack-consumer/`. Preserve local Java executable paths, heap/argument preferences, and other host settings. Do not extract an archive indiscriminately over the installation.
6. Prepare through the matching bootstrap and check the installed identity, managed content, overrides, and pending work. Repeat preparation to confirm that the settled installation needs no changes before starting normally. After an affected native config writer runs, repeat the check described in [installation policies](authoring.md#installation-file-policies).

`empack instance install` selects an exact local release and updates owned game content/state. `instance ensure` installs an initial release or repairs the active one; it does not revert a completed update. Updating publisher channels is another explicit workflow. The [bootstrap contract](packaging.md#reference-bootstrap) explains why installing game content alone cannot replace launcher metadata.

Use `empack pending list` and `pending show` to inspect unfinished operations, then `pending resume` or `pending discard` as appropriate. Discarding a saved recipe does not imply that downloads, installed effects, or recovery data were rolled back. A completed preparation should have no pending managed changes or downloads. Inspect uncertain writes before retrying.

No update authorizes a world reset, generation-marker edit, or deletion of DH data. [Server updates](../server.md#updates) cover saved worlds and SQLite/WAL handling. Reimport a complete current reference layout when old bootstrap schemas are incompatible, carrying over only deliberately retained local files.

## Empack engine updates

Keep the generated bootstrap JAR and its invocation's exact engine version aligned with the build tool selected by CI. The consumer recipe's minimum engine is a separate format requirement: a schema-2 recipe can retain `>=0.8.4-beta` while its launcher selects the exact engine pinned by that distribution. Do not rewrite that native minimum to imitate the launcher pin. Updating source or CI does not replace an installed instance's bootstrap, invocation, or active recipe; those require a separately selected stopped-instance update.

Empack 0.8.9 writes operational journal schema 6, which 0.8.8 refuses. Use a compatible engine for inspection and recovery of that state, and preserve its journals and required before-images. An older executable is not an automatic rollback route for newer state. Do not change a persistent installation's state directory or association to hide unfinished work. New disposable qualification fixtures should use an explicit task-local `--state-dir` or `EMPACK_STATE_DIR`; this keeps their operational records separate from personal installations. Keep exported Prism preparation arguments in their generated form: its command-repair check validates that shape. For an isolated Prism fixture, use `EMPACK_STATE_DIR` in the invocation environment or its supported dotenv file rather than inserting arguments into `prepare.json`.

Empack 0.8.11-beta.1 includes Windows Prism Java-path binding, quoted-argument preservation, and preservation of ordinary Prism UI settings. Rebuild complete exports rather than replacing only the bootstrap JAR. Managed preparation can update the selected Java command and request a relaunch; preserve host Java preferences and do not treat a successful bootstrap process check as a full Windows game launch.

Prism keeps instance settings in memory while its launcher process is open. Before changing JVM arguments or generated commands outside Prism, close that launcher normally or use its supported settings controls. Reopen it, then verify the effective Java executable, heap, and arguments on the next launch; a changed file alone does not prove that Prism used it. Preserve other instances and unrelated preferences.

Empack 0.8.10 previews dependency updates unless `--apply` is supplied. Routine unchanged entries stay hidden unless `--held` is requested; an incomplete preview can still contain useful findings and returns a failing status. Removing a manifest root and running `sync` still retains its locked content, with an explicit-removal hint. Use the native removal operation when retiring that content. Release preferences and compatibility holds are maintained in [dependency selection](patches.md#dependency-selection).

## Preserve editable defaults

[Installation policies](authoring.md#installation-file-policies) own managed/seed decisions; `empack.bindings.yml` encodes them. Managed updates still refuse conflicting edits. A seed supplies a missing file or fresh-install default rather than replacing a saved preference.

The icon, `options.txt`, and shader-option TXT files are seeded. Prism can rewrite the game-root icon. If a visual pack filename changes, update only its corresponding saved resource-pack ID during an authorized stopped-client update. Preserve the list's order and all other options. Native world/team progress is separate from the managed FTB definitions and frozen Questlog resources.

Prism's templates set a 512 MiB initial and 12 GiB maximum heap with Java 21 Generational ZGC. Dedicated servers seed `user_jvm_args.txt` with a 12 GiB maximum and use Java's default G1 unless the operator changes it. Keep launcher arguments and installation-specific settings local. [Server memory](../server.md#set-memory-and-measure-stalls) explains their use.

## Local candidate snapshots

When the pack pins local Skyweave and Compat builds, hosted validation checks documents, script tests, and matching pins across the pack, Replay Studio, and Shader Lab. It cannot assemble the pack from a clean public checkout. Verify both digests against each local file before building locally. Replace local pins with available distribution inputs and require a complete reference build before release.

For a separately authorized trial, freeze each reviewed candidate under the ignored `.local-artifacts/` directory. Put its content hash in the filename and declare a project-relative source:

```yaml
# Fragment of an existing dependency entry; retain its type and side.
source:
  kind: local
  path: .local-artifacts/candidate-with-content-hash.jar
```

The example path is a placeholder for an existing verified file. Reconcile through `empack sync --materialize --yes`; do not overwrite installed JARs afterward. Keeping a frozen source prevents a later compiler run from replacing the selected bytes implicitly.

Select a coherent library/consumer set and preserve placement on both sides. Shader Lab accepts an explicit `--runner` candidate; Studio derives parent intent and its declared overrides. Check their outputs against the same assembly. For a public distribution, replace local inputs with verified published URLs/digests and align the runner before exporting.

Use the original DEV/server pair for user playtests unless isolation is requested. Tool fixtures stay separate, disposable, and clearly attributed. Never publish a local-input manifest or install changed generation into an existing play save as an incidental step.

## Generation and renderer updates

Both templates select `skyweave:islands` for new worlds and leave the seed blank. Use a fresh save for revision 95. Retain the original artifacts, settings, dimensions, and markers with older saves. Preserve `level.dat`, `skyweave-islands.json`, and the DH identity when copying a revision 95 world.

Keep DH, Compat, Iris, and shader inputs within their supported integration boundaries. DH 3.4 replaces the exact-3.3.3 Polygon Fix addon; remove that managed addon through empack. This update accepts native DH settings reset and LOD regeneration, without changing Minecraft worlds or generation identity. Preserve installation-specific identities and explicit cache-isolation choices; selecting a different key does not migrate old cache content. SeedGen is excluded from the distributed setup. [World-runtime adoption](world-runtime.md#candidate-and-release-gates) and [patch maintenance](patches.md) own the affected checks.
