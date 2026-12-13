# Troubleshoot a launch or update

Start with the first failed action in the launcher or server log. Preparation installs or checks pack files before Minecraft starts; a failure there is different from a game-loading error or a crash after joining a world.

## Preparation does not complete

Keep `.empack-tools/`, the consumer payload, and the generated launcher commands from the same reference distribution. Confirm Java 21 is selected and first installation has network access. Reimport a complete distribution if those files are missing rather than mixing launcher files from different releases.

On Windows, managed preparation can bind Prism’s selected Java executable and request one relaunch. Relaunch the same instance after that message; selecting a different Java executable later can require another binding update. Keep the complete current distribution’s bootstrap, invocation files, and launcher commands together.

The bootstrap selects the exact engine requested by the distribution. Adding a different empack version to `PATH` does not change that selection. If acquisition or cache publication fails, include the bootstrap message and both paths in the report; it does not establish a Minecraft, mod, or world failure.

A supported advanced workaround is a matching official `empack.exe` on Windows, or `empack` on macOS/Linux, beside `.empack-tools/empack-bootstrap.jar`. Obtain the exact version and platform from the [official releases](https://github.com/inherent-design/empack/releases), verify its published digest, and retain the normal preparation and wrapper commands. This avoids cache acquisition; it does not bypass version/protocol checks or guarantee a remedy for every filesystem failure.

If installation reports **Preparing instance files** without an error, let that operation finish. The first install may need to download and verify many files before Minecraft opens. If it exits or stops making progress, retain the complete log and reported exit code rather than repeatedly starting overlapping preparations.

### Prism rejects normal saved UI settings

Empack 0.8.10-beta.6 can report **Prism settings are not a supported managed configuration** after Prism saves ordinary column-layout keys. The upstream parser rejects those unrelated keys before repairing the managed wrapper. Keep your settings; this message does not indicate damaged game content or a world failure.

For a macOS instance whose Wrapper command still matches the exported `"$INST_JAVA"` command, the supported temporary route is to remove only `--repair-prism-wrapper` from that instance’s Prelaunch command. Keep the new bootstrap JAR, invocation files, engine selection, and Wrapper command unchanged. This omits optional wrapper repair while retaining native preparation and runtime checks; it is not a Windows workaround. Use a complete corrected public export when available, rather than deleting UI settings or replacing only one bootstrap component.

## A managed file has local changes

Inspect the named file and compare the local values with the target release. Keep a deliberate preference with the supported preserve option, accept the pack version only when intended, or prepare a reviewed merge. Replacing every conflicted file can erase local decisions; changing ownership to silence a conflict can prevent later pack fixes from arriving.

[Installation maintenance](developers/installations.md#update-a-reference-installation) explains the exact consumer workflow and conflict choices. Stop the affected client or server before an update and keep its world, preferences, and recovery data.

## Minecraft starts and then fails

Check the installed pack version and ensure client/server versions match. Include the first relevant exception and crash report, Java and operating system, the action that failed, and any changed mods, configuration, or shaders. A warning on its own is not proof of the cause; preserve the surrounding failure rather than removing mods at random.

Use [graphics checks](graphics.md#missing-distant-terrain) for rendering and distant-terrain problems, [death and recovery](getting-started.md#death-and-recovery) for a missing grave, or [server maintenance](server.md#updates) for saved-world updates. Do not delete worlds, dimension folders, or DH databases as a general repair step.

## Report an unresolved problem

[Open an issue](https://github.com/inherent-design/create-skyweave/issues) with the installed release, platform, failed action, relevant log, and what changed before the failure. Include `hs_err_pid*.log` for a JVM crash. Remove credentials, access tokens, authenticated URLs, and private server data before sharing.
