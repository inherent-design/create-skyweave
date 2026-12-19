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


def build(recipe):
    if not isinstance(recipe, dict) or set(recipe) != FIELDS:
        raise ValueError('Spatial review requires its exact profile fields')
    for field in ('identity', 'wall', 'floor', 'detail', 'light', 'stairs'):
        value = recipe[field]
        if not isinstance(value, str) or len(value) > 160 or not re.fullmatch('[a-z0-9_.-]+:[a-z0-9_./-]+', value):
            raise ValueError('Spatial profile needs a namespaced identifier: ' + field)
    for field, low, high in [('schema', 1, 1), ('layout_revision', 1, 2),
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
