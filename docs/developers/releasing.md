# Prepare and publish a release

Use this procedure to turn reviewed source into a verified distribution. Building, pushing Main, publishing, and updating an installation have separate effects and require the corresponding task authorization.

## Establish the release candidate

Review the source diff, dependency and patch changes, configuration ownership, and affected verification. Preserve held upgrades and unrelated work. An admitted provider version, a successful build, and a working player journey establish different things; use [patch maintenance](patches.md) and the domain guides to identify the required checks.

Publish a required first-party dependency before selecting its public files in the pack. Download and verify those files, then update Root, Replay Studio, and Shader Lab together where they consume that artifact. A manifest pointing at an ignored local candidate cannot establish public or clean-clone delivery.

Set `pack.version` in `empack.yml`, reconcile with empack, and inspect the resulting lock and placements. Archive the previous summary under `docs/releases/`, write `docs/RELEASE_NOTES.md` for the candidate, and describe actual changes, defaults, removals, update actions, and limits. Local testing or a world reset performed for one operator is not a release-wide migration.

## Check the changed behavior

Choose checks for the changed source owner and preserve the evidence needed to review the result. [Pack verification](verification.md) records tested subjects and limitations, rather than a blanket compatibility approval.

- **Configuration:** check side placement and managed/seed policy. For a new or changed native writer, exercise first load, a no-value-change save, and repeated launcher preparation after native writes. A server-synchronized configuration may need distribution on both sides; its filename is not evidence of client exclusion.
- **Integration:** check the affected admission, opt-out, authority, saved-content, and lifecycle contracts. Reuse unchanged controls at their actual scope; do not repeat an unrelated full gameplay matrix.
- **Launcher or bootstrap:** exercise the affected platform's command quoting, first acquisition, preparation, process handoff, and restart. A warm local engine cache does not test a recipient's first download, and a macOS launch does not establish Windows command parsing.
- **Resources and packaging:** regenerate through the source owners, compare output and attribution, and inspect the archived payload rather than only the working directory.

Retain failures and partial results. If a write or publication may have completed, inspect its recorded state before retrying; do not start a second release or replace published bytes to clear an uncertain outcome.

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

These commands acquire inputs and write exports; they do not publish. The tag argument validates the manifest version and stamps Resource Patches without creating a Git tag. Studio retains its independent consumer version and the exact prepared parent Resource Patches JAR.

Inspect all four distributions for archive integrity, duplicate entries, dependency digests, side placement, installation policy, shaders, release identity, bootstrap assets, and attribution. Exclude worlds, credentials, probes, obsolete JARs, and host-specific inputs. [Packaging](packaging.md#export-validation) defines the identity checks.

The `.mrpack` supports compatible launchers but does not establish eligibility for hosting on Modrinth. The explicit Ponder Maven URL needs download-domain review before such an upload; GitHub is the maintained publication route.

## Commit the reviewed source

Use useful Conventional Commits for content changes, then generate history with the selected git-cliff tool and `cliff.toml`:

```sh
git-cliff --tag "v$release_version" --output CHANGELOG.md
```

Inspect the new section and preserve published history. Format the generated Markdown before committing release bookkeeping as `chore(release): <version>`; a generated file is not exempt from formatting checks. Keep content changes out of the version-only commit.

When authorized, push Main and wait for its required validation. Source checks exercise their stated subjects; they do not update a published release or an installed instance.

## Publish and verify public files

Create and push the tag matching the reviewed manifest version. The release workflow checks that identity, builds the selected playable profiles and Studio, stages only their chosen artifacts, uploads through a draft, and publishes after successful uploads. Do not substitute an older output or silently replace released files.

Wait for validation and release jobs to finish. Download the public files and verify `SHA256SUMS`, archive integrity, critical payloads, and loader requirements. Check anonymous availability as well as authenticated release metadata; a draft or uploaded asset is not yet a public delivery.

Only then announce the verified release or perform a separately authorized [installation update](installations.md). Keep consumer payloads, content-addressed assets, bootstrap invocations, and installed content coherent, preserving worlds and local preferences.

<a id="maintain-release-automation"></a>

## Maintain the automation

`.github/workflows/validate.yml` and `release.yml` select the same empack engine, Java toolchain, and playable profiles. `.github/scripts/empack-ci.py` verifies the engine against its GitHub asset digest, materializes the root lock, checks the build explanation, invokes the shared wrapper, derives Studio, and stages four outputs with one checksum manifest.

The release workflow fetches history and appends git-cliff's tagged section to the authored summary in a temporary notes file. It does not hand-maintain another changelog. Web workflows check or dry-run the Atlas separately; they do not deploy it or add it to game distributions.

When changing this route, preserve tag/version agreement, exact bootstrap/engine selection, side and ownership checks, Studio's parent-byte check, safe output names, and upload failure handling. Recheck operator-file preservation if the engine changes installation behavior; [packaging](packaging.md#reference-bootstrap) owns the launcher contract.
