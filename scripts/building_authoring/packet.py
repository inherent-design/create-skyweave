"""Bounded, reusable sessions for an already prepared, task-owned native bench.

Native case adapters own actions and clean-state measurements. This runner checks
their exact contract and retains refusals; a host result alone is not gameplay proof.
"""
import fcntl
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import secrets
import selectors
import shutil
import stat
import subprocess
import time

from .environment import digest


def _evidence_bytes(root):
    sizes = {}
    for path in root.rglob('*'):
        try:
            entry = path.lstat()
        except FileNotFoundError:
            # Native JSON publishers rename their temporary into the complete response.
            # Measure that replacement, including when this walk has not listed it yet.
            if not path.name.endswith('.json.tmp'):
                raise
            path = path.with_name(path.name[:-4])
            entry = path.lstat()
            if not stat.S_ISREG(entry.st_mode):
                raise ValueError(f'Atomic evidence replacement is not a regular JSON file: {path}')
        if stat.S_ISREG(entry.st_mode):
            sizes[path] = entry.st_size
    return sum(sizes.values())


def _json(path):
    return json.loads(path.read_text())


def _owned(root, name):
    relative = Path(name)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError(f'Packet path must stay in the owned bench: {name}')
    path = root / relative
    if not path.resolve().is_relative_to(root):
        raise ValueError(f'Packet path escapes the owned bench: {name}')
    return path


def _write(path, value):
    with path.open('x') as output:
        json.dump(value, output, indent=2)
        output.write('\n')


def _same_state(observed, expected):
    # Python considers False == 0; those are distinct native measurements.
    return json.dumps(observed, sort_keys=True) == json.dumps(expected, sort_keys=True)


def _absent_process(record):
    pid = record.get('pid')
    if pid is None:
        return
    if type(pid) is not int or pid <= 0:
        raise ValueError('Invalid previous native process identity')
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return
    except PermissionError:
        # A protected PID is present; the same positive birth proof below is required.
        pass
    ended = record.get('ended')
    if (record.get('retired') is True and type(record.get('exit')) is int
            and type(ended) in (int, float) and math.isfinite(ended) and ended > 0):
        try:
            # Native ps reports whole seconds. Admit only a clearly newer process,
            # never a matching/ambiguous birth or an unproved terminal record.
            birth = subprocess.check_output(['ps', '-p', str(pid), '-o', 'lstart='],
                                            env={**os.environ, 'LC_ALL': 'C', 'TZ': 'UTC'},
                                            text=True, stderr=subprocess.DEVNULL, timeout=2)
            started = datetime.strptime(birth.strip(), '%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).timestamp()
            if started > ended + 1:
                return
        except (OSError, ValueError, OverflowError, subprocess.SubprocessError):
            pass
    raise RuntimeError('The prior native process is still present; inspect it before relaunch')


def _plan(value):
    if value.get('schemaVersion') != 1 or not isinstance(value.get('cases'), list) or not value['cases']:
        raise ValueError('Packet plan needs schemaVersion=1 and a nonempty case list')
    if len(value['cases']) > 64:
        raise ValueError('Split a packet larger than 64 cases into smaller sweeps')
    for case in value['cases']:
        if not isinstance(case.get('id'), str) or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,79}', case['id']):
            raise ValueError('Each packet case needs a stable short id')
        for field in ('baseline', 'reset'):
            if not isinstance(case.get(field), dict) or not case[field]:
                raise ValueError(f'{case["id"]}: declare actual {field} postconditions')
        if not isinstance(case.get('checks'), list) or not case['checks'] or not all(isinstance(c, str) and c for c in case['checks']) or len(set(case['checks'])) != len(case['checks']):
            raise ValueError(f'{case["id"]}: declare the measured outcome checks')
    return value


