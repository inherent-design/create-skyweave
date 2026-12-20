"""Exact overlap cuts preserve unmatched palettes and saved-container resources."""
import copy
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from content_retirements import entries, add_to, verify_selected
from refurbished_furniture import add_to as furniture_entries


class ContentRetirementTests(unittest.TestCase):
    def setUp(self):
        self.document = json.loads((ROOT / 'authoring/content-retirements.json').read_text())

    def test_only_the_selected_material_overlaps_and_crate_are_retired(self):
        resources, retired = entries(self.document)
        expected = {f'dndecor:{material}_catwalk' for material in ['andesite', 'brass', 'copper', 'industrial', 'iron', 'zinc']}
        expected.add('ultramarine:wooden_crate')
        expected.update(f'createdeco:{material}_sheet_metal' for material in
                        ['andesite', 'brass', 'copper', 'industrial_iron', 'iron', 'zinc'])
        self.assertEqual(retired['item'], expected)
        self.assertEqual(retired['block'], expected)
        self.assertEqual(len(resources), 26)  # Thirteen recipes and their recipe-book advancements.
        self.assertFalse(any('loot_table' in path for path in resources))
        self.assertFalse(any('catwalk' in item and item.startswith('createdeco:') for item in retired['item']))
        self.assertTrue({'dndecor:gold_catwalk', 'dndecor:netherite_catwalk'}.isdisjoint(retired['item']))

    def test_exact_native_recipe_outputs_and_selection_are_covered(self):
        verify_selected(ROOT, self.document)
        import yaml
        lock = yaml.safe_load((ROOT / 'empack.lock').read_text())
        for group in self.document['groups']:
            file = lock['dependencies'][group['dependency']]['files'][0]
            path = ROOT / 'pack' / file['placements'][0]['destination']
            if not path.is_file():
                self.skipTest('Materialized provider unavailable; builder still checks the lock contract')
            expected = set()
            with ZipFile(path) as archive:
                for resource in group['disabled_advancements']:
                    namespace, name = resource.split(':')
                    self.assertIn(f'data/{namespace}/advancement/{name}.json', archive.namelist())
                for name in archive.namelist():
                    if '/recipe/' not in name or not name.endswith('.json'): continue
                    recipe = json.loads(archive.read(name))
                    if recipe.get('result', {}).get('id') in group['disabled_items']:
                        expected.add(name.split('/')[1] + ':' + name.split('/recipe/')[1][:-5])
            self.assertEqual(expected, set(group['disabled_recipes']))

    def test_existing_callback_transport_is_extended_without_replacing_furniture_or_contents(self):
        output = {}
        furniture_entries(output, json.loads((ROOT / 'authoring/refurbished-furniture.json').read_text()))
        add_to(output, self.document)
        members = json.loads(output['data/skyweave_compat/tags/item/disabled_furniture_items.json'])['values']
        ids = {member['id'] for member in members}
        self.assertIn('refurbished_furniture:white_cooler', ids)
        self.assertIn('ultramarine:wooden_crate', ids)
        self.assertTrue(all(not member['required'] for member in members))
        self.assertFalse(any('/loot_table/' in key for key in output))
        owners = {item for group in json.loads((ROOT / 'authoring/emi-groups.json').read_text())['groups'] for item in group['members']}
        self.assertTrue(entries(self.document)[1]['item'].isdisjoint(owners))

    def test_retained_members_bad_ids_and_duplicate_resource_owners_refuse(self):
        bad = copy.deepcopy(self.document)
        bad['groups'][0]['retained'].append(bad['groups'][0]['disabled_items'][0])
        with self.assertRaises(ValueError): entries(bad)
        bad = copy.deepcopy(self.document)
        bad['groups'][0]['disabled_items'] = ['dndecor:../foreign']
        with self.assertRaises(ValueError): entries(bad)
        bad = copy.deepcopy(self.document)
        bad['groups'].append(bad['groups'][0])
        with self.assertRaises(ValueError): entries(bad)


if __name__ == '__main__':
    unittest.main()
