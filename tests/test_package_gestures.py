"""Native-owner bundle boundaries and guarded publication; not gameplay or fitting tests."""
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_package_gestures as packs


class PackageGestures(unittest.TestCase):
    def config(self):
        return json.loads((ROOT / packs.INPUTS[0]).read_text())

    def test_only_exact_package_presentation_and_own_animations_are_bundled(self):
        config = self.config()
        data = packs.build(config, (ROOT / 'LICENSE').read_bytes(), (ROOT / 'NOTICE').read_bytes())
        self.assertEqual(hashlib.sha256(data).hexdigest(), config['sha256'])
        with ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(len(archive.namelist()), 8)
            self.assertFalse(any('/textures/' in name or '/models/' in name for name in archive.namelist()))
            self.assertFalse(any(b'raw_dough' in archive.read(name) for name in archive.namelist()))
            marker = json.loads(archive.read('assets/skyweave_compat/animation/package_gestures.json'))
            self.assertEqual(marker, {'schema': 1, 'items': packs.ITEMS})
            fp = json.loads(archive.read('assets/minecraft/punchy/animations/skyweave_package_gestures.animation.json'))
            self.assertEqual(set(fp['animations']), {'skyweave_package_fp_charge', 'skyweave_package_fp_release'})

    def test_item_scope_and_dangling_clip_references_are_refused(self):
        config = self.config()
        config['items'].append('minecraft:stone')
        with self.assertRaisesRegex(ValueError, 'exact four'):
            packs.build(config, b'license', b'notice')
        config = self.config()
        config['body_bindings']['items'][packs.ITEMS[0]]['animations']['release']['clip'] = 'missing'
        with self.assertRaisesRegex(ValueError, 'missing clip'):
            packs.build(config, b'license', b'notice')

    def test_native_hold_controller_and_unit_scale_are_preserved(self):
        for mutate, message in [
            (lambda c: c['first_person_animations']['animations']['skyweave_package_fp_charge'].update(loop=False), 'final frame'),
            (lambda c: c['native_profiles']['itemSpecific'][packs.ITEMS[0]]['customAnimation'][0].update(type='spear_charge'), 'controller bindings'),
            (lambda c: c['native_profiles']['itemSpecific'][packs.ITEMS[0]]['transforms']['right'].update(scale=1.2), 'unit item scale'),
        ]:
            config = self.config()
            mutate(config)
            with self.assertRaisesRegex(ValueError, message):
                packs.build(config, b'license', b'notice')

    def test_nonfinite_keyframes_are_refused(self):
        config = self.config()
        clip = next(iter(config['body_animations']['animations'].values()))
        clip['animation_length'] = float('nan')
        with self.assertRaisesRegex(ValueError, 'finite'):
            packs.build(config, b'license', b'notice')

    def test_global_bindings_or_tuning_cannot_expand_the_package_scope(self):
        for field, key in [('body_bindings', 'defaults'), ('native_profiles', 'item')]:
            config = self.config()
            config[field][key] = {}
            with self.assertRaisesRegex(ValueError, 'global bindings or tuning'):
                packs.build(config, b'license', b'notice')

    def test_repeatable_bytes_and_changed_inputs_preserve_previous_output(self):
        config = self.config()
        self.assertEqual(packs.build(config, b'license', b'notice'),
                         packs.build(copy.deepcopy(config), b'license', b'notice'))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in packs.INPUTS:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / name).read_bytes())
            output = root / 'bundle.zip'
            packs.generate(root, output)
            previous = output.read_bytes()
            (root / 'NOTICE').write_text('changed')
            with self.assertRaisesRegex(ValueError, 'bundle changed'):
                packs.generate(root, output)
            self.assertEqual(output.read_bytes(), previous)


if __name__ == '__main__':
    unittest.main()
