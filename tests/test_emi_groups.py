import copy
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from emi_groups import generate


class EmiGroupsTest(unittest.TestCase):
    def test_exact_optional_membership_does_not_claim_similar_ids(self):
        config = {'schema': 1, 'groups': [{'id': 'macaw/windows/wood/blinds', 'label': "Macaw's blinds",
                                        'members': ['mcwwindows:oak_blinds', 'mcwwindows:birch_blinds']}]}
        output = generate(config)
        group = output['assets/create_skyweave/stack_groups/macaw/windows/wood/blinds.json']
        pattern = re.compile(group['regex'])
        self.assertTrue(pattern.fullmatch('mcwwindows:oak_blinds'))
        for other in ['minecraft:oak_planks', 'other:oak_blinds', 'mcwwindows:oak_blinds_extra', 'mcwwindows:oak_window']:
            self.assertIsNone(pattern.fullmatch(other))
        self.assertEqual('remi:regex', group['type'])
        self.assertTrue(all(path.startswith('assets/') for path in output))
        self.assertNotIn('contents', group, 'Missing optional providers must not deserialize unknown item stacks')

    def test_rejects_duplicate_ownership_and_malformed_source(self):
        group = {'id': 'test/one', 'label': 'One', 'members': ['test:a', 'test:b']}
        for other in [dict(group, id='../escape'), dict(group, members=['test:a']), dict(group, members=['test:a', 'test:a'])]:
            with self.assertRaises(ValueError):
                generate({'schema': 1, 'groups': [other]})
        with self.assertRaises(ValueError):
            generate({'schema': 1, 'groups': [group, dict(group, id='test/two')]})

    def test_authored_macaw_families_are_disjoint_and_localized(self):
        config = json.loads((ROOT / 'authoring/emi-groups.json').read_text())
        before = copy.deepcopy(config)
        output = generate(config)
        self.assertEqual(before, config)
        namespaces = set()
        for group in config['groups']:
            path = f"assets/create_skyweave/stack_groups/{group['id']}.json"
            native = output[path]
            self.assertIn(native['name'], output['assets/create_skyweave/lang/en_us.json'])
            for item in group['members']:
                self.assertTrue(re.fullmatch(native['regex'], item))
                if group['id'].startswith('macaw/'):
                    namespaces.add(item.split(':')[0])
        self.assertEqual({'mcwwindows', 'mcwdoors', 'mcwbridges', 'mcwfences', 'mcwpaths', 'mcwstairs', 'mcwtrpdoors'}, namespaces)

    def test_related_registry_spelling_and_shape_counterparts_stay_together(self):
        groups = json.loads((ROOT / 'authoring/emi-groups.json').read_text())['groups']
        owner = {item: group['id'] for group in groups for item in group['members']}
        pairs = [
            ('mcwbridges:orange_sandstone_bridge', 'mcwbridges:red_sandstone_bridge_stair'),
            ('mcwwindows:oak_plank_window', 'mcwwindows:crimson_planks_window'),
            ('mcwwindows:stripped_oak_log_window', 'mcwwindows:stripped_oak_pane_window'),
            ('mcwdoors:oak_barn_door', 'mcwtrpdoors:oak_barn_trapdoor'),
            ('mcwbridges:rope_oak_bridge', 'mcwbridges:oak_rope_bridge_stair'),
            ('kaleidoscope_cookery:chair_oak', 'kaleidoscope_cookery:chair_warped'),
            ('ultramarine:black_roof_tile', 'ultramarine:black_roof_ridge_upper'),
        ]
        for first, second in pairs:
            with self.subTest(first=first, second=second):
                self.assertEqual(owner[first], owner[second])
        for standalone in ['ultramarine:chisel_table', 'ultramarine:woodworking_workbench',
                           'mcwbridges:pliers', 'copycats:copycat_slab', 'create:mechanical_press']:
            self.assertNotIn(standalone, owner)


if __name__ == '__main__':
    unittest.main()
