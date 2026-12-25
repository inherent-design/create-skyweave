import copy
import json
import runpy
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import prison_spatial


class PrisonSpatialTest(unittest.TestCase):
    def recipe(self):
        return json.loads((ROOT / 'authoring/prison-spatial.json').read_text())

    def test_spatial_dimension_uses_the_exact_generated_profile_without_legacy_templates(self):
        recipe = self.recipe()
        before = copy.deepcopy(recipe)
        result = prison_spatial.build(recipe)
        self.assertEqual(recipe, before)
        self.assertEqual({prison_spatial.PROFILE, prison_spatial.GENERATOR, prison_spatial.DIMENSION}, set(result))
        generator = json.loads(result[prison_spatial.GENERATOR])
        self.assertEqual('skyweave_prison:spatial_labyrinth', generator['type'])
        self.assertEqual(json.loads(result[prison_spatial.PROFILE]), generator['profile'])
        dimension = json.loads(result[prison_spatial.DIMENSION])
        self.assertEqual('skyweave_prison:labyrinth', dimension['type'])
        self.assertEqual(generator, dimension['generator'])
        self.assertNotIn('pieces', generator['profile'])
        self.assertNotIn('templates', generator['profile'])

    def test_navigation_inputs_keep_the_native_common_providers_and_separate_player_choices(self):
        lock = (ROOT / 'empack.lock').read_text()
        for release, jar in (('PQDWhBtq', 'chalk-neoforge-1.21.1-2.0.6.jar'),
                             ('Zrh2Fmn9', 'Ping-Wheel-1.12.2-neoforge-1.21.1.jar')):
            self.assertIn(f'/versions/{release}/{jar}', lock)
            self.assertEqual(1, lock.count(f'destination: mods/{jar}\n'
                                           '        environment:\n'
                                           '          client: required\n'
                                           '          server: required\n'
                                           '        layer: common\n'))
        policies = (ROOT / 'empack.bindings.yml').read_text().split('\npolicies:\n', 1)[1].splitlines()
        for path, policy in (('config/pingwheel.server.json', 'managed'), ('config/pingwheel.json', 'seed'),
                             ('defaultconfigs/chalk-server.toml', 'managed'), ('options.txt', 'seed')):
            self.assertEqual([f'  {path}: {policy}'],
                             [line for line in policies if line.startswith(f'  {path}:')])
        common = ROOT / 'overrides/common'
        client = ROOT / 'overrides/client'
        server = json.loads((common / 'config/pingwheel.server.json').read_text())
        self.assertEqual('AUTO', server['defaultChannelMode'])
        self.assertIs(True, server['playerTrackingEnabled'])
        self.assertEqual((5, 1000), (server['rateLimit'], server['msToRegenerate']))
        chalk = tomllib.loads((common / 'defaultconfigs/chalk-server.toml').read_text())
        self.assertIs(False, chalk['chalk']['can_eat'])
        defaults = json.loads((client / 'config/pingwheel.json').read_text())
        self.assertEqual(('', {}), (defaults['channel'], defaults['serverChannels']))
        self.assertEqual((10, 1024, 2048), (defaults['pingDuration'], defaults['raycastDistance'],
                                            defaults['pingDistance']))
        bindings = (client / 'options.txt').read_text().splitlines()
        self.assertEqual(['key_key.pingwheel.ping_location:key.keyboard.g'],
                         [line for line in bindings if line.startswith('key_key.pingwheel.ping_location:')])

    def test_fresh_prison_ping_uses_the_existing_unmodified_location_key(self):
        # The Survival observer dispatches one plain G through KeyboardHandler.
        # Keep the seed free of additional plain-G handlers. The in-game
        # check also sees registrations missing from the options seed.
        keys = (ROOT / 'overrides/client/options.txt').read_text().splitlines()
        self.assertEqual(['key_key.pingwheel.ping_location:key.keyboard.g'],
                         [line for line in keys if line.startswith('key_') and line.endswith(':key.keyboard.g')])
        self.assertEqual(['key_key.pingwheel.open_settings:key.keyboard.unknown'],
                         [line for line in keys if line.startswith('key_key.pingwheel.open_settings:')])

    def test_native_workbench_conversion_is_managed_outside_the_saved_profile(self):
        path = 'config/visualworkbench-server.toml'
        config = tomllib.loads((ROOT / 'overrides/common' / path).read_text())
        self.assertIs(config['convert_vanilla_workbench_when_interacting'], True)
        policies = (ROOT / 'empack.bindings.yml').read_text().split('\npolicies:\n', 1)[1].splitlines()
        self.assertEqual([f'  {path}: managed'], [line for line in policies if path in line])
        lock = (ROOT / 'empack.lock').read_text()
        self.assertIn('/versions/3646RfLS/VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar', lock)
        self.assertIn('/versions/kiX1lfse/puzzleslib-v21.1.65-mc1.21.1%2Bneoforge.jar', lock)
        for filename in ('VisualWorkbench-v21.1.2-1.21.1-NeoForge.jar',
                         'puzzleslib-v21.1.65-mc1.21.1+neoforge.jar'):
            self.assertEqual(1, lock.count(f'destination: mods/{filename}\n'
                                           '        environment:\n'
                                           '          client: required\n'
                                           '          server: required\n'
                                           '        layer: common\n'))
        records = json.loads((ROOT / 'authoring/changes/gameplay.json').read_text())['records']
        owner, = [record for record in records if 'overrides/common/' + path in record['paths']]
        self.assertEqual(('reviewed', 'pack-rules'), (owner['review'], owner['family']))
        for payload in prison_spatial.build(self.recipe()).values():
            self.assertNotIn(b'visualworkbench:', payload)
            self.assertNotIn(b'convert_vanilla_workbench', payload)

    def test_live_visit_policy_is_separate_from_saved_generation(self):
        path = ROOT / 'resource-patches/data/skyweave_prison/prison_policy/visits.json'
        policy = json.loads(path.read_text())
        self.assertEqual({'schema': 1, 'enabled': True, 'horizontal_margin': 64, 'above_margin': 64}, policy)
        self.assertIs(policy['enabled'], True)
        for name in ('horizontal_margin', 'above_margin'):
            self.assertIs(type(policy[name]), int)
        for payload in prison_spatial.build(self.recipe()).values():
            self.assertNotIn(b'horizontal_margin', payload)
            self.assertNotIn(b'above_margin', payload)

    def test_generated_return_budget_is_live_and_distinct_from_earned_visits(self):
        folder = ROOT / 'resource-patches/data/skyweave_prison/prison_policy'
        policy = json.loads((folder / 'landings.json').read_text())
        self.assertEqual({'schema': 1, 'additional_chunks': 3, 'reach': 64}, policy)
        self.assertTrue(all(type(v) is int for v in policy.values()))
        self.assertFalse({'reach', 'additional_chunks'} & set(json.loads((folder / 'visits.json').read_text())))
        for payload in prison_spatial.build(self.recipe()).values():
            self.assertNotIn(b'additional_chunks', payload)
            self.assertNotIn(b'"reach"', payload)

    def test_shared_resource_builder_includes_the_exact_live_and_saved_inputs(self):
        collector = runpy.run_path(str(ROOT / 'scripts/build-resource-patches.py'))['resource_entries']
        entries = collector(ROOT / 'resource-patches')
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            count, _ = prison_spatial.generate(ROOT, shape_output=output, provisions=True)
            self.assertEqual(70, count)
            self.assertEqual(17, json.loads((output / prison_spatial.PROFILE).read_bytes())['construction']['version'])
            for file in (output / 'resource-patches').rglob('*.json'):
                self.assertEqual(file.read_bytes(), entries[file.relative_to(output / 'resource-patches').as_posix()])
        for name in ('landings', 'visits'):
            key = f'data/skyweave_prison/prison_policy/{name}.json'
            self.assertEqual((ROOT / 'resource-patches' / key).read_bytes(), entries[key])

    def test_command_block_items(self):
        assets = ROOT / 'resource-patches/assets/skyweave_prison'
        names = json.loads((assets / 'lang/en_us.json').read_text())
        for key, name in [('mirror', 'Mirror'), ('night_ceiling', 'Starry Night')]:
            self.assertEqual(name, names['block.skyweave_prison.' + key])
            model = json.loads((assets / f'models/item/{key}.json').read_text())
            self.assertEqual('skyweave_prison:block/' + key, model['parent'])
            self.assertTrue((assets / f'models/block/{key}.json').is_file())

    def test_ceiling_underside_has_a_stitched_sprite_and_local_vertex_light(self):
        builder = runpy.run_path(str(ROOT / 'scripts/build-resource-patches.py'))
        entries = builder['resource_entries'](ROOT / 'resource-patches')
        base = 'assets/skyweave_prison/'
        state = json.loads(entries[base + 'blockstates/night_ceiling.json'])
        self.assertEqual({'': {'model': 'skyweave_prison:block/night_ceiling'}}, state['variants'])
        model = json.loads(entries[base + 'models/block/night_ceiling.json'])
        namespace, sprite = model['textures']['all'].split(':')
        self.assertEqual('skyweave_prison', namespace)
        self.assertTrue(sprite.startswith('block/'))
        image = entries[f'assets/{namespace}/textures/{sprite}.png']
        self.assertTrue(image.startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertEqual((64, 64), tuple(int.from_bytes(image[i:i+4], 'big') for i in (16, 20)))
        cube, = model['elements']
        self.assertEqual(([0, 0, 0], [16, 16, 16]), (cube['from'], cube['to']))
        self.assertEqual({'up', 'down', 'north', 'south', 'west', 'east'}, set(cube['faces']))
        for side, face in cube['faces'].items():
            self.assertEqual(side, face['cullface'])
            self.assertEqual('#all', face['texture'])
            if side == 'down':
                self.assertEqual({'block_light': 13, 'sky_light': 0, 'ambient_occlusion': False, 'color': 'ff7297de'},
                                 face['neoforge_data'])
            else:
                self.assertNotIn('neoforge_data', face)

    def test_interior_revision_preserves_alpha_and_includes_mirror(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            prison_spatial.generate(ROOT, shape_output=out, alpha=True)
            prior = json.loads((out / prison_spatial.PROFILE).read_text())
            self.assertEqual(12, prior['construction']['version'])
            prison_spatial.generate(ROOT, shape_output=out, interiors=True)
            prison_spatial.generate(ROOT, check=True, shape_output=out, interiors=True)
            updated = json.loads((out / prison_spatial.PROFILE).read_text())
            prior['construction']['version'] = 13
            self.assertEqual(prior, updated)
            prison_spatial.generate(ROOT, shape_output=out, abyss=True)
            prison_spatial.generate(ROOT, check=True, shape_output=out, abyss=True)
            tall = json.loads((out / prison_spatial.PROFILE).read_text())
            updated['construction']['version'] = 14
            self.assertEqual(updated, tall)
            dim = json.loads((out / 'resource-patches/data/skyweave_prison/dimension_type/labyrinth.json').read_text())
            self.assertEqual((512, 512), (dim['height'], dim['logical_height']))
            prison_spatial.generate(ROOT, shape_output=out, braced=True)
            prison_spatial.generate(ROOT, check=True, shape_output=out, braced=True)
            updated['construction']['version'] = 15
            self.assertEqual(updated, json.loads((out / prison_spatial.PROFILE).read_text()))
            old = {p: p.read_bytes() for p in out.rglob('stores/*.json')}
            self.assertEqual(len(old), 22)
            prison_spatial.generate(ROOT, shape_output=out, reserves=True)
            prison_spatial.generate(ROOT, check=True, shape_output=out, reserves=True)
            self.assertEqual(old, {p: p.read_bytes() for p in old})
            self.assertEqual(16, json.loads((out / prison_spatial.PROFILE).read_text())['construction']['version'])
            tables = list(out.rglob('reserves/*.json'))
            self.assertEqual(22, len(tables))
            for table in tables:
                tier = int(table.stem[-1])
                pools = json.loads(table.read_text())['pools']
                self.assertEqual([1, 2, 1, 4][tier], len(pools))
                self.assertEqual(3 if tier == 3 else 1, sum('conditions' not in p for p in pools))
                for pool in pools:
                    self.assertEqual(1, pool['rolls'])
                    self.assertTrue(pool['entries'])
                    self.assertTrue(all(e['type'] == 'minecraft:item' for e in pool['entries']))
            legacy = {p: p.read_bytes() for p in tables}
            prison_spatial.generate(ROOT, shape_output=out, provisions=True)
            self.assertEqual(legacy, {p: p.read_bytes() for p in tables})
            current = json.loads((out / prison_spatial.PROFILE).read_text())['construction']
            self.assertEqual(17, current['version'])
            rules = current['shape']['dressing']['program']['rooms']
            for room, rule in rules.items():
                self.assertEqual(1000 if room == 'maintenance' else 1825, rule['score_permille'])
            self.assertEqual(22, len(list(out.rglob('provisions/*.json'))))
            for path in out.rglob('provisions/*.json'):
                pools = json.loads(path.read_text())['pools']
                if path.stem in ('scrap_0','food_1','medical_1'):
                    self.assertEqual(1, len(pools))
                for roll in pools:
                    for item in roll['entries']:
                        if item['name'] == 'chalk:chalk':
                            self.assertIn(path.stem, ('records_1','personal_1'))
                            self.assertNotIn('functions',item)
                            self.assertEqual(0.1, roll['conditions'][0]['chance'])
                        for fn in item.get('functions', []):
                            self.assertTrue(1 <= fn['count']['min'] < fn['count']['max'] <= 16)
            updated['construction']['version'] = 18
            with self.assertRaises(ValueError):
                prison_spatial.build(updated)
        assets = ROOT / 'resource-patches/assets/skyweave_prison'
        self.assertEqual('minecraft:block/cube_all', json.loads((assets / 'models/block/mirror.json').read_text())['parent'])
        dimension = json.loads((ROOT / 'resource-patches/data/skyweave_prison/dimension_type/labyrinth.json').read_text())
        self.assertIs(dimension['bed_works'], True)
        self.assertIs(dimension['natural'], False)
        self.assertEqual(18000, dimension['fixed_time'])

    def test_supply_counts_are_bounded(self):
        for token in ('iron_ingot*0', 'carrot*17', 'paper*', 'stick*1*1', 'air*-2', ''):
            with self.assertRaises(ValueError):
                prison_spatial.supply_pool(token)
        self.assertEqual(3, prison_spatial.supply_pool('coal*3')['entries'][0]['functions'][0]['count'])

    def test_night_ceiling_render_contract(self):
        root = ROOT / 'resource-patches'
        dimension = json.loads((root / 'data/skyweave_prison/dimension_type/labyrinth.json').read_text())
        self.assertEqual(18000, dimension['fixed_time'])
        self.assertIs(False, dimension['has_skylight'])
        assets = root / 'assets/skyweave_prison'
        fallback = json.loads((assets / 'models/block/night_ceiling.json').read_text())
        self.assertEqual('minecraft:block/cube_all', fallback['parent'])
        self.assertEqual('skyweave_prison:block/night_ceiling', fallback['textures']['all'])
        core = assets / 'shaders/core'
        program = json.loads((core / 'night_ceiling.json').read_text())
        for stage in ('vertex', 'fragment'):
            self.assertEqual('skyweave_prison:night_ceiling', program[stage])
        self.assertEqual(['Position'], program['attributes'])
        self.assertEqual([], program['samplers'])
        vertex = (core / 'night_ceiling.vsh').read_text()
        fragment = (core / 'night_ceiling.fsh').read_text()
        self.assertEqual(['SkyView', 'SkyProjection', 'SkyPixel'], [u['name'] for u in program['uniforms']])
        self.assertEqual({'name': 'SkyPixel', 'type': 'float', 'count': 2, 'values': [0, 0]},
                         program['uniforms'][2])
        self.assertIn('uniform vec2 SkyPixel;', vertex)
        for uniform in program['uniforms'][:2]:
            self.assertEqual('matrix4x4', uniform['type'])
            self.assertEqual(16, uniform['count'])
            self.assertEqual(16, len(uniform['values']))
            self.assertIn('uniform mat4 ' + uniform['name'] + ';', vertex)
        self.assertIn('in vec3 Position;', vertex)
        self.assertIn('out vec3 skyRay;', vertex)
        self.assertIn('in vec3 skyRay;', fragment)
        self.assertIn('normalize(skyRay)', fragment)
        # NightCeiling supplies these directly on the bound program.
        self.assertIn('uniform vec3 SkyMoon[64];', fragment)
        self.assertIn('uniform float SkyPhase;', fragment)
        self.assertIn('SkyMoon[cell.y * 8 + cell.x]', fragment)

    def test_ceiling_depth_bias_is_bounded_and_does_not_expand_the_opening(self):
        folder = ROOT / 'resource-patches/assets/skyweave_prison/shaders/core'
        vertex = (folder / 'night_ceiling.vsh').read_text()
        fragment = (folder / 'night_ceiling.fsh').read_text()
        self.assertIn('transpose(inverse(clip)) * vec4(0.0, 1.0, 0.0, -Position.y)', vertex)
        self.assertIn('dot(abs(plane.xy), SkyPixel) / max(abs(plane.z), 0.000001)', vertex)
        self.assertEqual(['gl_Position = clip * vec4(Position, 1.0);',
                          'gl_Position.z -= (0.00000024 + min(slope, 0.000002)) * gl_Position.w;'],
                         [line.strip() for line in vertex.splitlines() if line.strip().startswith('gl_Position')])
        self.assertNotIn('gl_FragDepth', fragment)
        # At the longest vertical court sightline even the capped bias must
        # stay behind a full block one metre below the backing face.
        for height in (27, 65, 97, 129):
            separation = .05 * (1 / (height - 1) - 1 / height)
            self.assertLess((.00000024 + .000002) / 2 + 1 / 2**24, separation)

    def test_prison_comparison_uses_the_selected_shader_recipe(self):
        recipe = json.loads((ROOT / 'overrides/client/config/skyweave/shaders/recipes'
                             / 'complementary-euphoria-skyweave.json').read_text())
        settings = dict(line.split('=', 1) for line in
                        (ROOT / 'overrides/common/config/iris.properties').read_text().splitlines()
                        if line and not line.startswith('#'))
        self.assertEqual(recipe['output'], settings['shaderPack'])
        self.assertEqual('Complementary Unbound r5.10.1 + Euphoria 1.11.7 + Skyweave 0.4.4.zip',
                         recipe['output'])
        self.assertEqual('false', settings['enableShaders'])
        self.assertEqual('false', settings['allowUnknownShaders'])

    def test_explicit_domains_reject_unknown_fields_boolean_numbers_and_invalid_ids(self):
        for key, value in [('schema', True), ('schema', 2), ('layout_revision', 4), ('layout_revision', 2), ('vertical_offset', -1),
                           ('vertical_offset', 65), ('salt', 2**63), ('identity', 'plain'), ('stairs', 'bad space:block')]:
            with self.subTest(key=key, value=value):
                recipe = self.recipe()
                recipe[key] = value
                with self.assertRaises(ValueError):
                    prison_spatial.build(recipe)
        for key in list(prison_spatial.FIELDS):
            recipe = self.recipe()
            del recipe[key]
            with self.assertRaises(ValueError):
                prison_spatial.build(recipe)
        recipe = self.recipe()
        recipe['unused'] = 'not silently ignored'
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)

    def test_court_contract_and_edited_policy_reach_the_dimension(self):
        recipe = self.recipe()
        recipe['construction']['lamp_interval'] = 8
        result = prison_spatial.build(recipe)
        self.assertEqual(result, prison_spatial.build(copy.deepcopy(recipe)))
        dimension = json.loads(result[prison_spatial.DIMENSION])
        self.assertEqual(3, dimension['generator']['layout_revision'])
        self.assertEqual(recipe['construction'], dimension['generator']['profile']['construction'])
        for field, value in [('reference_percent', 80), ('lamp_interval', True), ('version', 9), ('version', 6), ('version', 5), ('version', 4), ('version', 2), ('version', 1),
                             ('deck', 'dndecor:iron_catwalk'), ('trim', 'createdeco:iron_sheet_metal'),
                             ('table', 'refurbished_furniture:oak_table'), ('basin', 'refurbished_furniture:oak_basin'),
                             ('toilet', 'minecraft:tnt'), ('sink', 'minecraft:water'), ('unknown', 1)]:
            with self.subTest(field=field):
                bad = copy.deepcopy(recipe)
                bad['construction'][field] = value
                with self.assertRaises(ValueError):
                    prison_spatial.build(bad)
        del recipe['construction']
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)

    def test_furnished_and_unfurnished_contracts_are_distinct(self):
        recipe = self.recipe()
        original = prison_spatial.build(recipe)
        for key, value in [('communal_percent', 60), ('controlled_percent', False),
                           ('cell_cache_interval', 1), ('execution_percent', 11),
                           ('stove', 'minecraft:tnt'), ('desk', 'refurbished_furniture:oak_table')]:
            with self.subTest(key=key):
                bad = copy.deepcopy(recipe)
                bad['construction']['rooms'][key] = value
                with self.assertRaises(ValueError):
                    prison_spatial.build(bad)
        del recipe['construction']['node_levels']
        del recipe['construction']['routes']
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        del recipe['construction']['cell_masonry']
        del recipe['construction']['galleries']
        recipe['construction']['version'] = 2
        furnished = prison_spatial.build(recipe)
        self.assertNotEqual(original, furnished)
        self.assertNotIn('routes', json.loads(furnished[prison_spatial.PROFILE])['construction'])
        del recipe['construction']['rooms']
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 1
        legacy = prison_spatial.build(recipe)
        self.assertNotEqual(original, legacy)
        self.assertNotIn('rooms', json.loads(legacy[prison_spatial.PROFILE])['construction'])

    def test_elevation_weights_reach_all_saved_consumers(self):
        recipe = self.recipe()
        recipe['construction']['version'] = 6
        del recipe['construction']['routes']['paired_percent']
        levels = recipe['construction'].pop('node_levels')
        self.assertEqual({'middle_percent': 45, 'upper_percent': 35}, levels)
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 5
        previous = prison_spatial.build(recipe)
        recipe['construction']['node_levels'] = levels
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 6
        for value in (None, {}, {'middle_percent': 12}, dict(levels, extra=1),
                      *(dict(levels, upper_percent=v) for v in (-1, 0, True, 1.5, 55, 99, '30'))):
            recipe['construction']['node_levels'] = value
            with self.assertRaises(ValueError):
                prison_spatial.build(recipe)
        recipe['construction']['node_levels'] = dict(levels, middle_percent=60)
        for path, data in prison_spatial.build(recipe).items():
            current = json.loads(data)
            profile = current.get('generator', current)
            policy = profile.get('profile', profile)['construction']
            self.assertEqual(6, policy['version'])
            self.assertEqual({'middle_percent': 60, 'upper_percent': 35}, policy.pop('node_levels'))
            policy['version'] = 5
            self.assertEqual(json.loads(previous[path]), current)

    def test_housing_masonry_requires_new_saved_identity_in_all_consumers(self):
        recipe = self.recipe()
        del recipe['construction']['routes']['paired_percent']
        del recipe['construction']['node_levels']
        recipe['construction']['version'] = 5
        current = prison_spatial.build(recipe)
        for value in (None, 'create:cut_andesite_bricks', 'minecraft:tnt', 'createdeco:iron_sheet_metal'):
            wrong = copy.deepcopy(recipe)
            wrong['construction']['cell_masonry'] = value
            with self.assertRaises(ValueError):
                prison_spatial.build(wrong)
        del recipe['construction']['cell_masonry']
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 4
        previous = prison_spatial.build(recipe)
        for path, data in current.items():
            new = json.loads(data)
            profile = new.get('generator', new)
            policy = profile.get('profile', profile)['construction']
            self.assertEqual(5, policy['version'])
            self.assertEqual('create:small_andesite_bricks', policy.pop('cell_masonry'))
            policy['version'] = 4
            self.assertEqual(json.loads(previous[path]), new)

    def test_high_galleries_have_a_new_saved_construction_identity(self):
        recipe = self.recipe()
        del recipe['construction']['routes']['paired_percent']
        del recipe['construction']['node_levels']
        del recipe['construction']['cell_masonry']
        recipe['construction']['version'] = 4
        current = prison_spatial.build(recipe)
        finishes = recipe['construction'].pop('galleries')
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 3
        previous = prison_spatial.build(recipe)
        for path, data in current.items():
            self.assertEqual(1, data.count(b'"version": 4'))
            before = json.loads(previous[path])
            now = json.loads(data)
            profile = now.get('generator', now).get('profile', now)
            self.assertEqual(finishes, profile['construction'].pop('galleries'))
            profile['construction']['version'] = 3
            self.assertEqual(before, now)
        invalid = copy.deepcopy(recipe)
        invalid['construction']['galleries'] = finishes
        with self.assertRaises(ValueError):
            prison_spatial.build(invalid)
        invalid['construction']['version'] = 4
        for field in ('iron', 'masonry', 'bench', 'unknown'):
            invalid['construction']['galleries'] = {**finishes, field: 'minecraft:tnt'}
            with self.assertRaises(ValueError):
                prison_spatial.build(invalid)
        for field in ('routes', 'rooms'):
            incomplete = copy.deepcopy(recipe)
            del incomplete['construction'][field]
            for version in (3, 4):
                incomplete['construction']['version'] = version
                if version == 4:
                    incomplete['construction']['galleries'] = finishes
                with self.assertRaises(ValueError):
                    prison_spatial.build(incomplete)

    def test_wall_facing_tanks_change_only_the_saved_construction_version(self):
        recipe = self.recipe()
        self.assertEqual(8, recipe['construction']['version'])
        current = prison_spatial.build(recipe)
        recipe['construction']['version'] = 7
        previous = prison_spatial.build(recipe)
        self.assertEqual(previous.keys(), current.keys())
        for path, data in current.items():
            self.assertEqual(1, data.count(b'"version": 8'))
            self.assertEqual(previous[path], data.replace(b'"version": 8', b'"version": 7'))
            self.assertIn(b'"toilet": "refurbished_furniture:white_toilet"', data)

    def test_paired_routes_have_a_distinct_saved_policy(self):
        recipe = self.recipe()
        routes = recipe['construction']['routes']
        self.assertEqual(65, routes.pop('paired_percent'))
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 6
        previous = prison_spatial.build(recipe)
        routes['paired_percent'] = 65
        with self.assertRaises(ValueError):
            prison_spatial.build(recipe)
        recipe['construction']['version'] = 7
        for value in (None, True, '60', 25.5, -1, 101):
            routes['paired_percent'] = value
            with self.assertRaises(ValueError):
                prison_spatial.build(recipe)
        for value in (0, 65, 100):
            routes['paired_percent'] = value
            for path, data in prison_spatial.build(recipe).items():
                current = json.loads(data)
                profile = current.get('generator', current)
                policy = profile.get('profile', profile)['construction']
                self.assertEqual(7, policy['version'])
                self.assertEqual(value, policy['routes'].pop('paired_percent'))
                policy['version'] = 6
                self.assertEqual(json.loads(previous[path]), current)

    def test_connected_routes_require_saved_bounds_and_reach_consumer(self):
        recipe = self.recipe()
        self.assertEqual(8, recipe['construction']['version'])
        for key, value in [('edge_spread', 7), ('edge_spread', 41), ('raised_percent', -1),
                           ('raised_percent', True), ('upper_crossing_percent', 101), ('extra', 1)]:
            bad = copy.deepcopy(recipe)
            bad['construction']['routes'][key] = value
            with self.assertRaises(ValueError):
                prison_spatial.build(bad)
        edited = copy.deepcopy(recipe)
        edited['construction']['routes'].update(edge_spread=40, raised_percent=0, upper_crossing_percent=100)
        result = prison_spatial.build(edited)
        self.assertNotEqual(result, prison_spatial.build(recipe))
        generator = json.loads(result[prison_spatial.DIMENSION])['generator']
        self.assertEqual(edited['construction'], generator['profile']['construction'])

    def test_room_supplies_and_scenery_survive_both_resource_patches_retirement_owners(self):
        builder = runpy.run_path(str(ROOT / 'scripts/build-resource-patches.py'))
        entries = builder['resource_entries'](ROOT / 'resource-patches')
        for function, source in [('add_refurbished_furniture', 'refurbished-furniture'),
                                 ('add_content_retirements', 'content-retirements')]:
            builder[function](entries, json.loads((ROOT / 'authoring' / (source + '.json')).read_text()))

        def disabled(kind):
            tag = f'data/skyweave_compat/tags/{kind}/disabled_furniture_{kind}s.json'
            return {entry['id'] for entry in json.loads(entries[tag])['values']}

        profile = json.loads(entries[Path(prison_spatial.PROFILE).relative_to('resource-patches').as_posix()])
        fittings = profile['construction']
        blocks = {value for group in (profile, fittings, fittings['rooms'], fittings['galleries'])
                  for value in group.values() if isinstance(value, str)}
        self.assertIn('dndecor:iron_catwalk', disabled('block'))
        self.assertIn('kaleidoscope_cookery:table_oak', blocks)
        self.assertIn('refurbished_furniture:white_toilet', blocks)
        self.assertIn('create:small_andesite_bricks', blocks)
        self.assertTrue({'create:cut_andesite_bricks', 'create:industrial_iron_block', 'minecraft:oak_slab'} <= blocks)
        self.assertFalse(blocks & disabled('block'))
        supplies = set()
        for name in ('food', 'medical', 'laundry', 'staff', 'service'):
            key = f'data/skyweave_prison/loot_table/rooms/{name}.json'
            self.assertEqual((ROOT / 'resource-patches' / key).read_bytes(), entries[key])
            for pool in json.loads(entries[key])['pools']:
                supplies.update(entry['name'] for entry in pool['entries'])
        self.assertTrue({'minecraft:potion', 'kaleidoscope_cookery:dumpling'} <= supplies)
        self.assertIn('dndecor:iron_catwalk', disabled('item'))
        self.assertFalse(supplies & disabled('item'))

    def test_room_cache_budgets_and_native_components(self):
        folder = ROOT / 'resource-patches/data/skyweave_prison/loot_table/rooms'
        budgets = {'food': (1, 3), 'laundry': (1, 3), 'medical': (1, 2), 'service': (1, 3), 'staff': (2, 4)}
        self.assertEqual(set(budgets), {f.stem for f in folder.glob('*.json')})
        for name, budget in budgets.items():
            table = json.loads((folder / (name + '.json')).read_text())
            self.assertEqual('minecraft:chest', table['type'])
            primary, *extras = table['pools']
            self.assertEqual(budget, (primary['rolls']['min'], primary['rolls']['max']))
            self.assertEqual(3, primary['functions'][0]['count']['max'])
            self.assertEqual(int(name in ('staff', 'medical')), len(extras))
            if extras:
                self.assertEqual(1, extras[0]['rolls'])
                item, = extras[0]['entries']
                if name == 'medical':
                    self.assertEqual('minecraft:potion', item['name'])
                    self.assertEqual([{'function': 'minecraft:set_potion', 'id': 'minecraft:healing'}], item['functions'])
                else:
                    self.assertEqual('minecraft:shears', item['name'])

    def test_native_supplies_have_no_nested_rewards_or_unbounded_counts(self):
        folder = ROOT / 'resource-patches/data/skyweave_prison/loot_table/rooms'
        supplies = {
            'food': ['minecraft:bread', 'minecraft:baked_potato', 'kaleidoscope_cookery:cooked_rice',
                     'kaleidoscope_cookery:dumpling'],
            'laundry': ['minecraft:string', 'minecraft:white_wool', 'minecraft:light_gray_wool'],
            'medical': ['minecraft:honey_bottle', 'minecraft:glass_bottle'],
            'service': ['minecraft:stick', 'minecraft:string', 'minecraft:coal', 'minecraft:iron_nugget'],
            'staff': ['minecraft:iron_nugget', 'minecraft:copper_ingot', 'minecraft:paper', 'minecraft:book'],
        }
        for name, items in supplies.items():
            with self.subTest(room=name):
                table = json.loads((folder / (name + '.json')).read_text())
                self.assertEqual({'type', 'pools'}, set(table))
                primary, *rare = table['pools']
                self.assertEqual({'rolls', 'entries', 'functions'}, set(primary))
                self.assertEqual('minecraft:uniform', primary['rolls']['type'])
                self.assertCountEqual([{'type': 'minecraft:item', 'name': item} for item in items], primary['entries'])
                self.assertEqual([{'function': 'minecraft:set_count',
                                   'count': {'type': 'minecraft:uniform', 'min': 1, 'max': 3}}], primary['functions'])
                for pool in rare:
                    self.assertEqual({'rolls', 'conditions', 'entries'}, set(pool))
                    self.assertEqual([{'condition': 'minecraft:random_chance',
                                       'chance': {'staff': 0.25, 'medical': 0.35}[name]}], pool['conditions'])
                    entry, = pool['entries']
                    self.assertEqual('minecraft:item', entry['type'])
                    self.assertEqual({'type', 'name', 'functions'} if name == 'medical' else {'type', 'name'}, set(entry))

    def test_generation_check_refuses_stale_outputs_without_rewriting_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'authoring').mkdir()
            (root / 'authoring/prison-spatial.json').write_text(json.dumps(self.recipe()))
            self.assertEqual((3, 3), prison_spatial.generate(root))
            self.assertEqual((3, 0), prison_spatial.generate(root, check=True))
            profile = root / prison_spatial.PROFILE
            profile.write_text('retained stale input')
            with self.assertRaises(ValueError):
                prison_spatial.generate(root, check=True)
            self.assertEqual('retained stale input', profile.read_text())

    def test_old_and_inhabited_layouts_remain_explicitly_distinct(self):
        outputs=[]
        for revision in (1, 2):
            recipe = self.recipe()
            del recipe['construction']
            recipe.update(identity='skyweave_prison:spatial_review', layout_revision=revision)
            generated=prison_spatial.build(recipe)
            generator=json.loads(generated[prison_spatial.GENERATOR])
            self.assertEqual(revision,generator['layout_revision'])
            outputs.append(generated)
        self.assertEqual(outputs[0][prison_spatial.PROFILE],outputs[1][prison_spatial.PROFILE])
        self.assertNotEqual(outputs[0][prison_spatial.GENERATOR],outputs[1][prison_spatial.GENERATOR])


