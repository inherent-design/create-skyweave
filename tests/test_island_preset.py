"""Guard the saved generator and the settings the pack deliberately changes."""
import copy
import json
from pathlib import Path
import sys
import tomllib
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from island_preset import ISLANDS, PRESET, configure


class IslandPresetTests(unittest.TestCase):
    def setUp(self):
        self.settings = json.loads((ROOT / 'authoring/island-settings.json').read_bytes())
        self.generator = {'type': ISLANDS, 'generation_revision': 81,
                          'ground_support': {'max_gap': 3}, 'temperature': {'enabled': False}, 'layout': {'pitch': 2200}}
        self.preset = {'dimensions': {'minecraft:overworld': {'type': ISLANDS, 'generator': self.generator}}}

    def test_only_selected_values_change(self):
        for enabled in (False, True):
            source = copy.deepcopy(self.preset)
            preset = json.loads(configure(source, dict(self.settings, relative_temperature=enabled)))
            saved = preset['dimensions']['minecraft:overworld']['generator']
            self.assertEqual(saved.pop('river_program'), 'catchments_14_v2')
            self.assertEqual(saved.pop('ore_program'), 'island_ores_v1')
            self.assertIs(saved['ground_support'].pop('composed_villages'), True)
            self.assertIs(saved['temperature']['enabled'], enabled)
            saved['temperature']['enabled'] = False
            self.assertEqual(preset, self.preset)

    def test_drift_and_coercions_refused(self):
        for bad in (21, 80, 81.0, '81', 81.5, 4294967377, True):
            self.generator['generation_revision'] = bad
            with self.assertRaises(ValueError):
                configure(self.preset, self.settings)
        self.generator['generation_revision'] = 81
        for change in (dict(relative_temperature=1), dict(river_program='off'),
                       dict(ore_program='reference'), dict(ore_program=False), dict(composed_villages=1),
                       dict(composed_villages=False), dict(unknown=0)):
            with self.assertRaises(ValueError):
                configure(self.preset, self.settings | change)
        self.generator['ground_support']['composed_villages'] = False
        with self.assertRaises(ValueError):
            configure(self.preset, self.settings)
        del self.generator['ground_support']['composed_villages']
        self.generator['ore_program'] = 'island_ores_v1'
        with self.assertRaises(ValueError):
            configure(self.preset, self.settings)
        del self.generator['ore_program']
        self.generator['river_program'] = 'off'
        with self.assertRaises(ValueError):
            configure(self.preset, self.settings)
        del self.generator['river_program']
        self.preset['dimensions']['minecraft:the_end'] = {}
        with self.assertRaises(ValueError):
            configure(self.preset, self.settings)

    def test_defaults(self):
        client = (ROOT / 'overrides/client/config/defaultworldtype/client-config.toml').read_text()
        server = (ROOT / 'templates/server/game/server.properties.template').read_text()
        self.assertIn('world-preset = "' + ISLANDS + '"', client)
        self.assertIn('level-type=' + ISLANDS, server.splitlines())
        config = tomllib.loads((ROOT / 'overrides/common/config/dynamicwaters-common.toml').read_text())
        expected = dict(normalRiverMode='DYNAMIC', lowlandRiverValley='VALLEY_GORGE_TUNNEL',
                        normalRiverTunnels=False, mountainRiverTunnels=False, riverArches=True, riverFords=True,
                        enableWatersheds=True)
        self.assertEqual({k: config['Generation'][k] for k in expected}, expected)
        speeds = config['River Flow Speeds']
        self.assertEqual((speeds['rainCurrentBoost'], speeds['stormCurrentBoost']), (0.25, 0.5))
        self.assertFalse({'rainFlowBoost', 'thunderstormFlowBoost'}.intersection(speeds))
        self.assertFalse(config['General']['showWelcomeMessage'])
        self.assertFalse(config['Visuals']['customMainMenuPanorama'])
        self.assertFalse(config['Visuals']['showMainMenuButton'])

    def test_selected_loader_when_materialized(self):
        source = ROOT / 'pack/mods/skyweave.jar'
        if not source.exists():
            self.skipTest('Run empack sync --materialize to compare the installed generator')
        with ZipFile(source) as loader:
            preset = json.loads(loader.read(PRESET))
        expected = copy.deepcopy(preset)
        generator = expected['dimensions']['minecraft:overworld']['generator']
        generator['river_program'] = 'catchments_14_v2'
        generator['ore_program'] = 'island_ores_v1'
        generator['ground_support']['composed_villages'] = True
        generator['temperature']['enabled'] = self.settings['relative_temperature']
        self.assertEqual(json.loads(configure(preset, self.settings)), expected)
