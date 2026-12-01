"""Protect authored loot and preserve the self-drop when its item exists."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from conditional_block_loot import add_to, entries


class ConditionalBlockLootTests(unittest.TestCase):
    def test_catalogue_gates_only_the_reviewed_palette_and_speaker_tables(self):
        generated = entries(json.loads((ROOT / 'authoring/conditional-block-loot.json').read_text()))
        self.assertEqual(len(generated), 273)
        self.assertFalse(any('/minecraft/' in name for name in generated))
        for path, data in generated.items():
            value = json.loads(data)
            item = value['pools'][0]['entries'][0]['name']
            namespace, name = item.split(':')
            self.assertEqual(path, f'data/{namespace}/loot_table/blocks/{name}.json')
            self.assertEqual(value['neoforge:conditions'], [{'type': 'neoforge:item_exists', 'item': item}])
            self.assertEqual(value['pools'][0]['rolls'], 1)
            self.assertEqual(value['pools'][0]['entries'], [{'type': 'minecraft:item', 'name': item}])
        speaker = json.loads(generated['data/analogaudio/loot_table/blocks/speaker.json'])
        self.assertNotIn('conditions', speaker['pools'][0])
        self.assertNotIn('random_sequence', speaker)
        fan = json.loads(generated['data/dndecor/loot_table/blocks/rose_large_fan.json'])
        self.assertEqual(fan['random_sequence'], 'dndecor:blocks/rose_large_fan')
        self.assertEqual(fan['pools'][0]['conditions'], [{'condition': 'minecraft:survives_explosion'}])

    def test_conflicting_authored_resource_is_retained_without_partial_merge(self):
        document = json.loads((ROOT / 'authoring/conditional-block-loot.json').read_text())
        path = 'data/analogaudio/loot_table/blocks/speaker.json'
        resources = {path: b'owned custom loot', 'other.json': b'unchanged'}
        original = dict(resources)
        with self.assertRaisesRegex(ValueError, 'overlaps authored resources'):
            add_to(resources, document)
        self.assertEqual(resources, original)


if __name__ == '__main__':
    unittest.main()
