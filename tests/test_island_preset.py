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
from island_preset import DIMENSION_TYPE, ISLANDS, PRESET, add_to, configure, island_sky


class IslandPresetTests(unittest.TestCase):
    def setUp(self):
        self.settings = json.loads((ROOT / 'authoring/island-settings.json').read_bytes())
        self.generator = {'type': ISLANDS, 'generation_revision': 84,
                          'ground_support': {'max_gap': 3}, 'temperature': {'enabled': False}, 'layout': {'pitch': 2200, 'habitat_scale': 1}}
        self.preset = {'dimensions': {'minecraft:overworld': {'type': ISLANDS, 'generator': self.generator}}}

    def test_only_selected_values_change(self):
        for enabled in (False, True):
            source = copy.deepcopy(self.preset)
            preset = json.loads(configure(source, dict(self.settings, relative_temperature=enabled)))
            saved = preset['dimensions']['minecraft:overworld']['generator']
            self.assertEqual(saved.pop('river_program'), 'catchments_15_v2')
            self.assertEqual(saved.pop('ore_program'), 'island_ores_v1')
            self.assertEqual(saved.pop('structure_program'), 'island_sites_v2')
            self.assertIs(saved['ground_support'].pop('composed_villages'), True)
            self.assertIs(saved['temperature']['enabled'], enabled)
            self.assertEqual(saved['layout']['habitat_scale'], 1.25)
            self.assertEqual(saved['layout']['pitch'], 2000)
            saved['layout']['pitch'] = 2200
            saved['layout']['habitat_scale'] = 1
            saved['temperature']['enabled'] = False
            self.assertEqual(preset, self.preset)

    def test_pitch_rejects_narrowing_and_out_of_range_values(self):
        for pitch in (True, '2000', 2000.5, 1699, 2901):
            with self.assertRaisesRegex(ValueError, 'pitch'):
                configure(copy.deepcopy(self.preset), dict(self.settings, pitch=pitch))

    def test_habitat_scale_tracks_loader_limits(self):
        for scale in (0.25, 1, 8):
            preset = json.loads(configure(copy.deepcopy(self.preset), dict(self.settings, habitat_scale=scale)))
            world = preset['dimensions']['minecraft:overworld']['generator']
            self.assertEqual(world['layout']['habitat_scale'], scale)
            self.assertIs(world['temperature']['enabled'], True)
        for scale in (False, True, '2', None, 0.24, 8.1, float('nan'), float('inf')):
            with self.assertRaisesRegex(ValueError, 'habitat_scale'):
                configure(copy.deepcopy(self.preset), dict(self.settings, habitat_scale=scale))
        self.generator['layout']['habitat_scale'] = 2
        with self.assertRaisesRegex(ValueError, 'defaults'):
            configure(self.preset, self.settings)

    def test_drift_and_coercions_refused(self):
        for bad in (21, 80, 81, 82, 83, 84.0, '84', 84.5, 4294967380, True):
            self.generator['generation_revision'] = bad
            with self.assertRaises(ValueError):
                configure(self.preset, self.settings)
        self.generator['generation_revision'] = 84
        for change in (dict(relative_temperature=1), dict(river_program='off'), dict(river_program='catchments_14_v2'),
                       dict(river_program='catchments_14_v3'), dict(river_program='catchments_15_v1'),
                       dict(ore_program='reference'), dict(ore_program=False), dict(composed_villages=1),
                       dict(structure_program='reference'), dict(structure_program=True),
                       dict(structure_program='island_sites_v1'),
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

    def test_only_island_sky_changes(self):
        original = {'effects': 'minecraft:overworld', 'height': 896, 'min_y': -128, 'has_skylight': True}
        self.assertEqual(json.loads(island_sky(original)), dict(original, effects=ISLANDS))
        self.assertEqual(original['effects'], 'minecraft:overworld')
        for other in ({}, {'effects': ISLANDS}, {'effects': 'minecraft:the_end'}):
            with self.assertRaises(ValueError):
                island_sky(other)
        for path in (PRESET, DIMENSION_TYPE):
            with self.assertRaises(ValueError):
                add_to({path: b''}, ROOT)

    def test_defaults(self):
        client = (ROOT / 'overrides/client/config/defaultworldtype/client-config.toml').read_text()
        server = (ROOT / 'templates/server/game/server.properties.template').read_text()
        self.assertIn('world-preset = "' + ISLANDS + '"', client)
        self.assertIn('level-type=' + ISLANDS, server.splitlines())
        config = tomllib.loads((ROOT / 'overrides/common/config/dynamicwaters-common.toml').read_text())
        expected = dict(normalRiverMode='DYNAMIC', lowlandRiverValley='VALLEY_GORGE_TUNNEL',
                        normalRiverTunnels=False, mountainRiverTunnels=True,
                        mountainTunnelFrequency="NORMAL", mountainTunnelLength=256, mountainTunnelDepth=32,
                        mountainTunnelHeight=8, mountainTunnelLedge=3, riverArches=True, riverFords=True,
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
            dimension = json.loads(loader.read(DIMENSION_TYPE))
        entries = {}
        add_to(entries, ROOT)
        self.assertEqual(set(entries), {PRESET, DIMENSION_TYPE})
        self.assertEqual(json.loads(entries[DIMENSION_TYPE]), dict(dimension, effects=ISLANDS))
        expected = copy.deepcopy(preset)
        generator = expected['dimensions']['minecraft:overworld']['generator']
        generator['river_program'] = 'catchments_15_v2'
        generator['ore_program'] = 'island_ores_v1'
        generator['structure_program'] = 'island_sites_v2'
        generator['ground_support']['composed_villages'] = True
        generator['layout']['pitch'] = 2000
        generator['layout']['habitat_scale'] = 1.25
        generator['temperature']['enabled'] = True
        self.assertEqual(json.loads(configure(preset, self.settings)), expected)
        self.assertEqual(json.loads(entries[PRESET]), expected)
