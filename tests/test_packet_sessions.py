"""Host transport checks only; fake child reports do not establish native reset."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from building_authoring.packet import _absent_process, _evidence_bytes, verify_report
from building_authoring.runner import run


CASE = {'id': 'material', 'baseline': {'items': 0, 'using': False},
        'checks': ['conserved'], 'reset': {'items': 0, 'using': False}}
PLAN = {'schemaVersion': 1, 'cases': [CASE, {**CASE, 'id': 'support'}, CASE]}


def report(plan=PLAN):
    return {'schemaVersion': 1, 'sessionId': 'session', 'planSha256': 'digest', 'pid': 123,
            'cases': [{'ordinal': i, 'id': c['id'], 'status': 'pass', 'actionStarted': True,
                       'baseline': copy.deepcopy(c['baseline']), 'checks': {k: True for k in c['checks']},
                       'reset': copy.deepcopy(c['reset'])} for i, c in enumerate(plan['cases'])]}


def verify(value):
    return verify_report(PLAN, value, session_id='session', plan_sha256='digest', native_pid=123)


CHILD = '''import json,os,pathlib
request=json.loads(pathlib.Path(os.environ['SKYWEAVE_PACKET_REQUEST']).read_text())
rows=[]
for i,case in enumerate(request['plan']['cases']):
 rows.append(dict(ordinal=i,id=case['id'],status='pass',actionStarted=True,baseline=case['baseline'],checks={k:True for k in case['checks']},reset=case['reset']))
out=dict(schemaVersion=1,sessionId=request['sessionId'],planSha256=request['planSha256'],pid=os.getpid(),cases=rows)
(pathlib.Path(request['sessionDirectory'])/'native-result.json').write_text(json.dumps(out))
'''


def fixture(root, program=CHILD):
    (root / 'mods').mkdir()
    (root / 'mods/observer.jar').write_bytes(b'fake host-transport test input; not a native artifact')
    (root / 'packet-plan.json').write_text(json.dumps(PLAN))
    (root / 'launch.json').write_text(json.dumps([sys.executable, '-c', program]))
    (root / 'world-sentinel').write_bytes(b'world and player contents retained')
    marker = {'packet': True, 'stagedFiles': {
        n: hashlib.sha256((root / n).read_bytes()).hexdigest()
        for n in ('launch.json', 'packet-plan.json', 'mods/observer.jar')}}
    (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
    return marker


class PacketSessionTest(unittest.TestCase):
    def test_large_complete_cohort_keeps_all_hashes_within_native_request_bound(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); marker = fixture(root)
            for n in range(625):
                relative = f'mods/native-dependency-{n}-1.21.1-neoforge.jar'
                (root / relative).write_bytes(b'host fixture only')
                marker['stagedFiles'][relative] = hashlib.sha256((root / relative).read_bytes()).hexdigest()
            (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
            result = run(root)
            self.assertTrue(result['passed'])
            request_path = root / 'packet-sessions/0001/request.json'
            self.assertGreater(request_path.stat().st_size, 64 * 1024)
            self.assertLessEqual(request_path.stat().st_size, 128 * 1024)
            self.assertEqual(json.loads(request_path.read_text())['stagedFiles'], marker['stagedFiles'])
            self.assertEqual((root / 'world-sentinel').read_bytes(), b'world and player contents retained')

    def test_native_plan_and_manifest_bounds_refuse_before_child_or_session(self):
        for oversized in ('plan', 'manifest'):
            with self.subTest(oversized=oversized), tempfile.TemporaryDirectory() as folder:
                root = Path(folder); marker = fixture(root)
                if oversized == 'plan':
                    value = copy.deepcopy(PLAN); value['padding'] = 'x' * (64 * 1024)
                    (root / 'packet-plan.json').write_text(json.dumps(value))
                    marker['stagedFiles']['packet-plan.json'] = hashlib.sha256((root / 'packet-plan.json').read_bytes()).hexdigest()
                    message = '64 KiB'
                else:
                    for n in range(625):
                        relative = 'mods/native-' + 'x' * 160 + f'-{n}.jar'
                        (root / relative).write_bytes(b'host fixture only')
                        marker['stagedFiles'][relative] = hashlib.sha256((root / relative).read_bytes()).hexdigest()
                    message = '128 KiB'
                (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
                with patch('building_authoring.packet.subprocess.Popen') as launch:
                    with self.assertRaisesRegex(ValueError, message):
                        run(root)
                    launch.assert_not_called()
                self.assertFalse((root / 'packet-sessions/0001').exists())
                self.assertEqual((root / 'world-sentinel').read_bytes(), b'world and player contents retained')

    def test_budget_counts_atomic_json_replacement_once(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); published = root / 'native-status.json'
            published.write_bytes(b'1234567')
            vanished = root / 'native-status.json.tmp'
            for listing in ([vanished], [vanished, published], [published, vanished]):
                with self.subTest(listing=listing), patch.object(Path, 'rglob', return_value=listing):
                    self.assertEqual(_evidence_bytes(root), 7)

    def test_budget_still_counts_present_temporary_and_nested_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); (root / 'cases/0000').mkdir(parents=True)
            (root / 'native-status.json').write_bytes(b'1234567')
            (root / 'native-status.json.tmp').write_bytes(b'12345')
            case = root / 'cases/0000'; (case / 'surface.png').write_bytes(b'123')
            self.assertEqual(_evidence_bytes(root), 15)
            self.assertEqual(_evidence_bytes(case), 3)

    def test_budget_refuses_unknown_disappearance_or_unpublished_json(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ('native.log', 'unknown.tmp', 'native-status.json.tmp'):
                with self.subTest(name=name), patch.object(Path, 'rglob', return_value=[root / name]):
                    with self.assertRaises(FileNotFoundError):
                        _evidence_bytes(root)

    def test_budget_does_not_follow_atomic_replacement_symlink(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); target = root / 'retained'
            target.write_bytes(b'1234567')
            (root / 'native-status.json').symlink_to(target)
            with patch.object(Path, 'rglob', return_value=[root / 'native-status.json.tmp']):
                with self.assertRaisesRegex(ValueError, 'regular JSON'):
                    _evidence_bytes(root)


    def test_preflight_error_retains_known_baseline_without_claiming_an_action(self):
        value = report()
        value['cases'][0].update(status='blocked', actionStarted=False, error='unsupported native subject',
                                 checks={}, checksUnavailable=['conserved'])
        for row in value['cases'][1:]:
            row['status'] = 'not_run'
        self.assertEqual(verify(value), {'passed': False, 'clean': False, 'state': 'blocked'})

    def test_native_error_keeps_unavailable_checks_and_stops_following_cases(self):
        value = report()
        value['cases'][0].update(status='error', error='observer failed before a measurement',
                                 checks={}, checksUnavailable=['conserved'], reset=None)
        for row in value['cases'][1:]:
            row['status'] = 'not_run'
        self.assertEqual(verify(value), {'passed': False, 'clean': False, 'state': 'blocked'})
        value['cases'][1]['status'] = 'pass'
        with self.assertRaisesRegex(ValueError, 'continued'):
            verify(value)

    def test_error_cannot_hide_missing_or_invented_outcomes(self):
        value = report()
        value['cases'][0].update(status='error', error='observer failed', checks={},
                                 checksUnavailable=['conserved'], reset=None)
        for row in value['cases'][1:]:
            row['status'] = 'not_run'
        for changes in ({'error': ''}, {'error': None}, {'actionStarted': False},
                        {'checksUnavailable': []}, {'checksUnavailable': ['conserved', 'conserved']},
                        {'checksUnavailable': ['other']}, {'checks': {'conserved': True}},
                        {'checks': {'conserved': None}, 'checksUnavailable': []}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                forged = copy.deepcopy(value); forged['cases'][0].update(changes); verify(forged)

    def test_native_error_is_settled_without_erasing_the_world_or_error(self):
        program = CHILD + '''
out['cases'][0].update(status='error',error='observer unavailable',checks={},checksUnavailable=['conserved'],reset=None)
for row in out['cases'][1:]: row['status']='not_run'
(pathlib.Path(request['sessionDirectory'])/'native-result.json').write_text(json.dumps(out))
'''
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); fixture(root, program)
            with self.assertRaisesRegex(RuntimeError, 'did not pass'):
                run(root)
            result = json.loads((root / 'packet-sessions/0001/run-result.json').read_text())
            self.assertEqual(result['state'], 'blocked')
            self.assertIsNone(result['refusal'])
            self.assertFalse(result['clean'])
            self.assertTrue(result['retired'])
            self.assertEqual((root / 'world-sentinel').read_bytes(), b'world and player contents retained')

    def test_reused_pid_after_terminal_allows_same_directory_relaunch(self):
        import os
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); fixture(root)
            history = root / 'packet-sessions/0001'; history.mkdir(parents=True)
            old = {'retired': True, 'pid': os.getpid(), 'exit': 0, 'ended': 1796818577.210644}
            (history / 'run-result.json').write_text(json.dumps(old))
            with patch('building_authoring.packet.subprocess.check_output', return_value='Wed Dec  9 13:31:54 2026\n'):
                result = run(root)
            self.assertTrue(result['passed'])
            self.assertEqual(json.loads((history / 'run-result.json').read_text()), old)
            self.assertEqual((root / 'world-sentinel').read_bytes(), b'world and player contents retained')

    def test_present_pid_without_positive_reuse_proof_refuses(self):
        import os
        old = {'retired': True, 'pid': os.getpid(), 'exit': 0, 'ended': 1796818577.210644}
        for birth in ('Wed Dec  9 12:16:16 2026', 'Wed Dec  9 12:16:17 2026',
                      'Wed Dec  9 12:16:18 2026', '', 'unknown'):
            with self.subTest(birth=birth), patch('building_authoring.packet.subprocess.check_output', return_value=birth):
                with self.assertRaises(RuntimeError):
                    _absent_process(old)
        for changes in ({'retired': False}, {'retired': 1}, {'exit': None}, {'exit': False},
                        {'ended': None}, {'ended': '1796818577'}, {'ended': float('nan')},
                        {'ended': float('inf')}, {'ended': -1}):
            with self.subTest(changes=changes), patch('building_authoring.packet.subprocess.check_output', return_value='Wed Dec  9 13:31:54 2026'):
                with self.assertRaises(RuntimeError):
                    _absent_process({**old, **changes})
        for error in (FileNotFoundError(), __import__('subprocess').TimeoutExpired('ps', 2),
                      __import__('subprocess').CalledProcessError(1, 'ps')):
            with self.subTest(error=error), patch('building_authoring.packet.subprocess.check_output', side_effect=error):
                with self.assertRaises(RuntimeError):
                    _absent_process(old)

    def test_permission_denied_pid_still_requires_positive_reuse(self):
        old = {'retired': True, 'pid': 14101, 'exit': 0, 'ended': 1796818577.210644}
        with patch('building_authoring.packet.os.kill', side_effect=PermissionError(1, 'protected process')):
            with patch('building_authoring.packet.subprocess.check_output', return_value='Fri Dec 11 10:22:05 2026\n'):
                _absent_process(old)
            for birth in ('Wed Dec  9 12:16:17 2026', '', 'unknown'):
                with self.subTest(birth=birth), patch('building_authoring.packet.subprocess.check_output', return_value=birth):
                    with self.assertRaises(RuntimeError):
                        _absent_process(old)
            for changes in ({'retired': False}, {'exit': None}, {'ended': float('nan')}):
                with self.subTest(changes=changes), patch('building_authoring.packet.subprocess.check_output', return_value='Fri Dec 11 10:22:05 2026'):
                    with self.assertRaises(RuntimeError):
                        _absent_process({**old, **changes})
            with patch('building_authoring.packet.subprocess.check_output', side_effect=FileNotFoundError()):
                with self.assertRaises(RuntimeError):
                    _absent_process(old)

    def test_unknown_limit_fields_refuse_before_launch(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); marker = fixture(root)
            marker['packetLimits'] = {'evidenceBytes': 1024}
            (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
            with self.assertRaisesRegex(ValueError, 'Unknown packet limit'):
                run(root)
            self.assertFalse((root / 'packet-sessions').exists())

    def test_order_and_process_identity_are_required(self):
        for key, wrong in [('sessionId', 'stale'), ('planSha256', 'other'), ('pid', 456)]:
            value = report(); value[key] = wrong
            with self.subTest(key=key), self.assertRaises(ValueError):
                verify(value)
        value = report(); value['cases'].reverse()
        # A-B-A shares ids, but must preserve the actual ordinal too.
        with self.assertRaises(ValueError):
            verify(value)

    def test_dirty_baseline_cannot_execute_and_later_cases_must_not_run(self):
        value = report()
        value['cases'][0].update(status='blocked', actionStarted=False, baseline={'items': 1})
        for row in value['cases'][1:]:
            row['status'] = 'not_run'
        self.assertEqual(verify(value), {'passed': False, 'clean': False, 'state': 'blocked'})
        value['cases'][0]['actionStarted'] = True
        with self.assertRaises(ValueError):
            verify(value)

    def test_product_failure_can_continue_after_verified_reset(self):
        value = report()
        value['cases'][0].update(status='fail', checks={'conserved': False})
        self.assertEqual(verify(value), {'passed': False, 'clean': True, 'state': 'failed'})
        value['cases'][0]['reset']['items'] = 1
        with self.assertRaisesRegex(ValueError, 'continued'):
            verify(value)

    def test_boolean_state_is_not_an_integer_measurement(self):
        value = report()
        value['cases'][0]['baseline']['using'] = 0
        with self.assertRaises(ValueError):
            verify(value)

    def test_named_checks_and_full_coverage_cannot_be_omitted(self):
        value = report(); value['cases'][0]['checks'] = {}
        with self.assertRaises(ValueError):
            verify(value)
        value = report(); value['cases'].pop()
        with self.assertRaises(ValueError):
            verify(value)

    def test_same_directory_relaunch_retains_world_and_previous_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); fixture(root)
            first = run(root)
            admitted = json.loads((root / 'building-authoring-fixture.json').read_text())['stagedFiles']
            self.assertEqual(json.loads((root / 'packet-sessions/0001/request.json').read_text())['stagedFiles'], admitted)
            original = {p.relative_to(root): p.read_bytes() for p in (root / 'packet-sessions/0001').iterdir() if p.is_file()}
            second = run(root)
            self.assertTrue(first['passed'] and second['passed'])
            self.assertNotEqual(first['sessionId'], second['sessionId'])
            self.assertEqual((root / 'world-sentinel').read_bytes(), b'world and player contents retained')
            self.assertEqual(original, {p: (root / p).read_bytes() for p in original})

    def test_changed_and_extra_mod_inputs_refuse_before_launch(self):
        for change in ('changed', 'extra'):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as folder:
                root = Path(folder); fixture(root)
                (root / ('mods/observer.jar' if change == 'changed' else 'mods/unadmitted.jar')).write_bytes(b'new')
                with self.assertRaises(ValueError):
                    run(root)
                self.assertFalse((root / 'packet-sessions').exists())

    def test_symlinked_history_cannot_write_outside_the_bench(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            root = Path(folder); fixture(root)
            (root / 'packet-sessions').symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                run(root)
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_missing_result_is_retained_and_not_a_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); fixture(root, 'pass')
            with self.assertRaises(RuntimeError):
                run(root)
            result = json.loads((root / 'packet-sessions/0001/run-result.json').read_text())
            self.assertFalse(result['passed']); self.assertTrue(result['retired'])

    def test_launch_failure_is_settled_and_recorded(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); marker = fixture(root)
            (root / 'launch.json').write_text(json.dumps(['/nonexistent/packet-command']))
            marker['stagedFiles']['launch.json'] = hashlib.sha256((root / 'launch.json').read_bytes()).hexdigest()
            (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
            with self.assertRaises(OSError):
                run(root)
            result = json.loads((root / 'packet-sessions/0001/run-result.json').read_text())
            self.assertFalse(result['passed']); self.assertTrue(result['retired'])
            self.assertIn('launch', result['refusal'])

    def test_space_refusal_happens_before_session_creation(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); fixture(root)
            with patch('building_authoring.packet.shutil.disk_usage') as usage:
                usage.return_value.free = 1
                with self.assertRaisesRegex(RuntimeError, 'headroom'):
                    run(root)
            self.assertFalse((root / 'packet-sessions').exists())

    def test_timeout_and_capacity_retire_child_and_keep_partial_results(self):
        programs = [('timeout', 'import time; time.sleep(30)', {'timeoutSeconds': 1}),
                    ('capacity', 'import sys,time; print("x"*5000,flush=True); time.sleep(30)', {'evidenceMiB': 0.002})]
        for reason, program, limits in programs:
            with self.subTest(reason=reason), tempfile.TemporaryDirectory() as folder:
                root = Path(folder); marker = fixture(root, program)
                marker['packetLimits'] = limits
                (root / 'building-authoring-fixture.json').write_text(json.dumps(marker))
                with self.assertRaises(RuntimeError):
                    run(root)
                result = json.loads((root / 'packet-sessions/0001/run-result.json').read_text())
                self.assertTrue(result['retired']); self.assertFalse(result['passed'])
                self.assertEqual(result['refusal'], reason)

    def test_unsettled_or_still_live_process_refuses_relaunch(self):
        import os
        for settled in (False, True):
            with self.subTest(settled=settled), tempfile.TemporaryDirectory() as folder:
                root = Path(folder); fixture(root)
                history = root / 'packet-sessions/0001'; history.mkdir(parents=True)
                (history / 'run-result.json').write_text(json.dumps({'retired': settled, 'pid': os.getpid()}))
                with self.assertRaises(RuntimeError):
                    run(root)
                self.assertFalse((root / 'packet-sessions/0002').exists())


if __name__ == '__main__':
    unittest.main()
