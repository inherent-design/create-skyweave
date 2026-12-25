"""Build the spatial Prison profile and dimension defaults; never edit saved worlds."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'resource-patches/data/skyweave_prison/prison_profile/spatial_review.json'
GENERATOR = 'resource-patches/data/skyweave_prison/prison_generator/spatial_review.json'
DIMENSION = 'resource-patches/data/skyweave_prison/dimension/labyrinth.json'


def store_path(folder, pool, tier):
    return f'resource-patches/data/skyweave_prison/loot_table/{folder}/{pool}_{tier}.json'


def tiers_for(pool):
    return (0,) if pool == 'scrap' else (1, 2, 3)


def owned_paths(root):
    """Exact construction 17 outputs. The dimension type remains a reviewed input."""
    tables = {store_path(folder, pool, tier)
              for folder in ('stores', 'reserves', 'provisions')
              for pool in POOLS for tier in tiers_for(pool)}
    return {PROFILE, GENERATOR, DIMENSION} | tables


FIELDS = {'identity', 'schema', 'layout_revision', 'salt', 'vertical_offset', 'wall', 'floor', 'detail', 'light', 'stairs'}


# Each role has a specific placement contract. Adding a role or a new state
# requires a matching native adapter and its collision/use checks.
FITTINGS = {
    'trim': 'dndecor:andesite_sheet_metal',
    'deck': 'createdeco:industrial_iron_catwalk',
    'table': 'kaleidoscope_cookery:table_oak',
    'basin': 'refurbished_furniture:white_basin',
    'sink': 'refurbished_furniture:white_kitchen_sink',
    'toilet': 'refurbished_furniture:white_toilet',
}


def validate_rooms(rooms):
    limits = {'communal_percent': (1, 98), 'controlled_percent': (1, 98),
              'third_wing_percent': (0, 100), 'execution_percent': (0, 10),
              'cell_cache_interval': (12, 96)}
    if (not isinstance(rooms, dict) or set(rooms) != limits.keys() | {'stove', 'desk'}
            or rooms['stove'] != 'kaleidoscope_cookery:stove'
            or rooms['desk'] != 'refurbished_furniture:oak_desk'):
        raise ValueError('Unsupported Prison room fittings')
    for field, (low, high) in limits.items():
        if type(rooms[field]) is not int or not low <= rooms[field] <= high:
            raise ValueError('Unsupported room setting: ' + field)
    if rooms['communal_percent'] + rooms['controlled_percent'] >= 100:
        raise ValueError('Segmented housing needs a positive weight')


SHAPE_LIMITS = {
    'room_count': (10, 32), 'wings': (1, 5), 'levels': (2, 6), 'separation': (12, 36),
    'width': (3, 9), 'height': (3, 13), 'crosslinks': (0, 4), 'service_routes': (0, 3),
    'secondary_courts': (0, 2), 'void_layers': (0, 4), 'link_reach': (336, 448), 'court_height': (0, 153),
}


DRESSING_LIMITS = {
    'detail_percent': 100, 'furniture_percent': 100, 'variant': 65535,
    'detail_blocks': 2048, 'extra_fittings': 8, 'lamps': 16,
}


def validate_shape(shape):
    if not isinstance(shape, dict) or shape.keys() != SHAPE_LIMITS.keys():
        raise ValueError('Construction 9 requires the complete shape settings')
    for field, (low, high) in SHAPE_LIMITS.items():
        if type(shape[field]) is not int or not low <= shape[field] <= high:
            raise ValueError('Invalid shape setting: ' + field)
    if shape['court_height'] not in (0, 27, 65, 97, 129, 153):
        raise ValueError('Unsupported court height')
    if 6 + (shape['levels'] - 1) * shape['separation'] > 150 or shape['height'] + 2 > shape['separation']:
        raise ValueError('Stack exceeds the district or leaves insufficient headroom')


def shaped(recipe, shape, dressing=None):
    policy = recipe['construction']
    if policy['version'] != 8 or 'shape' in policy:
        raise ValueError('Tuning requires a construction 8 baseline')
    if dressing is not None:
        shape = {**shape, 'dressing': dressing}
    return {**recipe, 'construction': {**policy, 'version': 10 if dressing is not None else 9, 'shape': shape}}


def validate_construction(recipe):
    policy = recipe['construction']
    if isinstance(policy, dict) and policy.get('version') in (9, 10, 11, 12, 13, 14, 15, 16, 17):
        shape = policy.get('shape')
        if policy['version'] >= 10:
            values = shape.get('dressing') if isinstance(shape, dict) else None
            if policy['version'] >= 11:
                if not isinstance(values, dict):
                    raise ValueError('Missing dressing settings')
                values = values.copy()
                validate_program(values.pop('program', None), policy['version'] >= 12, policy['version'] >= 17)
            if not isinstance(values, dict) or values.keys() != DRESSING_LIMITS.keys():
                raise ValueError('Construction 10 requires the complete dressing settings')
            for key, high in DRESSING_LIMITS.items():
                if type(values[key]) is not int or not 0 <= values[key] <= high:
                    raise ValueError('Invalid dressing setting: ' + key)
            shape = {k: v for k, v in shape.items() if k != 'dressing'}
        validate_shape(shape)
        policy = {k: v for k, v in policy.items() if k != 'shape'}
    limits = {'version': (1, 17), 'reference_percent': (1, 98),
              'monumental_percent': (1, 98), 'lamp_interval': (6, 12)}
    if isinstance(policy, dict) and policy.get('version') in (6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
        levels = policy.get('node_levels')
        if (not isinstance(levels, dict) or levels.keys() != {'middle_percent', 'upper_percent'}
                or any(type(v) is not int or not 1 <= v <= 98 for v in levels.values())
                or sum(levels.values()) >= 100):
            raise ValueError('All three return chamber heights require positive integer weights')
        policy = {k: v for k, v in policy.items() if k != 'node_levels'}
    if isinstance(policy, dict) and policy.get('version') in (5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
        if policy.get('cell_masonry') != 'create:small_andesite_bricks':
            raise ValueError('Construction 5 and later require small andesite bricks for housing')
        policy = {k: v for k, v in policy.items() if k != 'cell_masonry'}
    if isinstance(policy, dict) and policy.get('version') in (4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
        if policy.get('galleries') != {'masonry': 'create:cut_andesite_bricks',
                                       'iron': 'create:industrial_iron_block', 'bench': 'minecraft:oak_slab'}:
            raise ValueError('Construction 4 through 9 require the exact gallery materials')
        policy = {k: v for k, v in policy.items() if k != 'galleries'}
    if isinstance(policy, dict) and policy.get('version') in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
        routes = policy.get('routes')
        bounds = {'edge_spread': (8, 40), 'raised_percent': (0, 100), 'upper_crossing_percent': (0, 100)}
        if policy['version'] in (7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
            bounds['paired_percent'] = (0, 100)
        if not isinstance(routes, dict) or routes.keys() != bounds.keys():
            raise ValueError('Construction 3 through 9 require the exact route settings')
        for field, (low, high) in bounds.items():
            if type(routes[field]) is not int or not low <= routes[field] <= high:
                raise ValueError('Unsupported route setting: ' + field)
        policy = {k: v for k, v in policy.items() if k != 'routes'}
    if isinstance(policy, dict) and policy.get('version') in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
        validate_rooms(policy.get('rooms'))
        policy = {k: v for k, v in policy.items() if k != 'rooms'}
    if (recipe['identity'] != 'skyweave_prison:court_network' or recipe['vertical_offset'] != 32
            or not isinstance(policy, dict) or set(policy) != FITTINGS.keys() | limits.keys()):
        raise ValueError('Unsupported court network profile')
    for field, (low, high) in limits.items():
        if type(policy[field]) is not int or not low <= policy[field] <= high:
            raise ValueError('Unsupported construction setting: ' + field)
    if policy['reference_percent'] + policy['monumental_percent'] >= 100:
        raise ValueError('Tall courts must retain a positive weight')
    for role, block in FITTINGS.items():
        if policy[role] != block:
            raise ValueError('Unsupported fitting for ' + role)


def build(recipe):
    network = isinstance(recipe, dict) and recipe.get('layout_revision') == 3
    if not isinstance(recipe, dict) or set(recipe) != (FIELDS | {'construction'} if network else FIELDS):
        raise ValueError('Spatial review requires its exact profile fields')
    if network:
        validate_construction(recipe)
    elif recipe['identity'] == 'skyweave_prison:court_network':
        raise ValueError('The court network requires revision 3')
    for field in ('identity', 'wall', 'floor', 'detail', 'light', 'stairs'):
        value = recipe[field]
        if not isinstance(value, str) or len(value) > 160 or not re.fullmatch('[a-z0-9_.-]+:[a-z0-9_./-]+', value):
            raise ValueError('Spatial profile needs a namespaced identifier: ' + field)
    for field, low, high in [('schema', 1, 1), ('layout_revision', 1, 3),
                             ('vertical_offset', 0, 64), ('salt', -(2**63), 2**63-1)]:
        if type(recipe[field]) is not int or not low <= recipe[field] <= high:
            raise ValueError('Unsupported spatial profile setting: ' + field)
    profile = {k: v for k, v in recipe.items() if k != 'layout_revision'}
    generator = {'type': 'skyweave_prison:spatial_labyrinth', 'layout_revision': recipe['layout_revision'],
                 'biome_source': {'type': 'minecraft:fixed', 'biome': 'minecraft:the_void'}, 'profile': profile}
    return {name: (json.dumps(value, indent=2) + '\n').encode()
            for name, value in ((PROFILE, profile), (GENERATOR, generator),
                                (DIMENSION, {'type': 'skyweave_prison:labyrinth', 'generator': generator}))}


ROOMS = set("""double gallery split radial dorm isolation checkpoint guard admin kitchen mess restroom showers
janitor maintenance laundry intake infirmary visitation forge cloth workshop archive library chapel execution pantry
changing holding interview loading plant exercise recreation morgue evidence lift""".split())
POOLS = {'scrap', 'personal', 'tools', 'records', 'food', 'supplies', 'cloth', 'medical'}


def validate_program(program, regional=False, provisions=False):
    limits = {k: (0, 100) for k in ('institution', 'occupation', 'decay', 'annex', 'rupture', 'exposure')}
    if regional:
        limits['region_pitch'] = (512, 2048)
    limits.update(repeat_limit=(1, 6), loot_scale=(0, 200), falloff=(2, 16))
    if not isinstance(program, dict) or program.keys() != limits.keys() | {'rooms'}:
        raise ValueError('Incomplete room program')
    for k, (low, high) in limits.items():
        if type(program[k]) is not int or not low <= program[k] <= high:
            raise ValueError('Invalid room program setting ' + k)
    if not isinstance(program['rooms'], dict) or program['rooms'].keys() != ROOMS:
        raise ValueError('Expected all prison room rules')
    for name, rule in program['rooms'].items():
        if (not isinstance(rule, dict) or rule.keys() != ({'weight', 'score', 'top', 'pool'}
                | ({'score_permille'} if provisions else set()))
                or provisions and (type(rule['score_permille']) is not int or not 1 <= rule['score_permille'] <= 4000)
                or rule['pool'] not in POOLS or any(type(rule[k]) is not int or not 0 <= rule[k] <= high
                    for k, high in [('weight', 100), ('score', 100), ('top', 3)])
                or bool(rule['score']) != bool(rule['top']) or rule['pool'] == 'scrap' and rule['top']):
            raise ValueError('Invalid prison rule for ' + name)


def contextual(entries, find):
    chance, bundles = find
    if type(chance) is not int or not 1 <= chance <= 100 or not bundles or len(bundles) > 16:
        raise ValueError('Invalid find frequency or bundle count')
    alternatives = []
    for index, group in enumerate(bundles):
        items = group.split()
        if not 1 <= len(items) <= 3:
            raise ValueError('Expected one to three items')
        children = []
        for item in items:
            key = item if ':' in item else 'minecraft:' + item
            if not re.fullmatch(r'(minecraft|create|chalk|kaleidoscope_cookery):[a-z0-9_]+', key):
                raise ValueError('Invalid find ' + key)
            children.append({'type': 'minecraft:item', 'name': key})
        bundle = {'type': 'minecraft:loot_table', 'value': {'pools': [{'rolls': 1, 'entries': [child]} for child in children]}}
        if index + 1 < len(bundles):
            bundle['conditions'] = [{'condition': 'minecraft:random_chance', 'chance': 1 / (len(bundles) - index)}]
        alternatives.append(bundle)
    # Preserve relative weights in the original pool when no find is chosen.
    return [{'rolls': 1, 'entries': [{'type': 'minecraft:alternatives', 'children': [
        {'type': 'minecraft:alternatives', 'conditions': [{'condition': 'minecraft:random_chance', 'chance': chance / 100}],
         'children': alternatives}, {'type': 'minecraft:group', 'children': entries}]}]}]


def stores(data, finds=None):
    if not isinstance(data, dict) or data.keys() != POOLS:
        raise ValueError('Missing prison store pool')
    output = {}
    for pool, tiers in data.items():
        if pool == 'scrap':
            tiers = [' '.join(tiers)]
        elif len(tiers) != 3:
            raise ValueError('Expected three useful tiers per pool')
        for level, items in enumerate(tiers, start=int(pool != 'scrap')):
            entries = []
            for item in items.split():
                if item == '-':
                    entries.append({'type': 'minecraft:empty'})
                else:
                    key = item if ':' in item else 'minecraft:' + item
                    if not re.fullmatch(r'(minecraft|create):[a-z0-9_]+', key):
                        raise ValueError('Invalid Prison item ' + item)
                    entries.append({'type': 'minecraft:item', 'name': key})
            if not entries:
                raise ValueError('Empty pool ' + pool)
            if level == 3 and pool == 'personal':
                for entry in entries:
                    entry['weight'] = 32
                entries.append({'type': 'minecraft:item', 'name': 'minecraft:heart_of_the_sea'})
            table = {'type': 'minecraft:chest', 'pools': [{'rolls': 1, 'entries': entries}]}
            if finds and (find := finds.pop(f'{pool}_{level}', None)):
                table['pools'] = contextual(entries, find)
            path = store_path('stores', pool, level)
            output[path] = (json.dumps(table, indent=2) + '\n').encode()
    if finds:
        raise ValueError('Unknown find table')
    return output


def supply_pool(items, chance=100):
    entries = []
    for token in items.split():
        item, marker, count = token.partition('*')
        key = item if ':' in item else 'minecraft:' + item
        if not re.fullmatch(r'(minecraft|create|chalk|kaleidoscope_cookery):[a-z0-9_]+', key):
            raise ValueError('Invalid supply ' + token)
        entry = {'type': 'minecraft:item', 'name': key}
        if marker:
            if not count.isdecimal() or not 1 <= int(count) <= 16:
                raise ValueError('Invalid stack ' + token)
            entry['functions'] = [{'function': 'minecraft:set_count', 'count': int(count)}]
        entries.append(entry)
    if not entries:
        raise ValueError('Empty supply pool')
    result = {'rolls': 1, 'entries': entries}
    if chance < 100:
        result['conditions'] = [{'condition': 'minecraft:random_chance', 'chance': chance / 100}]
    return result


def reserve_tables(stock, tuning, finds, provisions=False):
    """Keep previous construction tables intact. A decorated pot can pay exactly one stack."""
    if any(tuning[k].keys() != POOLS - {'scrap'} for k in ('common', 'pots')):
        raise ValueError('Expected common and pot selections for each room pool')
    output = {}
    for pool in sorted(POOLS):
        for tier in tiers_for(pool):
            if tier == 0:
                pools = [supply_pool(tuning['scrap'])]
            elif tier == 1:
                pools = [supply_pool(tuning['common'][pool]), supply_pool(tuning['bonus'], 35)]
                if pool in ('personal', 'records'):
                    pools[1] = supply_pool(tuning['bonus'] + ' chalk:chalk', 25)
            elif tier == 2:
                pools = [supply_pool(tuning['pots'][pool])]
            else:
                reward = supply_pool(stock[pool][2])
                if pool == 'personal':
                    for entry in reward['entries']:
                        entry['weight'] = 32
                    reward['entries'].append({'type': 'minecraft:item', 'name': 'minecraft:heart_of_the_sea'})
                pools = [reward, supply_pool(tuning['common'][pool]), supply_pool(tuning['pots'][pool])]
                if pool == 'food':
                    pools.append(supply_pool('kaleidoscope_cookery:oil', finds['food_3'][0]))
                else:
                    pools.append(supply_pool(tuning['bonus'], 40))
            if provisions:
                # Pots pay one stack. Keep chalk out of the general bonus pool.
                if tier == 1 and pool in ('food', 'medical'):
                    pools = pools[:1]
                if tier == 1 and pool in ('records', 'personal'):
                    pools[1] = supply_pool(tuning['bonus'] + ' chalk:chalk', tuning['provisions']['chalk_bonus_percent'])
                for roll in pools:
                    for entry in roll['entries']:
                        for function in entry.get('functions', []):
                            n = function['count']
                            if n >= 2:
                                function['count'] = {'type': 'minecraft:uniform', 'min': n - 1, 'max': min(16, n + 1)}
            folder = 'provisions' if provisions else 'reserves'
            path = store_path(folder, pool, tier)
            output[path] = (json.dumps({'type': 'minecraft:chest', 'pools': pools}, indent=2) + '\n').encode()
    return output


def generate(root, check=False, shape_output=None, dressed=False, occupied=False, alpha=False, interiors=False, abyss=False, braced=False, reserves=False, provisions=False):
    reserves = reserves or provisions
    braced = braced or reserves
    abyss = abyss or braced
    interiors = interiors or abyss
    alpha = alpha or interiors
    occupied = occupied or alpha
    recipe = json.loads((root / 'authoring/prison-spatial.json').read_text())
    extra = {}
    dressed = dressed or occupied
    if dressed and shape_output is None:
        raise ValueError('Dressing requires a separate preview directory')
    if shape_output is not None:
        dressing = json.loads((root / 'authoring/prison-dressing.json').read_text()) if dressed else None
        recipe = shaped(recipe, json.loads((root / 'authoring/prison-shape.json').read_text()), dressing)
        if occupied:
            recipe['construction']['version'] = 11
            dressing['program'] = json.loads((root / 'authoring/prison-program.json').read_text())
            stock = json.loads((root / 'authoring/prison-stores.json').read_text())
            finds = None
            if alpha:
                options = json.loads((root / 'authoring/prison-alpha.json').read_text())
                recipe['construction']['version'] = 17 if provisions else 16 if reserves else 15 if braced else 14 if abyss else 13 if interiors else 12
                dressing['program']['region_pitch'] = options['region_pitch']
                dressing['program']['rooms']['pantry']['top'] = 3
                stock['tools'][2] = 'create:brass_ingot create:brass_sheet'
                finds = options['finds'].copy()
            extra = stores(stock, finds)
            if reserves:
                tuning = json.loads((root / 'authoring/prison-reserves.json').read_text())
                for key in ('loot_scale', 'falloff'):
                    dressing['program'][key] = tuning[key]
                extra.update(reserve_tables(stock, tuning, options['finds']))
                if provisions:
                    bonus = tuning['provisions']['chalk_bonus_percent']
                    if type(bonus) is not int or not 0 <= bonus <= 100:
                        raise ValueError('Expected a chalk bonus percentage between 0 and 100')
                    for room, rule in dressing['program']['rooms'].items():
                        rule['score_permille'] = 1000 if room == 'maintenance' else tuning['provisions']['score_permille']
                    extra.update(reserve_tables(stock, tuning, options['finds'], provisions=True))
        if abyss:
            name = 'resource-patches/data/skyweave_prison/dimension_type/labyrinth.json'
            dimension = json.loads((root / name).read_text())
            dimension.update(height=512, logical_height=512)
            extra[name] = (json.dumps(dimension, indent=2) + '\n').encode()
        root = shape_output
    outputs = build(recipe) | extra
    changed = [name for name, body in outputs.items() if not (root / name).is_file() or (root / name).read_bytes() != body]
    if check and changed:
        raise ValueError('Stale spatial review profile: ' + ', '.join(changed))
    if not check:
        for name in changed:
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(outputs[name])
    return len(outputs), len(changed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--shape-output', type=Path, help='Write a separate preview directory (construction 9 by default)')
    parser.add_argument('--dressed', action='store_true', help='Include construction 10 room layers in the shape preview')
    parser.add_argument('--occupied', action='store_true', help='Generate construction 11 and its store tables')
    parser.add_argument('--alpha', action='store_true', help='Generate the regional spectator profile in a separate directory')
    parser.add_argument('--interiors', action='store_true', help='Generate construction 13 with backed interiors and mirrors')
    parser.add_argument('--abyss', action='store_true', help='Generate construction 14 with the expanded dimension type')
    parser.add_argument('--provisions', action='store_true', help='Generate construction 17 with personal Lootr supplies')
    parser.add_argument('--reserves', action='store_true', help='Generate construction 16 with shared stores and personal pots and caches')
    parser.add_argument('--braced', action='store_true', help='Generate construction 15 with clear gantries and supported furnishings')
    args = parser.parse_args()
    args.reserves |= args.provisions
    args.braced |= args.reserves
    args.abyss |= args.braced
    args.interiors |= args.abyss
    args.alpha |= args.interiors
    if args.alpha:
        args.occupied = True
    if args.occupied and args.shape_output is None:
        parser.error('--occupied requires --shape-output')
    if args.dressed and args.shape_output is None:
        parser.error('--dressed requires --shape-output')
    if args.shape_output is not None and args.shape_output.resolve() == ROOT.resolve():
        parser.error('Choose a separate preview directory')
    if args.shape_output is None:
        count, changed = generate(ROOT, args.check, shape_output=ROOT, provisions=True)
    else:
        count, changed = generate(ROOT, args.check, args.shape_output, args.dressed, args.occupied, args.alpha, args.interiors, args.abyss, args.braced, args.reserves, args.provisions)
    if args.shape_output is not None:
        action = 'Verified' if args.check else 'Prepared'
        version = 17 if args.provisions else 16 if args.reserves else 15 if args.braced else 14 if args.abyss else 13 if args.interiors else 12 if args.alpha else 11 if args.occupied else 10 if args.dressed else 9
        print(f'{action} Prison construction {version} in {args.shape_output} ({count} resources, {changed} changed)')
    else:
        print(f'Prison construction 17: {count} resources, {changed} changed; spatial dimension defaults')


if __name__ == '__main__':
    main()