def verify_report(plan, report, *, session_id, plan_sha256, native_pid):
    """Check identity/order, independent action outcomes and measured reset state."""
    if not isinstance(report, dict) or (report.get('schemaVersion'), report.get('sessionId'), report.get('planSha256'), report.get('pid')) != (1, session_id, plan_sha256, native_pid):
        raise ValueError('Packet result belongs to another session, input, or native process')
    rows = report.get('cases')
    if not isinstance(rows, list) or len(rows) != len(plan['cases']):
        raise ValueError('Packet result must account for every planned case, including not-run cases')
    failed, blocked = False, False
    for ordinal, (case, row) in enumerate(zip(plan['cases'], rows)):
        if not isinstance(row, dict):
            raise ValueError('Each native case result must be a structured record')
        if row.get('ordinal') != ordinal or row.get('id') != case['id']:
            raise ValueError('Packet case order/identity differs from its plan')
        if blocked:
            if row.get('status') != 'not_run':
                raise ValueError('Packet continued after an unclean case boundary')
            continue
        if row.get('status') == 'blocked' and row.get('actionStarted') is False and isinstance(row.get('error'), str) and row['error']:
            # Native preflight may fail after observing a clean baseline but before starting the action.
            blocked = failed = True
            continue
        if not _same_state(row.get('baseline'), case['baseline']):
            if row.get('status') != 'blocked' or row.get('actionStarted') is not False:
                raise ValueError('Dirty baseline must refuse before its native action')
            blocked = failed = True
            continue
        if row.get('status') == 'error':
            checks, unavailable = row.get('checks', {}), row.get('checksUnavailable')
            if (row.get('actionStarted') is not True or not isinstance(row.get('error'), str) or not row['error']
                    or not isinstance(checks, dict) or not all(type(v) is bool for v in checks.values())
                    or not isinstance(unavailable, list) or not all(isinstance(k, str) for k in unavailable)
                    or len(set(unavailable)) != len(unavailable) or set(checks) & set(unavailable)
                    or set(checks) | set(unavailable) != set(case['checks'])):
                raise ValueError('Native error must preserve measured checks and explicitly name unavailable outcomes')
            # A fatal observer/action error establishes neither a clean reset nor a product failure.
            # Retain the partial facts; no later action can be admitted from this boundary.
            blocked = failed = True
            continue
        checks = row.get('checks')
        if not isinstance(checks, dict) or set(checks) != set(case['checks']) or not all(type(v) is bool for v in checks.values()):
            raise ValueError('Packet outcome checks are missing, extra, or not measured booleans')
        good = all(checks.values())
        if row.get('status') != ('pass' if good else 'fail') or row.get('actionStarted') is not True:
            raise ValueError('Packet status differs from its actual action outcomes')
        failed |= not good
        if not _same_state(row.get('reset'), case['reset']):
            blocked = failed = True
    return {'passed': not failed, 'clean': not blocked,
            'state': 'blocked' if blocked else 'failed' if failed else 'passed'}


def run_packet(root, marker):
    """Reuse a bench without erasing worlds, old results, or process evidence."""
    if marker.get('interactive'):
        raise ValueError('Interactive workshops and qualifying packet sessions are distinct modes')
    root = Path(root).resolve(strict=True)
    with (root / '.building-authoring-run.lock').open('a+b') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError('The authoring bench already has an active launcher') from error
        return _run_locked(root, marker)


