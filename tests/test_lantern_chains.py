"""Hanging links continue the selected ceiling chain without changing held handles."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from model_authoring import extrude
from visual_options import configure
from test_visual_options import project


ROOT = Path(__file__).resolve().parents[1]


class HangingLinks(unittest.TestCase):
    def recipes(self):
        return {r['id']: r for r in json.loads((ROOT / 'authoring/model-recipes.json').read_text())['recipes']}

    def texture(self):
        pixels = [[(0, 0, 0, 0) for _ in range(16)] for _ in range(16)]
        # Two perpendicular link phases, including the split link at a block boundary.
        for left, glyph in [(0, ['...', '###', '#.#', '###', '...']),
                            (3, ['#.#', '###', '...', '###', '#.#'])]:
            for y, row in enumerate(glyph):
                for x, value in enumerate(row):
                    if value == '#': pixels[y][left + x] = (37, 44, 61, 255)
        return {'width': 16, 'height': 16, 'frameHeight': 16, 'pixels': pixels}

    def section(self, elements, y):
        return {(e['from'][0], e['from'][2], e['to'][0], e['to'][2]) for e in elements
                if e['from'][1] <= y < e['to'][1]
                and all(a < b for a, b in zip(e['from'], e['to']))}

    def test_top_split_link_has_same_rails_and_thickness_as_ceiling_chain(self):
        for key in ['luminous-chain-lantern-hanging', 'luminous-chain-soul-lantern-hanging']:
            with self.subTest(key=key):
                recipe = self.recipes()[key]
                self.assertEqual(recipe['texture'], {'source': 'minecraft', 'id': 'minecraft:block/chain'})
                self.assertTrue(all(not p.get('rotation') for p in recipe['parts']))
                upper = extrude(recipe['parts'][1], self.texture(), recipe['threshold'], recipe['depth'])
                self.assertEqual(self.section(upper, 15.5),
                                 {(7.5, 6.5, 8.5, 7.5), (7.5, 8.5, 8.5, 9.5)})
                middle = extrude(recipe['parts'][0], self.texture(), recipe['threshold'], recipe['depth'])
                self.assertEqual(self.section(middle, 13.5),
                                 {(6.5, 7.5, 7.5, 8.5), (8.5, 7.5, 9.5, 8.5)})

    def test_luminous_fallback_and_standing_handles_keep_their_original_material(self):
        recipes = self.recipes()
        for kind in ['lantern', 'soul-lantern']:
            standing = recipes['luminous-chain-' + kind]
            fallback = recipes['luminous-chain-' + kind + '-hanging-luminous']
            self.assertEqual(standing['texture']['source'], 'luminous-lanterns')
            self.assertEqual(fallback['texture'], standing['texture'])
            self.assertEqual(fallback['depth'], 0.5)
            self.assertEqual([p['rotation']['angle'] for p in fallback['parts']], [45, -45])

    def test_default_matched_links_and_pack_local_fallback_preserve_option_owners(self):
        hanging = 'assets/minecraft/models/block/lantern_hanging.json'
        standing = 'assets/minecraft/models/block/lantern.json'
        torch = 'assets/minecraft/items/redstone_torch.json'
        chain = 'assets/minecraft/models/block/chain.json'
        chain_item = 'assets/minecraft/models/item/chain.json'
        entries = {hanging: {'style': 'matched'}, standing: {'style': 'standing'}, torch: {}, chain: {}, chain_item: {}}
        variants = {'lanternRoots': [hanging, standing],
                    'lanternChainFallbacks': {hanging: {'style': 'luminous'}},
                    'redstoneHeld': {'Nautilus': {torch: {}}, 'Refined': {torch: {}}, 'Vanilla': {torch: {}}}}
        selections = {'selections': [{'id': 'props/chains', 'action': 'apply', 'title': '3D chains', 'source': 'simple-3d-chain'}]}
        configure(entries, {'recipes': []}, selections, [{'id': 'props/chains', 'roots': [chain]}], variants)
        effective = project(entries)
        self.assertEqual(json.loads(effective[hanging]), {'style': 'matched'})
        self.assertEqual(json.loads(effective[standing]), {'style': 'standing'})
        choices = entries[hanging + '.rpo']['fallbacks']
        self.assertEqual([entries[p + '.rpo']['condition'] for p in choices],
                         ['chains.lanternLoops & chains.vanilla', 'chains.lanternLoops & !chains.vanilla'])
        self.assertEqual(entries[choices[1]], {'style': 'luminous'})
        self.assertEqual(entries[standing + '.rpo']['condition'], 'chains.lanternLoops')
        self.assertTrue(entries['respackopts.json5']['conf']['chains']['vanilla']['default'])


if __name__ == '__main__':
    unittest.main()