class ShapePreviewTest(unittest.TestCase):
    def setUp(self):
        self.source = json.loads((ROOT / 'authoring/prison-spatial.json').read_text())
        self.shape = json.loads((ROOT / 'authoring/prison-shape.json').read_text())

    def test_preview_produces_a_distinct_complete_profile(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            self.assertEqual((3, 3), prison_spatial.generate(ROOT, shape_output=path))
            self.assertEqual((3, 0), prison_spatial.generate(ROOT, True, path))
            profile = json.loads((path / prison_spatial.PROFILE).read_text())
            self.assertEqual(self.shape, profile['construction']['shape'])
            self.assertEqual(9, profile['construction']['version'])
            generator = json.loads((path / prison_spatial.GENERATOR).read_text())
            self.assertEqual(profile, generator['profile'])
            self.assertEqual(generator, json.loads((path / prison_spatial.DIMENSION).read_text())['generator'])
            self.assertEqual(8, self.source['construction']['version'])

    def test_dressed_preview_is_versioned_and_isolated(self):
        dressing = json.loads((ROOT / 'authoring/prison-dressing.json').read_text())
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            self.assertEqual((3, 3), prison_spatial.generate(ROOT, shape_output=path, dressed=True))
            self.assertEqual((3, 0), prison_spatial.generate(ROOT, True, path, True))
            profile = json.loads((path / prison_spatial.PROFILE).read_text())
            self.assertEqual(10, profile['construction']['version'])
            self.assertEqual(self.shape | {'dressing': dressing}, profile['construction']['shape'])
            generator = json.loads((path / prison_spatial.GENERATOR).read_text())
            self.assertEqual(profile, generator['profile'])
            self.assertEqual(generator, json.loads((path / prison_spatial.DIMENSION).read_text())['generator'])
        with self.assertRaises(ValueError):
            prison_spatial.generate(ROOT, dressed=True)
        for key, maximum in prison_spatial.DRESSING_LIMITS.items():
            for value in [0, maximum]:
                prison_spatial.build(prison_spatial.shaped(self.source, self.shape, dressing | {key: value}))
            for value in [-1, maximum + 1, True, '1', 1.5]:
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    prison_spatial.build(prison_spatial.shaped(self.source, self.shape, dressing | {key: value}))
        for bad in [{}, dressing | {'unknown': 1}]:
            with self.assertRaises(ValueError):
                prison_spatial.build(prison_spatial.shaped(self.source, self.shape, bad))
        for version in (8, 9):
            recipe = prison_spatial.shaped(self.source, self.shape, dressing)
            recipe['construction']['version'] = version
            with self.assertRaises(ValueError):
                prison_spatial.build(recipe)

    def test_reject_relabeling_and_invalid_shape(self):
        for change in [{'levels': 6, 'separation': 36}, {'height': 13, 'separation': 12},
                       {'wings': True}, {'width': 10}, {'room_count': 9}, {'court_height': 90},
                       {'link_reach': 330}, {'extra': 1}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                prison_spatial.build(prison_spatial.shaped(self.source, self.shape | change))
        self.source['construction']['shape'] = self.shape
        with self.assertRaises(ValueError):
            prison_spatial.build(self.source)


if __name__ == '__main__':
    unittest.main()


class OccupiedWingsTest(unittest.TestCase):
    def test_reproducible_store_tables_and_opt_in_profile(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertEqual((25, 25), prison_spatial.generate(ROOT, False, root, occupied=True))
            self.assertEqual((25, 0), prison_spatial.generate(ROOT, True, root, occupied=True))
            profile = json.loads((root / prison_spatial.PROFILE).read_text())
            self.assertEqual(11, profile['construction']['version'])
            rules = profile['construction']['shape']['dressing']['program']['rooms']
            tables = list(root.rglob('stores/*.json'))
            self.assertEqual(22, len(tables))
            names = {p.stem for p in tables}
            for rule in rules.values():
                for tier in range(1, rule['top'] + 1):
                    self.assertIn(f"{rule['pool']}_{tier}", names)
            for path in tables:
                pool = json.loads(path.read_text())['pools'][0]
                self.assertEqual(1, pool['rolls'])
                for entry in pool['entries']:
                    name = entry.get('name', '')
                    self.assertNotIn('simulated', name)
                    if name == 'minecraft:heart_of_the_sea':
                        self.assertEqual('personal_3', path.stem)
                    if 'brass' in name:
                        self.assertTrue(path.stem.endswith('_3'))
            with self.assertRaises(ValueError):
                prison_spatial.generate(ROOT, False, occupied=True)

    def test_program_rejects_incomplete_or_unsafe_rules(self):
        program = json.loads((ROOT / 'authoring/prison-program.json').read_text())
        for field, value in [('occupation', True), ('falloff', 1), ('loot_scale', 201), ('rooms', {})]:
            with self.assertRaises(ValueError):
                prison_spatial.validate_program({**program, field: value})
        for field, value in [('pool', 'unknown'), ('score', -1), ('top', 4), ('weight', 101)]:
            invalid = copy.deepcopy(program)
            invalid['rooms']['forge'][field] = value
            with self.assertRaises(ValueError):
                prison_spatial.validate_program(invalid)

    def test_regional_alternate_and_bundle_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            prison_spatial.generate(ROOT, shape_output=out, alpha=True)
            prison_spatial.generate(ROOT, check=True, shape_output=out, alpha=True)
            policy = json.loads(next(out.rglob('prison_profile/spatial_review.json')).read_text())['construction']
            self.assertEqual(12, policy['version'])
            program = policy['shape']['dressing']['program']
            self.assertEqual(768, program['region_pitch'])
            self.assertEqual(3, program['rooms']['pantry']['top'])
            for pitch in (511, 2049, True):
                with self.assertRaises(ValueError):
                    prison_spatial.validate_program({**program, 'region_pitch': pitch}, True)
            for table in out.rglob('stores/*.json'):
                raw = table.read_text()
                self.assertNotIn('simulated:', raw)
                if 'kaleidoscope_cookery:' in raw:
                    self.assertIn(table.stem, ('food_2', 'food_3'))
                if 'brass' in raw:
                    self.assertTrue(table.stem.endswith('_3'))
            for invalid in ([0, ['stick']], [101, ['paper']], [30, ['stick stick stick stick']]):
                with self.assertRaises(ValueError):
                    prison_spatial.contextual([], invalid)
