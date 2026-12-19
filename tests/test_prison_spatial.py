import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import prison_spatial


class PrisonSpatialTest(unittest.TestCase):
    def recipe(self):
        return json.loads((ROOT / 'authoring/prison-spatial.json').read_text())

    def test_spatial_dimension_uses_the_exact_generated_profile_without_legacy_templates(self):
        recipe = self.recipe()
        before = copy.deepcopy(recipe)
        result = prison_spatial.build(recipe)
        self.assertEqual(recipe, before)
        self.assertEqual({prison_spatial.PROFILE, prison_spatial.GENERATOR, prison_spatial.DIMENSION}, set(result))
        generator = json.loads(result[prison_spatial.GENERATOR])
        self.assertEqual('skyweave_prison:spatial_labyrinth', generator['type'])
        self.assertEqual(json.loads(result[prison_spatial.PROFILE]), generator['profile'])
        dimension = json.loads(result[prison_spatial.DIMENSION])
        self.assertEqual('skyweave_prison:labyrinth', dimension['type'])
        self.assertEqual(generator, dimension['generator'])
        self.assertNotIn('pieces', generator['profile'])
        self.assertNotIn('templates', generator['profile'])

    def test_explicit_domains_reject_unknown_fields_boolean_numbers_and_invalid_ids(self):
        for key, value in [('schema', True), ('schema', 2), ('layout_revision', 3), ('vertical_offset', -1),
                           ('vertical_offset', 65), ('salt', 2**63), ('identity', 'plain'), ('stairs', 'bad space:block')]:
            with self.subTest(key=key, value=value):
                recipe = self.recipe()
                recipe[key] = value
                with self.assertRaises(ValueError):
                    prison_spatial.build(recipe)
        for key in list(prison_spatial.FIELDS):
            recipe = self.recipe()
            del recipe[key]
            with self.assertRaises(ValueError):
                prison_spatial.build(recipe)
        recipe = self.recipe()
        recipe['unused'] = 'not silently ignored'
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)

    def test_generation_check_refuses_stale_outputs_without_rewriting_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'authoring').mkdir()
            (root / 'authoring/prison-spatial.json').write_text(json.dumps(self.recipe()))
            self.assertEqual((3, 3), prison_spatial.generate(root))
            self.assertEqual((3, 0), prison_spatial.generate(root, check=True))
            profile = root / prison_spatial.PROFILE
            profile.write_text('retained stale input')
            with self.assertRaises(ValueError):
                prison_spatial.generate(root, check=True)
            self.assertEqual('retained stale input', profile.read_text())

    def test_old_and_inhabited_layouts_remain_explicitly_distinct(self):
        outputs=[]
        for revision in (1, 2):
            recipe=self.recipe();recipe['layout_revision']=revision
            generated=prison_spatial.build(recipe)
            generator=json.loads(generated[prison_spatial.GENERATOR])
            self.assertEqual(revision,generator['layout_revision'])
            outputs.append(generated)
        self.assertEqual(outputs[0][prison_spatial.PROFILE],outputs[1][prison_spatial.PROFILE])
        self.assertNotEqual(outputs[0][prison_spatial.GENERATOR],outputs[1][prison_spatial.GENERATOR])


if __name__ == '__main__':
    unittest.main()
