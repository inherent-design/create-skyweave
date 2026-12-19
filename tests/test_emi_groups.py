import copy
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from emi_groups import generate, MAX_MEMBERS


def source(groups=(), overrides=()):
    return {'schema': 2, 'groups': list(groups), 'nativeOverrides': list(overrides)}


class EmiGroupsTest(unittest.TestCase):
    def test_exact_optional_membership_does_not_claim_similar_ids(self):
        group = {'id': 'material/oak', 'label': 'Oak', 'members': ['minecraft:oak_planks', 'mcwwindows:oak_blinds']}
        output = generate(source([group]))
        native = output['assets/create_skyweave/stack_groups/material/oak.json']
        pattern = re.compile(native['regex'])
        for item in group['members']:
            self.assertTrue(pattern.fullmatch(item))
        for item in ['minecraft:dark_oak_planks', 'other:oak_blinds', 'mcwwindows:oak_blinds_extra', 'mcwwindows:birch_blinds']:
            self.assertIsNone(pattern.fullmatch(item))
        self.assertNotIn('contents', native, 'Optional providers must not deserialize absent item stacks')

    def test_rejects_conflicting_ownership_and_shape_taxonomy(self):
        group = {'id': 'material/oak', 'label': 'Oak', 'members': ['test:a', 'test:b']}
        for other in [dict(group, id='../escape'), dict(group, id='shape/slabs'), dict(group, id='material/oak/slabs'),
                      dict(group, members=['test:a']), dict(group, members=['test:a', 'test:a']),
                      dict(group, componentVariants='true')]:
            with self.subTest(other=other), self.assertRaises(ValueError):
                generate(source([other]))
        for key in ['minecraft:../escape', '..:escape', 'minecraft:double//separator']:
            with self.subTest(native=key), self.assertRaises(ValueError):
                generate(source(overrides=[{'id': key, 'label': 'Invalid path', 'members': []}]))
        with self.assertRaises(ValueError):
            generate(source([group, dict(group, id='function/containers')]))
        with self.assertRaises(ValueError):
            generate(source([group], [dict(group, id='c:ingots')]))

    def test_component_family_and_large_palette_are_bounded(self):
        chalk = {'id': 'function/chalk', 'label': 'Chalk', 'members': ['chalk:chalk'], 'componentVariants': True}
        native = generate(source([chalk]))['assets/create_skyweave/stack_groups/function/chalk.json']
        self.assertTrue(re.fullmatch(native['regex'], 'chalk:chalk'))
        # The matcher uses the ID; REMI keeps each original component-bearing child.
        for size in (65, MAX_MEMBERS):
            generate(source([{'id': 'material/stone', 'label': 'Stone', 'members': [f'test:block_{n}' for n in range(size)]}]))
        with self.assertRaises(ValueError):
            generate(source([{'id': 'material/stone', 'label': 'Stone', 'members': [f'test:block_{n}' for n in range(MAX_MEMBERS + 1)]}]))

    def test_native_shape_retirement_never_matches_or_hides_an_item(self):
        output = generate(source(overrides=[{'id': 'minecraft:slabs', 'label': 'Slabs', 'members': []}]))
        native = output['assets/minecraft/stack_groups/slabs.json']
        self.assertIsNone(re.search(native['regex'], 'minecraft:oak_slab'))
        self.assertEqual('remi:regex', native['type'])
        self.assertNotIn('hidden', native)
        self.assertEqual(0, native['priority'], 'Retain built-in precedence for native replacements')

    def test_authored_families_have_single_ownership_and_localized_names(self):
        config = json.loads((ROOT / 'authoring/emi-groups.json').read_text())
        before = copy.deepcopy(config)
        output = generate(config)
        self.assertEqual(before, config)
        for collection, native in [('groups', False), ('nativeOverrides', True)]:
            for group in config[collection]:
                namespace, path = group['id'].split(':', 1) if native else ('create_skyweave', group['id'])
                resource = output[f'assets/{namespace}/stack_groups/{path}.json']
                self.assertIn(resource['name'], output['assets/create_skyweave/lang/en_us.json'])
                for item in group['members']:
                    self.assertTrue(re.fullmatch(resource['regex'], item))
        self.assertFalse(any('mcwbridges:' in i for g in config['groups'] for i in g['members']))

    def test_materials_cross_providers_and_forms_without_mixing_materials(self):
        groups = json.loads((ROOT / 'authoring/emi-groups.json').read_text())['groups']
        owner = {item: group['id'] for group in groups for item in group['members']}
        for item in ['minecraft:oak_planks', 'minecraft:oak_slab', 'minecraft:oak_stairs', 'minecraft:oak_fence',
                     'mcwwindows:oak_plank_window', 'mcwdoors:oak_barn_door', 'mcwtrpdoors:oak_barn_trapdoor',
                     'rechiseled:oak_planks_bricks_stairs']:
            with self.subTest(item=item):
                self.assertEqual('material/oak', owner[item])
        self.assertEqual('material/crimson', owner['mcwwindows:crimson_planks_window'])
        self.assertEqual('function/chairs', owner['kaleidoscope_cookery:chair_warped'])
        self.assertNotEqual(owner['createdeco:industrial_iron_bars'], owner['minecraft:iron_bars'])
        self.assertNotEqual(owner['createdeco:brass_bars'], owner['createdeco:copper_bars'])
        for item in ['create:mechanical_press', 'create:andesite_casing', 'minecraft:oak_boat',
                     'starcatcher:bottled_letter', 'starcatcher:message_in_a_bottle', 'starcatcher:broken_bottle',
                     'starcatcher:starcaught_bucket', 'ultramarine:woodworking_workbench']:
            self.assertNotIn(item, owner)
        self.assertEqual('function/tackle_boxes', owner['starcatcher:tackle_box_blue'])
        self.assertEqual('function/tackle_box_boats', owner['starcatcher:oak_tackle_box_boat'])


    def test_domain_lenses_cover_reported_omissions_and_preserve_boundaries(self):
        config = json.loads((ROOT / 'authoring/emi-groups.json').read_text())
        owner = {i: g['id'] for g in config['groups'] for i in g['members']}
        expected = {
            'minecraft:cocoa_beans': 'function/crop_starters',
            'minecraft:pitcher_pod': 'function/crop_starters',
            'minecraft:carrot': 'function/crop_starters',
            'minecraft:bamboo': 'function/vegetative_starters',
            'minecraft:brown_mushroom': 'function/fungi',
            'refurbished_furniture:white_stool': 'function/stools',
            'refurbished_furniture:white_kitchen_cabinetry': 'function/kitchen_cabinetry',
            'kaleidoscope_cookery:chair_oak': 'function/chairs',
            'ultramarine:ebony_chair': 'function/chairs',
            'kaleidoscope_tavern:white_bar_stool': 'function/stools',
            'dndecor:white_flywheel': 'function/flywheels',
            'dndecor:white_large_fan': 'function/fans',
            'create:flywheel': 'function/flywheels',
            'create:cut_andesite': 'material/andesite',
            'mcwpaths:andesite_diamond_paving': 'material/andesite',
            'kaleidoscope_cookery:sweet_and_sour_pork': 'function/cookery_dishes',
            'kaleidoscope_cookery:suspicious_stir_fry': 'function/cookery_dishes',
            'kaleidoscope_cookery:barley_tea': 'function/cookery_drinks',
        }
        for item, family in expected.items():
            with self.subTest(item=item):
                self.assertEqual(family, owner[item])
        for item in ['kaleidoscope_cookery:raw_dough', 'kaleidoscope_cookery:raw_pork_belly',
                     'kaleidoscope_cookery:dried_tea_leaves', 'kaleidoscope_cookery:stove',
                     'minecraft:baked_potato', 'minecraft:rotten_flesh']:
            self.assertNotIn(item, owner, 'Incidental processing, raw ingredients, and unique machines stay outside promoted acquisitions')
        for item, family in owner.items():
            if family.startswith('function/fishing_'):
                self.assertFalse(item.endswith(('_bucket', '_spawn_egg', '_fishing_rod')))
        self.assertNotIn('function/fabric_chairs', {g['id'] for g in config['groups']})
        # Native tools are repaired by data tags, not a snapshot of old tool contents.
        self.assertFalse({'minecraft:axes', 'minecraft:pickaxes', 'minecraft:shovels', 'minecraft:swords'} &
                         {g['id'] for g in config['nativeOverrides']})

    def test_complete_color_and_copycat_families(self):
        groups = {g['id']: g['members'] for g in json.loads((ROOT / 'authoring/emi-groups.json').read_text())['groups']}
        colors = 'white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black'.split()
        for color in colors:
            for suffix, family in [('stool', 'stools'),
                                   ('kitchen_cabinetry', 'kitchen_cabinetry')]:
                self.assertIn(f'refurbished_furniture:{color}_{suffix}', groups['function/' + family])
            self.assertIn(f'dndecor:{color}_flywheel', groups['function/flywheels'])
            self.assertIn(f'dndecor:{color}_large_fan', groups['function/fans'])
        copycat = groups['material/copycat']
        self.assertEqual(89, len(copycat), 'Effective source cohort, not all potential registry states')
        self.assertEqual({'create', 'copycats', 'linearbearing', 'aeroworks', 'sim_copycats', 'createpropulsion'},
                         {i.split(':')[0] for i in copycat})
        self.assertNotIn('create_connected:copycat_block', copycat)
        self.assertNotIn('function/coolers', groups)
        self.assertNotIn('function/trampolines', groups)
        members = {item for items in groups.values() for item in items}
        for color in colors:
            self.assertNotIn(f'refurbished_furniture:{color}_cooler', members)
            self.assertNotIn(f'refurbished_furniture:{color}_trampoline', members)


if __name__ == '__main__':
    unittest.main()
