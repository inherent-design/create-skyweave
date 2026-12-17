# Native input collector

`KeybindAudit.java` is a disposable NeoForge 1.21.1 client probe. It reads registered mappings after the title screen and resource reload settle, reads loaded IPN/libIPN and EMI bindings through their delivered interfaces, writes `input-capture.json`, and exits. It creates no world and exercises no gameplay or keyboard dispatch. Keep it outside installable pack outputs.

Compile `KeybindAudit.java` with Java 21 against the matching named Minecraft/NeoForge classpath plus the exact staged pack JARs. The collector intentionally requires the pack's IPN/libIPN and EMI interfaces; it is not an optional production adapter. Review those calls on dependency updates. The JSON conversion call for Kotlin serialization is reflective so compilation does not require extracting a second copy of its bundled runtime.

Package the compiled class under this disposable metadata:

```toml
modLoader="javafml"
loaderVersion="[4,)"
license="Apache-2.0"
[[mods]]
modId="keybind_audit"
version="1"
displayName="Disposable input audit"
```

Use an owned disposable fixture, reusing an existing stopped bench when available, materialized from the exact Prism reference recipe and its SHA-256 admission. Copy all selected configuration, options, resources and packaged gameplay JARs. Add the probe only to that fixture, create its required `.input-audit` marker, and use a matching prepared client bootstrap. The recorded audit used the sibling Compat project's existing `tools/client_bootstrap.py` with gameplay classes/resources excluded, rather than adding another production launcher. Retain the recipe, bootstrap qualification, launch artifact digests and collector result together. This does not qualify a production Prism launch.

Acquire re:desktop immediately before the visible client launch and release it after the process exits. Use one bounded title-only client, shaders off, no account/server connection, and a verified clean Connector input when the named development bootstrap needs one. Size the heap for the exact pack and measured host headroom; an older small-heap fixture does not establish that a later full pack can load within that limit. Do not point the game directory at a personal instance. A native failure or incomplete custom capture must not be used to refresh the index.

Record an artifact map whose keys are staged JAR basenames and whose values are their SHA-256 digests. From the pack repository root, run the following commands, replacing both `/path/to` placeholders with those existing files:

```sh
python3 scripts/audit-keybinds.py --capture /path/to/input-capture.json --artifacts /path/to/artifacts.json
python3 scripts/audit-keybinds.py --check
python3 -m unittest discover -s tests -p test_keybind_audit.py
```

The first command writes the source-bound [snapshot](../../docs/developers/input-bindings.json) and [inventory](../../docs/developers/keybind-inventory.md). The check is read-only and fails when listed authored inputs change or the generated inventory is edited. It also rejects known native/OS shortcut reservations in authored native mappings; the [platform boundaries](../../docs/developers/input-remap.md#platform-shortcut-boundaries) distinguish those from contextual application conventions. This bounded guard does not inspect arbitrary custom dispatchers or qualify physical event delivery on every OS. The sanitized registration snapshot is tracked alongside the inventory; keep personal/runtime captures private. It does not discover every future custom dispatcher or prove action priority. Review the maintained [input ownership contract](../../docs/developers/keybinds.md), raw/contextual interaction coverage, and relevant native action tests before accepting a control change.

Historical post-fix captures retain their original inputs and scope. The retired Punchy/Moves probe is not part of the current collector; retain useful evidence without treating it as a current runtime contract. Neither fixture markers nor probe JARs belong in an exported modpack.
