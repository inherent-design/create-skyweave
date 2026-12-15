"""Pinned option repairs retain resources/preferences and refuse changed contracts."""
import io
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from archive_output import archive_bytes
from resource_pack_repairs import repair, NOTICE, TIMESTAMP


def fixture(entries):
    return ZipFile(io.BytesIO(archive_bytes(entries, TIMESTAMP)))


SOURCE = {'version': 'exact-test-version', 'sha512': '0' * 128, 'url': 'https://example.com/input.zip'}
RETAINED = {'pack.mcmeta': b'{"pack":{"pack_format":34}}',
            'respackopts.json5': b'{id:"unchanged",conf:{polytone:{'
                                 b'smokeParticlesOnThirdPerson:true,torchParticlesOnThirdPerson:true}}}',
            'credits.txt': b'Original author\r\n', 'assets/example/textures/item.png': b'unchanged bytes'}


class ResourcePackRepairs(unittest.TestCase):











    def lantern_entries(self):
        entries = dict(RETAINED)
        for name in ('lantern', 'soul_lantern', 'copper_lantern', 'exposed_copper_lantern',
                     'weathered_copper_lantern', 'oxidized_copper_lantern'):
            for suffix in ('', '_hanging'):
                entries[f'assets/minecraft/models/block/{name}{suffix}.json'] = json.dumps({
                    'textures': {'all': 'minecraft:block/lantern'},
                    'elements': [{'from': [0, 0, 0], 'to': [1, 1, 1],
                                  'faces': {'north': {'texture': '#all'}},
                                  'rotation': {'origin': [8, 11.5, 8], 'x': 0, 'y': 135, 'z': 0}}]
                }).encode()
        return entries

    def test_lantern_schema_preserves_every_other_model_and_resource_value(self):
        entries = self.lantern_entries()
        with fixture(entries) as source: output = repair('luminous-lanterns', source, SOURCE)
        with ZipFile(io.BytesIO(output)) as result:
            self.assertEqual(set(result.namelist()), set(entries) | {NOTICE})
            for path, value in entries.items():
                if '/models/block/' not in path:
                    self.assertEqual(result.read(path), value)
                    continue
                expected = json.loads(value)
                expected['elements'][0]['rotation'] = {
                    'origin': [8, 11.5, 8], 'axis': 'y', 'angle': 135}
                self.assertEqual(json.loads(result.read(path)), expected)
            self.assertEqual(len(json.loads(result.read(NOTICE))['repairs']), 12)

    def test_lantern_missing_model_or_new_multi_axis_rotation_refuses(self):
        entries = self.lantern_entries()
        path = 'assets/minecraft/models/block/lantern.json'
        with fixture({k: v for k, v in entries.items() if k != path}) as source:
            with self.assertRaisesRegex(ValueError, 'coverage changed'):
                repair('luminous-lanterns', source, SOURCE)
        model = json.loads(entries[path]); model['elements'][0]['rotation']['x'] = 15
        with fixture({**entries, path: json.dumps(model).encode()}) as source:
            with self.assertRaisesRegex(ValueError, 'rotation changed'):
                repair('luminous-lanterns', source, SOURCE)


    def test_retired_repairs_are_not_silently_reintroduced(self):
        for key in ('refined-tools', 'refined-torches'):
            with fixture(RETAINED) as source, self.assertRaisesRegex(ValueError, 'Unknown'):
                repair(key, source, SOURCE)

    def test_lantern_output_is_deterministic(self):
        entries = self.lantern_entries()
        with fixture(entries) as a, fixture(dict(reversed(list(entries.items())))) as b:
            self.assertEqual(repair('luminous-lanterns', a, SOURCE), repair('luminous-lanterns', b, SOURCE))

    def test_unsafe_duplicate_and_already_patched_inputs_refuse(self):
        for extra in ({'../outside': b'bad'}, {NOTICE: b'previous output'}):
            with fixture({**self.lantern_entries(), **extra}) as source:
                with self.assertRaises(ValueError): repair('luminous-lanterns', source, SOURCE)
        data = io.BytesIO()
        with ZipFile(data, 'w') as z:
            z.writestr('duplicate', b'first')
            with self.assertWarns(UserWarning): z.writestr('duplicate', b'second')
        with ZipFile(io.BytesIO(data.getvalue())) as source:
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                repair('luminous-lanterns', source, SOURCE)
