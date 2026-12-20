"""Failure boundaries for generated client overrides; no network or installed files."""
import hashlib
import importlib.util
from pathlib import Path
import unittest
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

spec = importlib.util.spec_from_file_location('patches', Path(__file__).resolve().parents[1] / 'scripts/build-visual-patches.py')
patches = importlib.util.module_from_spec(spec)
spec.loader.exec_module(patches)


class VisualPatches(unittest.TestCase):
    def test_catwalk_aliases_keep_native_connected_ids_without_copying_artwork(self):
        import io, json
        from zipfile import ZipFile
        root = Path(__file__).resolve().parents[1]
        if not all((root / path).is_file() for path in
                   ['pack/mods/createdeco-2.1.3.jar', 'pack/mods/Design-n-Decor-1.21.1-2.2b.jar']):
            self.skipTest('Materialized providers unavailable; shared build still verifies locked inputs')
        with ZipFile(root / 'pack/mods/createdeco-2.1.3.jar') as deco, \
                ZipFile(root / 'pack/mods/Design-n-Decor-1.21.1-2.2b.jar') as dnd:
            archives = {'create-deco': deco, 'create-design-n-decor': dnd}
            output = patches.build(archives, {'compatibility': {'catwalk_texture_swap': True}},
                                   metadata={'pack': {'pack_format': 34}}, icon=b'icon')
            with ZipFile(io.BytesIO(output)) as z:
                aliases = json.loads(z.read('assets/minecraft/atlases/blocks.json'))['sources']
                self.assertEqual(len(aliases), 24)
                self.assertEqual(len({a['sprite'] for a in aliases}), 24)
                target = 'createdeco:block/palettes/catwalks/industrial_iron_catwalk_connected'
                self.assertIn({'type': 'minecraft:single', 'resource': 'dndecor:block/catwalks/industrial_catwalk_connected',
                               'sprite': target}, aliases)
                self.assertFalse(any('/textures/' in n or '/models/' in n or '/blockstates/' in n for n in z.namelist()))
                self.assertTrue(all(not any(k in a['sprite'] for k in ('gold', 'netherite', '_rail', '_stairs', '_support'))
                                    for a in aliases))
            output = patches.build(archives, {}, metadata={'pack': {'pack_format': 34}}, icon=b'icon')
            with ZipFile(io.BytesIO(output)) as z:
                self.assertNotIn('assets/minecraft/atlases/blocks.json', z.namelist())

    def test_catwalk_aliases_refuse_changed_native_layout(self):
        class Changed:
            def read(self, name): return b'not the qualified PNG layout'
        with self.assertRaisesRegex(ValueError, 'texture layout changed'):
            patches.catwalk_textures({'create-design-n-decor': Changed(), 'create-deco': Changed()})

    def test_generation_rejects_changed_inputs_before_replacing_output(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'authoring').mkdir()
            for name in patches.INPUT_FILES:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text('{"sources": {}}' if name == 'authoring/visual-patches.json' else '{}')
            output = root / 'patch.zip'
            output.write_bytes(b'previous')
            def changing_build(*args, **kwargs):
                (root / 'empack.lock').write_text('changed externally')
                return b'candidate'
            with patch.object(patches, 'load_inputs', return_value={}), \
                    patch.object(patches, 'build', side_effect=changing_build):
                with self.assertRaisesRegex(ValueError, 'changed during generation'):
                    patches.generate_pack(root, output)
            self.assertEqual(output.read_bytes(), b'previous')

    def test_stable_generation_publishes_and_checks_identical_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'authoring').mkdir()
            for name in patches.INPUT_FILES:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text('{"sources": {}}' if name == 'authoring/visual-patches.json' else '{}')
            output = root / 'patch.zip'
            with patch.object(patches, 'load_inputs', return_value={}), \
                    patch.object(patches, 'build', return_value=b'candidate'):
                self.assertTrue(patches.generate_pack(root, output)[0])
                self.assertFalse(patches.generate_pack(root, output, check=True)[0])
            self.assertEqual(output.read_bytes(), b'candidate')

    def test_retained_output_keeps_groups_and_drops_elective_model_owners(self):
        import io
        from zipfile import ZipFile
        groups = {'schema': 2, 'nativeOverrides': [], 'groups': [{'id': 'function/variants', 'label': 'Test variants',
                                         'members': ['example:one', 'example:two']}]}
        config = {'compatibility': {'fusion_pane_lighting': True}, 'credits': []}
        pane = 'assets/minecraft/models/block/mt-ct/glass_pane.json'
        with patch.object(patches, 'build_pane_lighting', return_value={pane: {'ambient_occlusion': False}}):
            output = patches.build({'mt-ct-d': object()}, config,
                metadata={'pack': {'pack_format': 34}}, icon=b'icon', emi_groups=groups)
        with ZipFile(io.BytesIO(output)) as archive:
            self.assertIn(pane, archive.namelist())
            self.assertIn('assets/create_skyweave/stack_groups/function/variants.json', archive.namelist())
            self.assertIn('assets/create_skyweave/lang/en_us.json', archive.namelist())
            self.assertFalse(any('/punchy' in name or '/visual_options/' in name for name in archive.namelist()))
        with self.assertRaisesRegex(ValueError, 'Retired elective'):
            patches.build({}, {'compatibility': {'refined_buckets': True}},
                          metadata={'pack': {'pack_format': 34}}, icon=b'icon')

    def test_native_chain_audio_refuses_new_upstream_audio_or_changed_contract(self):
        import io, json
        from zipfile import ZipFile
        sounds = {'large_chain_' + action: {'sounds': [{'name': 'design_decor:large_chain/' + action}],
                    'subtitle': 'kept'} for action in ('break', 'step', 'place', 'hit', 'fall')}
        def fixture(audio=False):
            output = io.BytesIO()
            with ZipFile(output, 'w') as z:
                z.writestr('assets/dndecor/sounds.json', json.dumps(sounds))
                if audio:z.writestr('assets/dndecor/sounds/chain.ogg', b'new native audio')
            output.seek(0)
            return ZipFile(output)
        with fixture() as archive:
            result = patches.chain_sounds(archive)
            self.assertEqual(len(result), 5)
            self.assertEqual(result['large_chain_hit']['sounds'][0]['name'], 'minecraft:block.chain.hit')
            self.assertEqual(result['large_chain_hit']['subtitle'], 'kept')
        with fixture(True) as archive, self.assertRaisesRegex(ValueError, 'now supplies chain audio'):
            patches.chain_sounds(archive)
        sounds['large_chain_hit']['sounds'][0]['name'] = 'dndecor:corrected_native_chain'
        with fixture() as archive, self.assertRaisesRegex(ValueError, 'chain sound contract changed'):
            patches.chain_sounds(archive)

    def test_profile_recipes_never_ship_or_require_profile_artwork(self):
        import io, json
        from zipfile import ZipFile
        recipes = {'schema': 1, 'recipes': [{'id': 'profile', 'enabled': False,
                    'delivery': 'lootr-styled-profile'}]}
        output = patches.build({}, {}, recipes=recipes,
                               metadata={'pack': {'pack_format': 34}}, icon=b'icon')
        with ZipFile(io.BytesIO(output)) as archive:
            self.assertFalse(any('/lootr' in path for path in archive.namelist()))
        recipes['recipes'][0]['enabled'] = True
        with self.assertRaisesRegex(ValueError, 'Only retained bars'):
            patches.build({}, {}, recipes=recipes,
                          metadata={'pack': {'pack_format': 34}}, icon=b'icon')

    def test_changed_archive_is_rejected(self):
        source = {'path': 'fixture.zip', 'sha512': hashlib.sha512(b'original').hexdigest()}
        self.assertEqual(patches.verify_bytes(b'original', source), b'original')
        with self.assertRaisesRegex(ValueError, 'Changed patch input'):
            patches.verify_bytes(b'changed', source)

if __name__ == '__main__':
    unittest.main()
