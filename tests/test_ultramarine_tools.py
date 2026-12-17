"""Keep the porcelain interoperability repair narrow and optional-provider-safe."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PorcelainToolTags(unittest.TestCase):
    def test_exact_native_tool_types_append_only_optional_provider_entries(self):
        for tag, tool in [('swords', 'sword'), ('axes', 'axe'), ('pickaxes', 'pickaxe'), ('shovels', 'shovel')]:
            with self.subTest(tag=tag):
                value = json.loads((ROOT / f'resource-patches/data/minecraft/tags/item/{tag}.json').read_text())
                self.assertEqual({'replace', 'values'}, set(value))
                self.assertIs(value['replace'], False, 'Never replace native or other-mod members')
                self.assertEqual([{'id': f'ultramarine:blue_and_white_porcelain_{tool}', 'required': False}], value['values'])

    def test_repaired_tools_retain_native_emi_family_ownership(self):
        groups = json.loads((ROOT / 'authoring/emi-groups.json').read_text())
        direct = {item for g in groups['groups'] for item in g['members']}
        for tool in ['sword', 'pickaxe', 'axe', 'shovel']:
            self.assertNotIn('ultramarine:blue_and_white_porcelain_' + tool, direct,
                             'Native tool families should receive the repaired tags, without a competing pack owner')
