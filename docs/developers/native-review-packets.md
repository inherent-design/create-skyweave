# Reusable native review packets

The building-authoring runner can execute numbered packet sessions in an **already prepared, task-owned bench**. This host transport preserves the directory and old evidence, checks inputs, bounds a run, and verifies structured results. It does not create a game installation or implement native station actions/reset. Each native adapter must independently qualify those behaviors; host tests with synthetic child reports are not Minecraft acceptance.

Run a prepared packet through the existing entry point:

```sh
python3 scripts/building-authoring.py run --root /path/to/owned-bench
```

Coordinate desktop access and current resource admission before a graphical run. Keep one live test Minecraft at a time; a per-directory file lock is not global desktop or host-resource admission. Personal installations and worlds are never benches.

## Prepare the adapter contract

The existing `building-authoring-fixture.json` marker selects `packet: true` and must not also select `interactive`. Its `stagedFiles` maps relative paths to exact SHA-256 values. Bind `launch.json`, `packet-plan.json`, the native adapter, and **every** file in `mods/`, `resourcepacks/`, and `shaderpacks/`; an extra or changed file refuses admission. Bind other relevant immutable configs/resources too. Input paths cannot escape the owned root. Do not use changing input hashes to bypass a failed outcome or alter a frozen product.

`launch.json` is an explicit argument array, not a shell string. Use the direct native process: its PID must match the result. A launcher wrapper exiting does not establish retirement of another JVM. The runner checks prior recorded processes and refuses unsettled sessions.

The following plan illustrates the protocol, not an implemented material adapter:

```json
{
  "schemaVersion": 1,
  "cases": [
    {
      "id": "material",
      "baseline": { "items": 0, "using": false },
      "checks": ["conserved"],
      "reset": { "items": 0, "using": false }
    }
  ]
}
```

Each case declares a stable ID, exact baseline/reset measurements and named boolean outcome checks. Repeating a case ID is allowed for A → B → A; ordinal identifies each execution. Native adapters own meaningful measurements, action driver, settling, timeout, cleanup and server completion. A counter, fixed wait or successful command is not proof of a clean fixture. Additional adapter parameters can accompany the contract, but cannot replace its measurements.

The runner creates `packet-sessions/0001/`, then later numbers without replacing earlier sessions. It passes `SKYWEAVE_PACKET_REQUEST` to the native process. That JSON contains `schemaVersion`, unique `sessionId`, exact `planSha256`, `sessionDirectory`, and `plan`. Capture case artifacts under `sessionDirectory/cases/0000/`, indexed by ordinal. The native adapter writes `native-result.json` in the session directory with:

- The exact request `sessionId`, `planSha256`, `schemaVersion: 1`, and its actual `pid`.
- One `cases` row per planned ordinal, in order, including cases not run after a refusal.
- Each executed row's `ordinal`, `id`, `actionStarted: true`, actual `baseline`, actual `checks`, actual `reset`, and `status: pass` or `fail` matching its outcome checks.

A dirty baseline must produce `status: blocked` and `actionStarted: false`; later rows must be `not_run`. A failed action can be followed by another independent case only when measured reset equals the declared clean state. A reset mismatch blocks all later actions, even if the action itself passed. Preserve the original failure before cleanup. Do not clear the suspected stale state merely to satisfy the next case.

For a fatal native action or observer error, use `status: error`, `actionStarted: true`, and a useful `error` string. Keep any measured boolean `checks`, and name every remaining planned check in `checksUnavailable`; the two sets must be disjoint and together account for all planned checks. Never invent `false` results or a clean reset for measurements that were unavailable. Retain any actual reset observation, and mark all later cases `not_run`. The host records this boundary as blocked, even when some checks passed. If preflight fails before the action, use `status: blocked`, `actionStarted: false`, and `error`; preserve a known baseline or explicitly describe its unavailability. These reports retain the primary cause rather than turning it into a missing-outcomes error. Historical reports remain unchanged.

## Bounds and outcomes

Historical PID numbers can be reused. A present prior PID still blocks relaunch unless its record proves a terminal exit and native `ps` proves the current process started more than one second after that recorded end. The one-second margin accounts for the native start-time output's precision. A permission-denied presence check also requires that same positive birth proof; it does not establish absence. Same/older births, unavailable or malformed start times, and unsettled records remain refusals. The runner never signals a process based on a historical PID or rewrites old results to clear this check.

Optional `packetLimits` in the marker defaults to `timeoutSeconds: 600`, `evidenceMiB: 256`, `caseEvidenceMiB: 64`, and `freeMiB: 3072`. Unknown field names refuse before launching; byte-unit aliases are not accepted. The host samples session/case output size and disk headroom while draining output. These are stop thresholds, not a filesystem quota or a guarantee that a native producer cannot overshoot between samples. Adapters must bound their own captures/logs. Forecast staging/build growth separately; these limits do not admit a launch with insufficient memory.

Native adapters may publish JSON by renaming `name.json.tmp` into `name.json`. If that rename happens during measurement, the host counts the regular published JSON once. Present temporary files still count, and other missing files or a missing/nonregular replacement remain errors. This applies to session, case, and final evidence measurements without changing their limits.

Timeout/capacity/interruption terminates only the newly owned child and retains its partial evidence. A child that does not terminate is recorded as unretired and prevents another session. The runner never signals an old or unrelated process. It does not erase worlds, old results or failed evidence to make relaunch work.

`run-result.json` separates actual exit/retirement from `passed`, `clean`, and the packet state. Missing, stale, wrong-process, reordered or incomplete reports cannot pass. A clean product failure remains failed; a dirty boundary is blocked. Inspect retained outcomes before changing inputs or retrying. An uncertain or unretired session requires reconciliation rather than automatic replacement.

Before using a new adapter for broader qualification, exercise a small heterogeneous sequence, repeated-case/order control, deliberately dirty refusal, partial failure, bounded capture and stopped same-directory relaunch. Retain actual source/cohort and native evidence. This host protocol alone establishes none of those gameplay/rendering claims.
