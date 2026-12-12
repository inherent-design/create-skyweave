"""Trial resource scope, native timing, and atomic output; not gameplay or fitting acceptance."""
import copy
import io
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_dough_gestures as packs


class DoughGestures(unittest.TestCase):
    def config(self):
        return json.loads((ROOT / packs.INPUTS[0]).read_text())

    def test_trial_contains_only_own_dough_presentation(self):
        data = packs.build(self.config(), b'own license', b'own notice')
        with ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(len(archive.namelist()), 8)
            self.assertFalse(any('/models/' in n or '/textures/' in n for n in archive.namelist()))
            self.assertFalse(any(b'create:cardboard_package' in archive.read(n) for n in archive.namelist()))
            marker = json.loads(archive.read('assets/skyweave_compat/animation/dough_trial.json'))
            self.assertEqual(marker['items'], [packs.ITEM])

    def test_changed_pose_cannot_replace_the_matching_admitted_bundle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in packs.INPUTS:
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes((ROOT / name).read_bytes())
            packs.generate(root)
            output = root / packs.OUTPUT
            before = output.read_bytes()
            config = self.config()
            config['first_person_animations']['animations']['skyweave_dough_fp_charge']['bones']['right_arm']['rotation']['0'][0] += 1
            (root / packs.INPUTS[0]).write_text(json.dumps(config))
            with self.assertRaisesRegex(ValueError, 'Compat admission'):
                packs.generate(root)
            self.assertEqual(output.read_bytes(), before)

    def test_global_and_foreign_binding_overrides_are_refused(self):
        for change in [lambda c: c['items'].append('minecraft:stone'),
                       lambda c: c['body_bindings'].update({'defaults': {}}),
                       lambda c: c['native_profiles'].update({'global': {}})]:
            config = self.config()
            change(config)
            with self.assertRaises(ValueError):
                packs.build(config, b'license', b'notice')

    def test_release_threshold_and_native_clip_domains_are_preserved(self):
        config = self.config()
        config['body_bindings']['items'][packs.ITEM]['sequence']['charge_ticks'] = 40
        with self.assertRaisesRegex(ValueError, '30-tick'):
            packs.build(config, b'license', b'notice')
        config = self.config()
        config['first_person_animations']['animations']['skyweave_dough_fp_release'] = {}
        with self.assertRaisesRegex(ValueError, 'cached release'):
            packs.build(config, b'license', b'notice')

    def test_charge_pulls_hands_apart_and_retains_the_ready_pose(self):
        clips = self.config()['body_animations']['animations']
        charge = clips['skyweave_dough_pull_charge']['bones']

        def wrist(rotation, shoulder_x):
            # Native ModelPart's Rz * Ry * Rx, with a 12-unit humanoid arm.
            x_angle, y_angle, z_angle = map(math.radians, rotation)
            x, y, z = 0, 12 * math.cos(x_angle), 12 * math.sin(x_angle)
            x, z = x * math.cos(y_angle) + z * math.sin(y_angle), -x * math.sin(y_angle) + z * math.cos(y_angle)
            return shoulder_x + x * math.cos(z_angle) - y * math.sin(z_angle), y * math.cos(z_angle) + x * math.sin(z_angle), z

        def spacing(time):
            return math.dist(wrist(charge['right_arm']['rotation'][time], -5),
                             wrist(charge['left_arm']['rotation'][time], 5))

        self.assertGreater(spacing('1.5') - spacing('0'), 4,
                           'Charging should pull apart rather than squeeze the hands together')
        for suffix in ('', '_one'):
            charged = clips[f'skyweave_dough_pull_charge{suffix}']['bones']
            held = clips[f'skyweave_dough_pull_hold{suffix}']['bones']
            released = clips[f'skyweave_dough_pull_release{suffix}']['bones']
            for bone, pose in charged.items():
                self.assertEqual(pose['rotation']['1.5'], held[bone]['rotation'])
                self.assertEqual(held[bone]['rotation'], released[bone]['rotation']['0'])
                self.assertEqual(pose['rotation']['0'], released[bone]['rotation']['.25'])

    def test_unknown_bones_and_nonfinite_coordinates_are_refused(self):
        config = self.config()
        config['body_animations']['animations']['skyweave_dough_pull_hold']['bones']['body'] = {}
        with self.assertRaisesRegex(ValueError, 'declared hands'):
            packs.build(config, b'license', b'notice')
        config = self.config()
        config['first_person_animations']['animations']['skyweave_dough_fp_charge']['bones']['right_arm']['rotation']['0'][0] = float('nan')
        with self.assertRaisesRegex(ValueError, 'finite'):
            packs.build(config, b'license', b'notice')

    def test_deterministic_generation_and_failed_publication_preserve_previous_output(self):
        config = self.config()
        self.assertEqual(packs.build(config, b'l', b'n'), packs.build(copy.deepcopy(config), b'l', b'n'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name in packs.INPUTS:
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes((ROOT / name).read_bytes())
            output = root / 'trial.zip'
            packs.generate(root, output)
            before = output.read_bytes()
            config['items'] = ['minecraft:stone']
            (root / packs.INPUTS[0]).write_text(json.dumps(config))
            with self.assertRaises(ValueError):
                packs.generate(root, output)
            self.assertEqual(before, output.read_bytes())


if __name__ == '__main__':
    unittest.main()
