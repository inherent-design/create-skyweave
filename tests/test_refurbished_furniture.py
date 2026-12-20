"""Guard the actual retired catalogue and station resources, not an invented replacement economy."""
import copy
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from refurbished_furniture import entries, add_to, verify_selected, DISABLED


class RefurbishedFurnitureTests(unittest.TestCase):
    def setUp(self):
        self.policy = json.loads((ROOT / 'authoring/refurbished-furniture.json').read_text())

    def test_tables_retire_without_retiring_chairs_stools_or_cabinets(self):
        woods = ['acacia', 'birch', 'cherry', 'crimson', 'dark_oak', 'jungle', 'mangrove', 'oak', 'spruce', 'warped']
        for kind in ('disabled_items', 'disabled_blocks'):
            disabled = set(self.policy[kind])
            self.assertTrue({f'refurbished_furniture:{wood}_table' for wood in woods} <= disabled)
            self.assertFalse(any(x.endswith(('_chair', '_stool', '_cabinet')) for x in disabled))

    def test_station_and_disabled_item_closure_matches_actual_native_resources(self):
        jar = ROOT / 'pack/mods/refurbished_furniture-neoforge-1.21.1-1.0.22.jar'
        if not jar.is_file():
            self.skipTest('Materialized provider is unavailable; lock contract remains required by the builder')
        verify_selected(ROOT, self.policy)
        disabled = set(self.policy['disabled_items'])
        def mentions(value):
            if isinstance(value, str): return value in disabled
            if isinstance(value, list): return any(mentions(v) for v in value)
            if isinstance(value, dict): return any(mentions(v) for v in value.values())
            return False
        expected = set()
        construction = set()
        with ZipFile(jar) as archive:
            for name in archive.namelist():
                if not name.startswith('data/refurbished_furniture/recipe/') or not name.endswith('.json'): continue
                recipe = json.loads(archive.read(name))
                if recipe.get('type') == 'refurbished_furniture:workbench_constructing':
                    construction.add('refurbished_furniture:' + name.split('/recipe/')[1][:-5])
                station = recipe.get('type', '').startswith('refurbished_furniture:') and recipe['type'] != 'refurbished_furniture:crafting_special_door_mat_copy'
                if station or mentions(recipe):
                    expected.add('refurbished_furniture:' + name.split('/recipe/')[1][:-5])
        self.assertEqual(expected, set(self.policy['disabled_recipes']))
        self.assertEqual(len(expected), 594)
        self.assertTrue(all('refurbished_furniture:freezing/' + name in expected for name in ['ice', 'packed_ice', 'blue_ice']))
        self.assertEqual(len(construction), 444)
        self.assertTrue(construction.issubset(expected))

    def test_generated_restrictions_preserve_optional_saved_identities(self):
        output = entries(self.policy)
        self.assertEqual(len(output), 596)
        for path, value in output.items():
            if '/recipe/' in path: self.assertEqual(value, DISABLED)
            else:
                self.assertFalse(value['replace'])
                self.assertTrue(all(member['required'] is False for member in value['values']))
        blocks = self.policy['disabled_blocks']
        self.assertIn('refurbished_furniture:light_freezer', blocks)
        self.assertNotIn('refurbished_furniture:light_freezer', self.policy['disabled_items'])
        for kept in ['oak_storage_cabinet', 'oak_mail_box', 'post_box', 'white_kitchen_sink', 'white_bath']:
            self.assertNotIn('refurbished_furniture:' + kept, blocks)
        self.assertFalse(any('loot_table' in path for path in output), 'Native contents recovery is not an acquisition purge')

    def test_wooden_water_fixtures_coolers_and_trampolines_are_restricted(self):
        woods = ['oak', 'spruce', 'birch', 'jungle', 'acacia', 'dark_oak', 'mangrove', 'cherry', 'crimson', 'warped']
        colors = ['white', 'orange', 'magenta', 'light_blue', 'yellow', 'lime', 'pink', 'gray',
                  'light_gray', 'cyan', 'purple', 'blue', 'brown', 'green', 'red', 'black']
        selected = {f'refurbished_furniture:{wood}_{kind}' for wood in woods
                    for kind in ['toilet', 'bath', 'kitchen_sink', 'basin']}
        selected.update(f'refurbished_furniture:{color}_{kind}' for color in colors
                        for kind in ['cooler', 'trampoline'])
        self.assertEqual(len(selected), 72)
        for field in ['disabled_items', 'disabled_blocks']:
            self.assertTrue(selected.issubset(self.policy[field]))
            for color in colors:
                for kind in ['toilet', 'bath', 'kitchen_sink', 'basin', 'kitchen_cabinetry']:
                    self.assertNotIn(f'refurbished_furniture:{color}_{kind}', self.policy[field])

    def test_policy_rejects_ambiguous_members_and_competing_resource_owners(self):
        for bad in ['minecraft:stone', '../escape', 'refurbished_furniture:../escape']:
            value = copy.deepcopy(self.policy); value['disabled_items'] = [bad]
            with self.assertRaises(ValueError): entries(value)
        value = copy.deepcopy(self.policy); value['disabled_items'].append(value['disabled_items'][0])
        with self.assertRaises(ValueError): entries(value)
        output = {}; add_to(output, self.policy)
        with self.assertRaises(ValueError): add_to(output, self.policy)

    def test_emi_source_excludes_disabled_items_and_preserves_retained_roles(self):
        groups = json.loads((ROOT / 'authoring/emi-groups.json').read_text())['groups']
        disabled = set(self.policy['disabled_items'])
        self.assertFalse(any(disabled.intersection(g['members']) for g in groups))
        owner = {item: g['id'] for g in groups for item in g['members']}
        for wood in ['oak', 'spruce', 'birch', 'jungle', 'acacia', 'dark_oak', 'mangrove', 'cherry', 'crimson', 'warped']:
            self.assertEqual(owner[f'refurbished_furniture:{wood}_storage_cabinet'], 'function/storage_cabinets')
            self.assertEqual(owner[f'refurbished_furniture:{wood}_chair'], 'function/chairs')
            self.assertEqual(owner[f'refurbished_furniture:{wood}_mail_box'], 'function/mailboxes')
