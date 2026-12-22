"""Keep the reviewed island placements and native alternatives in one server bundle."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class IslandOresTest(unittest.TestCase):
    def test_ore_roster(self):
        document = json.loads((ROOT / 'authoring/resource-bundles.json').read_text())
        entry, = [row for row in document['bundles'] if row['id'] == 'island-ores']
        self.assertEqual(('server_data', 'terrain.ore_placement'), (entry['type'], entry['feature']))
        base = ROOT / 'resource-patches/packs/island-ores/data/create_skyweave/skyweave'
        profiles = {f'create_skyweave:{p.stem}': json.loads(p.read_text()) for p in (base / 'ore_profiles').glob('*.json')}
        self.assertEqual(3, profiles['create_skyweave:deep']['alternatives'])
        self.assertEqual(0, profiles['create_skyweave:reference']['expansionPercent'])
        self.assertEqual(dict(schema=2, expansionPercent=10, maxExpansion=16, thickness=64,
                              above=0, below=0, alternatives=3, radius=8), profiles['create_skyweave:deep'])
        rules = {}
        for path in (base / 'ore_rules').rglob('*.json'):
            rule = json.loads(path.read_text())
            key = rule['feature']
            self.assertNotIn(key, rules)
            self.assertEqual(rule['required'], key.startswith('minecraft:'))
            if rule['action'] == 'ADAPT':
                self.assertIn(rule['profile'], profiles)
            rules[key] = rule
        self.assertEqual(17, len(rules))
        self.assertEqual({
            'minecraft:ore_diamond': (7, 11), 'createpropulsion:ore_platinum': (7, 11),
            'minecraft:ore_redstone': (4, 6), 'minecraft:ore_redstone_lower': (8, 10),
        }, {key: (row['expectedCount'], row['attempts']) for key, row in rules.items() if row['schema'] == 2})
        for key in ['minecraft:ore_gold_extra', 'create:zinc_ore']:
            self.assertEqual('LEGACY', rules[key]['action'])
        for mineral in ['hematite', 'jade', 'magnesite']:
            self.assertEqual('create_skyweave:reference', rules[f'ultramarine:overworld_{mineral}_ore_placed']['profile'])
        self.assertEqual(4, sum(row['family'] == 'createpropulsion:platinum' for row in rules.values()))
        self.assertNotIn('ultramarine:nether_cobalt_ore_placed', rules)
