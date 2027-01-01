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
        self.generator = {'type': ISLANDS, 'generation_revision': 101,
                          'components': {'profiles': {
                              'skyweave:bowl': {'fringe': {'mode': 'NONE'}},
                              'skyweave:terrace': {'fringe': {'mode': 'MIXED', 'variation': {}}},
                              'skyweave:lagoon': {'shore': {'mode': 'LAGOON'}, 'basin': {'depth': 12},
                                                  'fringe': {'mode': 'MIXED', 'variation': {}}}}},
                          'ground_support': {'max_gap': 3}, 'temperature': {'enabled': False}, 'layout': {'pitch': 2200, 'main_spacing': 0, 'habitat_scale': 1}}
        self.preset = {'dimensions': {'minecraft:overworld': {'type': ISLANDS, 'generator': self.generator}}}

    def test_previous_control_requires_an_explicit_matching_revision(self):
        with self.assertRaises(ValueError):
            configure(copy.deepcopy(self.preset), self.settings, expected_revision=95)
        self.generator['generation_revision'] = 95
        with self.assertRaises(ValueError):
            configure(copy.deepcopy(self.preset), self.settings)
        for revision in (96, 95.0, '95', True, 97, 98, 100):
            with self.assertRaises(ValueError):
                configure(copy.deepcopy(self.preset), self.settings, expected_revision=revision)
        result = json.loads(configure(copy.deepcopy(self.preset), self.settings, expected_revision=95))
        self.assertEqual(result['dimensions']['minecraft:overworld']['generator']['generation_revision'], 95)

    def test_only_selected_values_change(self):
        for enabled in (False, True):
            source = copy.deepcopy(self.preset)
            preset = json.loads(configure(source, dict(self.settings, relative_temperature=enabled)))
            saved = preset['dimensions']['minecraft:overworld']['generator']
            self.assertEqual(saved.pop('world_choices'), self.settings['world_choices'])
            self.assertEqual(saved.pop('river_program'), 'catchments_15_v2')
            self.assertEqual(saved.pop('ore_program'), 'island_ores_v1')
            self.assertEqual(saved.pop('structure_program'), 'island_sites_v2')
            self.assertIs(saved['ground_support'].pop('composed_villages'), True)
            profiles = saved['components']['profiles']
            self.assertEqual(profiles['skyweave:lagoon']['shore'].pop('edge_depth'), 1)
            for name in ('skyweave:terrace', 'skyweave:lagoon'):
                self.assertEqual(profiles[name]['fringe']['variation'].pop('inner_table_share'), 0.78)
            self.assertIs(saved['temperature']['enabled'], enabled)
            self.assertEqual(saved['layout']['habitat_scale'], 1.25)
            self.assertEqual(saved['layout']['pitch'], 2000)
            self.assertEqual(saved['layout']['main_spacing'], 2500)
            saved['layout']['main_spacing'] = 0
            saved['layout']['pitch'] = 2200
            saved['layout']['habitat_scale'] = 1
            saved['temperature']['enabled'] = False
            self.assertEqual(preset, self.preset)

    def test_shore_and_fringe_follow_their_own_limits(self):
        for depth, share in ((0, 1), (12, 0)):
            settings = dict(self.settings, lagoon_edge_depth=depth, inner_table_share=share)
            world = json.loads(configure(copy.deepcopy(self.preset), settings))['dimensions']['minecraft:overworld']
            profiles = world['generator']['components']['profiles']
            self.assertEqual(profiles['skyweave:lagoon']['shore']['edge_depth'], depth)
            self.assertEqual(profiles['skyweave:terrace']['fringe']['variation']['inner_table_share'], share)
            self.assertEqual(profiles['skyweave:bowl']['fringe'], {'mode': 'NONE'})
        for key, values in [('lagoon_edge_depth', (True, 1.5, -1, 13)), ('inner_table_share', (True, -0.1, 1.1, float('nan')))]:
            for bad in values:
                with self.subTest(key=key, bad=bad), self.assertRaisesRegex(ValueError, key):
                    configure(copy.deepcopy(self.preset), {**self.settings, key: bad})

    def test_changed_profile_contract_needs_review_before_overriding(self):
        for key in ('shore', 'variation', 'depth', 'mode', 'share'):
            preset = copy.deepcopy(self.preset)
            lagoon = preset['dimensions']['minecraft:overworld']['generator']['components']['profiles']['skyweave:lagoon']
            if key == 'shore':
                lagoon['shore']['edge_depth'] = 3
            elif key == 'variation':
                lagoon['fringe'].pop('variation')
            elif key == 'depth':
                lagoon['basin']['depth'] = 33
            elif key == 'mode':
                lagoon['shore']['mode'] = 'DRY'
            else:
                lagoon['fringe']['variation']['inner_table_share'] = 0.4
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'defaults'):
                configure(preset, self.settings)

    def test_policy_bounds_and_inactive_writers(self):
        other = copy.deepcopy(self.settings)
        choices = other['world_choices']
        choices['features'] = []
        self.assertEqual(json.loads(configure(copy.deepcopy(self.preset), other))['dimensions']['minecraft:overworld']
                         ['generator']['world_choices']['features'], [])
        for key, invalid in [('mountain_passages', 1), ('clearance', 0), ('roof', 2), ('max_spill_width', 129)]:
            value = copy.deepcopy(self.settings)
            value['world_choices']['water'][key] = invalid
            with self.assertRaisesRegex(ValueError, 'river passage'):
                configure(copy.deepcopy(self.preset), value)
        for key, invalid in [('maximum', 25), ('id', 'test:missing'), ('site', 'DRY_CROWN'), ('chance', True),
                             ('profile', 'test:missing')]:
            value = copy.deepcopy(self.settings)
            value['world_choices']['features'][0][key] = invalid
            with self.assertRaisesRegex(ValueError, 'feature'):
                configure(copy.deepcopy(self.preset), value)

    def test_replacement_conflicts_and_prior_binding_refused(self):
        other = copy.deepcopy(self.settings)
        owners = other['world_choices']['replacements']
        owners['betterdeserttemples'] = owners['betterjungletemples']
        with self.assertRaisesRegex(ValueError, 'replacement'):
            configure(copy.deepcopy(self.preset), other)
        self.generator['world_choices'] = self.settings['world_choices']
        with self.assertRaisesRegex(ValueError, 'defaults'):
            configure(self.preset, self.settings)

    def test_pitch_rejects_narrowing_and_out_of_range_values(self):
        for pitch in (True, '2000', 2000.5, 1699, 2901):
            with self.assertRaisesRegex(ValueError, 'pitch'):
                configure(copy.deepcopy(self.preset), dict(self.settings, pitch=pitch))

    def test_main_spacing_is_independent_of_pitch(self):
        for spacing in (0, 3200):
            result = json.loads(configure(copy.deepcopy(self.preset), dict(self.settings, main_spacing=spacing)))
            layout = result['dimensions']['minecraft:overworld']['generator']['layout']
            self.assertEqual((layout['main_spacing'], layout['pitch']), (spacing, 2000))
        for bad in (False, '2000', 0.5, -1, 3201):
            with self.assertRaisesRegex(ValueError, 'main_spacing'):
                configure(copy.deepcopy(self.preset), dict(self.settings, main_spacing=bad))
        for changed in (False, 1, None):
            self.generator['layout']['main_spacing'] = changed
            with self.assertRaisesRegex(ValueError, 'defaults'):
                configure(copy.deepcopy(self.preset), self.settings)

    def test_unsupported_sites_cover_the_whole_foreign_draw_only(self):
        data = ROOT / 'resource-patches/data'
        tag = json.loads((data / 'skyweave_compat/tags/worldgen/structure/unsupported_sites.json').read_bytes())
        self.assertEqual(set(tag['values']), {'towns_and_towers:mimic_desert', 'towns_and_towers:wreckage_ocean'})
        self.assertFalse((data / 'towns_and_towers/worldgen/structure_set/other.json').exists())
        archives = list((ROOT / 'pack/mods').glob('t_and_t-*.jar'))
        if not archives:
            self.skipTest('Materialize Towns and Towers to verify the pack exclusion')
        self.assertEqual(len(archives), 1)
        with ZipFile(archives[0]) as jar:
            assets = 'data/towns_and_towers/worldgen/'
            entries = json.loads(jar.read(assets + 'structure_set/other.json'))['structures']
            self.assertEqual(sorted(v['structure'] for v in entries), sorted(tag['values']))
            for name, y in [('mimic_desert', 35), ('wreckage_ocean', 62)]:
                site = json.loads(jar.read(assets + 'structure/' + name + '.json'))
                self.assertEqual(site['start_height'], {'absolute': y})
                self.assertNotIn('project_start_to_heightmap', site)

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
        for bad in (21, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101.0, '101', 101.5, 4294967391, True):
            self.generator['generation_revision'] = bad
            with self.assertRaises(ValueError):
                configure(self.preset, self.settings)
        self.generator['generation_revision'] = 101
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

    def test_distant_preview_still_refines_nearby_chunks(self):
        folder = ROOT / 'overrides/common/config'
        settings = tomllib.loads((folder / 'DistantHorizons.toml').read_text())
        culling = settings['client']['advanced']['graphics']['culling']
        self.assertEqual(float(culling['overdrawPrevention']), 0.2)
        self.assertTrue(culling['reduceOverdrawWithFastMovement'])
        dh = settings['common']
        turbo = tomllib.loads((folder / 'dhturbo-common.toml').read_text())
        plan = dh['worldGenerator']
        self.assertEqual((plan['generatorPlan'], plan['chunkGeneratorMode']),
                         ('SURFACE_THEN_CHUNKS', 'INTERNAL_SERVER'))
        self.assertFalse(plan['pauseIfMovingQuickly'])
        self.assertEqual(turbo['generator'], 'TURBO')
        self.assertTrue(turbo['real_chunks_nearby'])
        self.assertEqual(dh['multiThreading']['numberOfThreads'], 2)
        self.assertEqual(float(dh['multiThreading']['threadRunTimeRatio']), 0.5)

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
                        enableWatersheds=True, riverbankPalettes=True, riverBeaches=True,
                        waterPlants=True, riverbankPlants=True)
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
        generator['world_choices'] = self.settings['world_choices']
        generator['river_program'] = 'catchments_15_v2'
        generator['ore_program'] = 'island_ores_v1'
        generator['structure_program'] = 'island_sites_v2'
        generator['ground_support']['composed_villages'] = True
        generator['layout']['pitch'] = 2000
        generator['layout']['main_spacing'] = 2500
        generator['layout']['habitat_scale'] = 1.25
        generator['temperature']['enabled'] = True
        profiles = generator['components']['profiles']
        profiles['skyweave:lagoon']['shore']['edge_depth'] = 1
        mixed = [v['fringe'] for v in profiles.values() if v['fringe']['mode'] == 'MIXED']
        self.assertEqual(len(mixed), 11)
        for fringe in mixed:
            fringe['variation']['inner_table_share'] = 0.78
        self.assertEqual(json.loads(configure(preset, self.settings)), expected)
        self.assertEqual(json.loads(entries[PRESET]), expected)
