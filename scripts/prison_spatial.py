"""Build the spatial Prison profile and dimension defaults; never edit saved worlds."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'resource-patches/data/skyweave_prison/prison_profile/spatial_review.json'
GENERATOR = 'resource-patches/data/skyweave_prison/prison_generator/spatial_review.json'
DIMENSION = 'resource-patches/data/skyweave_prison/dimension/labyrinth.json'


def owned_paths(root):
    return {PROFILE, GENERATOR, DIMENSION}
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


def validate_construction(recipe):
    policy = recipe['construction']
    limits = {'version': (1, 8), 'reference_percent': (1, 98),
              'monumental_percent': (1, 98), 'lamp_interval': (6, 12)}
    if isinstance(policy, dict) and policy.get('version') in (6, 7, 8):
        levels = policy.get('node_levels')
        if (not isinstance(levels, dict) or levels.keys() != {'middle_percent', 'upper_percent'}
                or any(type(v) is not int or not 1 <= v <= 98 for v in levels.values())
                or sum(levels.values()) >= 100):
            raise ValueError('All three return chamber heights require positive integer weights')
        policy = {k: v for k, v in policy.items() if k != 'node_levels'}
    if isinstance(policy, dict) and policy.get('version') in (5, 6, 7, 8):
        if policy.get('cell_masonry') != 'create:small_andesite_bricks':
            raise ValueError('Construction 5 and later require small andesite bricks for housing')
        policy = {k: v for k, v in policy.items() if k != 'cell_masonry'}
    if isinstance(policy, dict) and policy.get('version') in (4, 5, 6, 7, 8):
        if policy.get('galleries') != {'masonry': 'create:cut_andesite_bricks',
                                       'iron': 'create:industrial_iron_block', 'bench': 'minecraft:oak_slab'}:
            raise ValueError('Construction 4 through 8 require the exact gallery materials')
        policy = {k: v for k, v in policy.items() if k != 'galleries'}
    if isinstance(policy, dict) and policy.get('version') in (3, 4, 5, 6, 7, 8):
        routes = policy.get('routes')
        bounds = {'edge_spread': (8, 40), 'raised_percent': (0, 100), 'upper_crossing_percent': (0, 100)}
        if policy['version'] in (7, 8):
            bounds['paired_percent'] = (0, 100)
        if not isinstance(routes, dict) or routes.keys() != bounds.keys():
            raise ValueError('Construction 3 through 8 require the exact route settings')
        for field, (low, high) in bounds.items():
            if type(routes[field]) is not int or not low <= routes[field] <= high:
                raise ValueError('Unsupported route setting: ' + field)
        policy = {k: v for k, v in policy.items() if k != 'routes'}
    if isinstance(policy, dict) and policy.get('version') in (2, 3, 4, 5, 6, 7, 8):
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


def generate(root, check=False):
    outputs = build(json.loads((root / 'authoring/prison-spatial.json').read_text()))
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
    args = parser.parse_args()
    count, changed = generate(ROOT, args.check)
    print(f'Prison structural review profile: {count} resources, {changed} changed; spatial dimension defaults')


if __name__ == '__main__':
    main()