def _run_locked(root, marker):
    expected = marker.get('stagedFiles', {})
    if not isinstance(expected, dict) or not {'launch.json', 'packet-plan.json'} <= expected.keys():
        raise ValueError('Packet admission must bind the launch command and plan digests')
    for name, checksum in expected.items():
        if digest(_owned(root, name)) != checksum:
            raise ValueError(f'Staged packet input changed: {name}')
    for directory in ('mods', 'resourcepacks', 'shaderpacks'):
        folder = _owned(root, directory)
        actual = {p.relative_to(root).as_posix() for p in folder.rglob('*') if p.is_file()} if folder.exists() else set()
        declared = {name for name in expected if Path(name).parts[0] == directory}
        if actual != declared:
            raise ValueError(f'Packet input set differs from its admitted {directory}: {sorted(actual ^ declared)}')
    plan_path = root / 'packet-plan.json'
    if plan_path.stat().st_size > 64 * 1024:
        raise ValueError('Packet plan exceeds the native 64 KiB limit')
    plan = _plan(_json(plan_path))
    command = _json(root / 'launch.json')
    if not isinstance(command, list) or not command or not all(isinstance(v, str) and v for v in command):
        raise ValueError('Native launch must be an explicit argument array')
    limits = marker.get('packetLimits', {})
    if not isinstance(limits, dict):
        raise ValueError('Packet limits must be a named object')
    unknown_limits = set(limits) - {'timeoutSeconds', 'evidenceMiB', 'caseEvidenceMiB', 'freeMiB'}
    if unknown_limits:
        raise ValueError(f'Unknown packet limit fields: {sorted(unknown_limits)}; use timeoutSeconds, evidenceMiB, caseEvidenceMiB, or freeMiB')
    timeout = limits.get('timeoutSeconds', 600)
    budget = limits.get('evidenceMiB', 256) * 1024 * 1024
    case_budget = limits.get('caseEvidenceMiB', 64) * 1024 * 1024
    reserve = limits.get('freeMiB', 3072) * 1024 * 1024
    if any(type(v) not in (int, float) for v in (timeout, budget, case_budget, reserve)) or not 1 <= timeout <= 1800 or not 1024 <= budget <= 256 * 1024 * 1024 or not 1 <= case_budget <= 64 * 1024 * 1024 or reserve < 0:
        raise ValueError('Packet limits exceed the bounded runner contract')
    if shutil.disk_usage(root).free < reserve + budget:
        raise RuntimeError('Insufficient headroom for the packet reserve and evidence budget')
    legacy = root / 'run-pid.json'
    if legacy.exists():
        _absent_process(_json(legacy))
    history = _owned(root, 'packet-sessions')
    if history.is_symlink():
        raise ValueError('Packet history must be an owned directory, not a symlink')
    history.mkdir(exist_ok=True)
    for prior in sorted(history.iterdir()):
        if not prior.is_dir() or prior.is_symlink():
            raise ValueError('Unexpected entry in packet session history')
        completed = prior / 'run-result.json'
        if not completed.exists():
            raise RuntimeError(f'Unsettled prior packet session; inspect {prior.name} before relaunch')
        if not _json(completed).get('retired'):
            raise RuntimeError(f'Prior packet process is not settled: {prior.name}')
        _absent_process(_json(completed))
    number = max((int(p.name) for p in history.iterdir() if p.name.isdigit()), default=0) + 1
    session = history / f'{number:04d}'
    request = {'schemaVersion': 1, 'sessionId': secrets.token_hex(16), 'planSha256': digest(plan_path),
               'sessionDirectory': str(session), 'plan': plan, 'stagedFiles': dict(expected)}
    if len((json.dumps(request, indent=2) + '\n').encode('utf-8')) > 128 * 1024:
        raise ValueError('Packet request and verified cohort manifest exceed the native 128 KiB limit')
    session.mkdir()
    _write(session / 'request.json', request)
    environment = dict(os.environ, SKYWEAVE_PACKET_REQUEST=str(session / 'request.json'))
    record = {'schemaVersion': 1, 'sessionId': request['sessionId'], 'planSha256': request['planSha256'],
              'command': command, 'started': time.time(), 'passed': False, 'retired': False}
    try:
        process = subprocess.Popen(command, cwd=root, env=environment, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except OSError as error:
        record.update(ended=time.time(), retired=True, refusal=f'launch: {error}')
        _write(session / 'run-result.json', record)
        raise
    record['pid'] = process.pid
    reason = None
    started = time.monotonic()
    try:
        _write(session / 'run-pid.json', record)
        with selectors.DefaultSelector() as selector, (session / 'native.log').open('xb') as log:
            selector.register(process.stdout, selectors.EVENT_READ)
            while process.poll() is None or selector.get_map():
                for key, _ in selector.select(timeout=0.1):
                    chunk = os.read(key.fd, 16384)
                    if chunk:
                        log.write(chunk)
                        log.flush()
                    else:
                        selector.unregister(key.fileobj)
                total = _evidence_bytes(session)
                case_totals = [_evidence_bytes(session / 'cases' / f'{i:04d}')
                               for i in range(len(plan['cases']))]
                if total >= budget or any(size >= case_budget for size in case_totals) or shutil.disk_usage(root).free < reserve:
                    reason = 'capacity'
                elif time.monotonic() - started >= timeout:
                    reason = 'timeout'
                if reason:
                    break
    except BaseException:
        reason = 'interrupted'
        raise
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=20)
            except subprocess.TimeoutExpired:
                reason = 'process_not_retired'
        process.stdout.close()
        record.update(exit=process.poll(), ended=time.time(), retired=process.poll() is not None, refusal=reason)
        if reason is None and record['exit'] == 0:
            try:
                report = _json(session / 'native-result.json')
                record.update(verify_report(plan, report, session_id=request['sessionId'], plan_sha256=request['planSha256'], native_pid=process.pid))
            except (OSError, ValueError, TypeError) as error:
                record['refusal'] = str(error)
        record['evidenceBytes'] = _evidence_bytes(session)
        _write(session / 'run-result.json', record)
    if not record['passed']:
        raise RuntimeError(f'Packet did not pass; inspect {session.relative_to(root)}/run-result.json')
    return record
