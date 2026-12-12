# Prepare and publish a release

Use this procedure to turn reviewed source into a verified distribution. Preparing files, pushing Main, publishing a tag/release, and updating installed instances are separate actions. Perform only the actions selected by the owner.

## Prepare the source

1. Review changes since the latest published tag, the [dependency exceptions](patches.md#dependency-selection), and affected runtime evidence. Source/API inspection does not replace a changed integration's behavior checks.
2. Set the intended `pack.version` in `empack.yml`. Reconcile through empack and inspect the selected files, digests, placement, and installation policies. Keep the manifest, lock, and Shader Lab/Studio inputs coherent.
3. Archive the previous published summary under `docs/releases/`. Write `docs/RELEASE_NOTES.md` for the proposed version with concrete changes, defaults, removals, migrations, and user actions. Design notes and local operations are not shipped gameplay.
4. Run the affected tests and generators. For changed dependencies, complete the [native configuration round trip](authoring.md#installation-file-policies) before release: first load, no-value-change save, and repeated launcher preparation after native writes. Record exact subjects, commands, outcomes, and limitations with the [verification owner](verification.md). Update decisions only when policy changes.

Prefer provider selection; retain an exact author override only for a documented compatibility, metadata, resolution, or acquisition problem. Publishing an adapter precedes promoting its public URL/digests into the pack. Do not release local candidate sources or silently broaden a runtime range.

## Build release-mode artifacts

From the repository root with the [build tools](build.md#prepare-the-tools) available:

```sh
release_version=$(python3 -c 'import yaml; print(yaml.safe_load(open("empack.yml"))["pack"]["version"])')
empack sync --materialize --yes
python3 tools/shader-lab/build.py
python3 scripts/build-pack.py --profile prism --profile modrinth --profile server --release-tag "v$release_version"
python3 tools/replay-studio/build.py --release-tag "v$release_version"
python3 tools/replay-studio/build.py --check --release-tag "v$release_version"
```

These commands acquire inputs and write exports; they do not publish. The tag argument validates the manifest version and stamps the pack identity without creating a Git tag. Studio retains its independent consumer version and the exact parent Resource Patches JAR.

Inspect all four distributions: CRC and duplicate entries, exact dependencies, side placement, shaders/presets, managed/seed policy, bootstrap assets, release identity, attribution, and absence of worlds, personal files, probes, and obsolete JARs. [Packaging](packaging.md#export-validation) defines the identity checks. Use the actual archived payload rather than inferring correctness from a clean source directory.

The `.mrpack` format supports compatible launchers but does not establish eligibility for hosting on Modrinth. The explicit Ponder Maven URL requires download-domain review before such an upload. GitHub is the maintained publication route.

## Commit and review the candidate

When commit/push is authorized, commit the reviewed content with useful conventional subjects. Generate history with the repository's `cliff.toml` and the workflow-selected git-cliff tool:

```sh
git-cliff --tag "v$release_version" --output CHANGELOG.md
```

Review the output. Commit release bookkeeping as `chore(release): <version>` without hiding unrelated features in that commit. Push Main and wait for its required validation. A passing build proves its exercised subjects, not full gameplay, GPU behavior, or an installation update.

## Publish when authorized

Create and push only the tag matching the reviewed manifest version. The release workflow rejects a mismatch, rebuilds the selected profiles and Studio, stages their outputs, and publishes through a draft after successful uploads. Do not replace already published bytes silently.

Wait for validation and release jobs to finish. Download the actual hosted assets and verify `SHA256SUMS`; inspect critical payloads and loader declarations before announcing availability. Published hashes identify delivered bytes. A local rebuild is not a substitute for this download check.

Updating an installed client/server remains a separately selected, stopped-instance operation. Follow [installation maintenance](installations.md) rather than treating publication as rollout authority.

## Maintain release automation

`.github/workflows/validate.yml` and `release.yml` select the same empack engine, Java toolchain, and default playable profiles. They pin actions and install the Python build dependencies. The web workflows validate/build the Atlas separately; they do not put it in the game payload or deploy it automatically.

`.github/scripts/empack-ci.py` verifies the engine against GitHub's asset digest, materializes the root lock, checks schema-2 build explanations, calls the shared build wrapper, and derives/checks Studio. Only selected regular artifacts under `dist/` enter staging. Filenames are normalized, case-insensitive collisions and unsafe paths are rejected, and one `SHA256SUMS` covers all four outputs.

The release checkout fetches full history. The pinned git-cliff action generates the current tagged section, appends it to the authored player summary in a temporary file, and passes it through `EMPACK_RELEASE_NOTES` to `--notes-file`. git-cliff is a separate tool, not an empack subcommand. Checkout credentials are not persisted.

When refreshing the scaffold, retain exact engine/bootstrap agreement, tag/version checks, identity validation, resource preparation, side/policy handling, Studio's parent-byte check, and stage/upload refusal rules. Define the server JVM seed once, with explicit `seed` policy; a changed default applies only to missing files or fresh installs. Recheck operator-byte preservation through actual install/repair/update when changing that engine contract. [Packaging](packaging.md#reference-bootstrap) owns launcher/process behavior; [verification](verification.md) records executed checks.
