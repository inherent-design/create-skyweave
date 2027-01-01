"""Apply the pack's saved settings to the selected Skyweave preset."""
import hashlib
from io import BytesIO
import json
from zipfile import ZipFile


PRESET = 'data/skyweave/worldgen/world_preset/islands.json'
DIMENSION_TYPE = 'data/skyweave/dimension_type/islands.json'
ISLANDS = 'skyweave:islands'


def _shape_updates(profiles, settings):
    lagoon = profiles['skyweave:lagoon']
    shore = lagoon['shore']
    depth = lagoon['basin']['depth']
    mixed = [profile['fringe'] for profile in profiles.values() if profile['fringe']['mode'] == 'MIXED']
    if (shore['mode'] != 'LAGOON' or 'edge_depth' in shore
            or type(depth) is not int or not 1 <= depth <= 32 or not mixed
            or any(not isinstance(f.get('variation'), dict) or 'inner_table_share' in f['variation'] for f in mixed)):
        raise ValueError('Review the Lagoon and mixed fringe defaults before applying pack settings')
    edge = settings['lagoon_edge_depth']
    share = settings['inner_table_share']
    if type(edge) is not int or not 0 <= edge <= depth:
        raise ValueError(f'Set lagoon_edge_depth to an integer between 0 and {depth}')
    if type(share) not in (float, int) or not 0 <= share <= 1:
        raise ValueError('Set inner_table_share between 0 and 1')
    shore['edge_depth'] = edge
    for fringe in mixed:
        fringe['variation']['inner_table_share'] = share


def configure(preset, settings, *, expected_revision=101):
    """Fail closed when the producer changes the saved contract."""
    # Replaying the earlier control requires an explicit revision.
    if type(expected_revision) is not int or expected_revision not in (95, 99, 100, 101):
        raise ValueError('Unsupported Skylands preset contract')
    stems = preset['dimensions']
    if set(stems) != {'minecraft:overworld'}:
        raise ValueError('Skyweave must supply only the Overworld before the Compat dimensions load')
    world = stems['minecraft:overworld']
    generator = world['generator']
    if (world['type'] != ISLANDS or generator['type'] != ISLANDS
            or type(generator['generation_revision']) is not int or generator['generation_revision'] != expected_revision):
        raise ValueError(f'Expected revision {expected_revision} of the Skylands generator')
    support = generator.get('ground_support')
    layout = generator.get('layout')
    if (not isinstance(support, dict) or 'composed_villages' in support
            or {'river_program', 'ore_program', 'structure_program', 'world_choices'}.intersection(generator)
            or not isinstance(layout, dict) or type(layout.get('habitat_scale')) not in (int, float)
            or layout.get('pitch') != 2200 or type(layout.get('main_spacing')) is not int
            or layout['main_spacing'] != 0 or layout['habitat_scale'] != 1 or generator['temperature']['enabled'] is not False):
        raise ValueError('Review the new Skyweave defaults before applying pack settings')
    if (set(settings) != {'river_program', 'ore_program', 'structure_program', 'composed_villages',
                          'pitch', 'main_spacing', 'habitat_scale', 'relative_temperature', 'world_choices',
                          'lagoon_edge_depth', 'inner_table_share'}
            or settings['composed_villages'] is not True
            or settings['river_program'] != 'catchments_15_v2'
            or settings['ore_program'] != 'island_ores_v1'
            or settings['structure_program'] != 'island_sites_v2'
            or type(settings['relative_temperature']) is not bool):
        raise ValueError('Expected Dynamic Waters 15.0.1 catchments, island sites, village profiles, island ore rules, and a temperature switch')
    choices = settings['world_choices']
    if (not isinstance(choices, dict) or set(choices) != {'id', 'ore_policy', 'replacements', 'water', 'features'}
            or choices['id'] != 'create_skyweave:skylands' or choices['ore_policy'] != 'create_skyweave:islands'
            or not isinstance(choices['replacements'], dict) or len(choices['replacements']) != 5
            or not all(isinstance(k, str) and k and isinstance(v, str) and v.startswith('minecraft:')
                       for k, v in choices['replacements'].items())
            or len(set(choices['replacements'].values())) != len(choices['replacements'])):
        raise ValueError('Review the Skylands world choices and structure replacement targets')
    water = choices['water']
    bounds = {'roof': (4, 32), 'clearance': (2, 16), 'max_transfer_drop': (0, 896), 'max_spill_width': (1, 128)}
    passage = {'lowland_passages', 'mountain_passages'}
    if (not isinstance(water, dict) or set(water) != set(bounds) | passage
            or any(type(water[key]) is not bool for key in passage)
            or any(type(water[key]) is not int or not low <= water[key] <= high
                   for key, (low, high) in bounds.items())):
        raise ValueError('Check river passage and transfer limits')
    features = choices['features']
    if not isinstance(features, list) or len(features) > 16:
        raise ValueError('Expected a bounded list of features')
    sites = {'skyweave:pool_kelp': 'POOL_BED', 'skyweave:pool_grass': 'POOL_BED',
             'skyweave:reef_grass': 'POOL_BED', 'skyweave:crown_moss': 'DRY_CROWN'}
    seen = set()
    for rule in features:
        if (not isinstance(rule, dict) or set(rule) != {'id', 'profile', 'site', 'attempts', 'maximum', 'chance'}
                or not isinstance(rule['id'], str) or rule['id'] in seen or rule['id'] not in sites
                or sites[rule['id']] != rule['site'] or not isinstance(rule['profile'], str)
                or (rule['profile'] == 'skyweave:marine') != (rule['id'] == 'skyweave:reef_grass')
                or (rule['profile'] != 'skyweave:marine' and rule['profile'] not in generator['components']['profiles'])
                or type(rule['attempts']) is not int or type(rule['maximum']) is not int
                or not 1 <= rule['maximum'] <= rule['attempts'] <= 64 or type(rule['chance']) not in (int, float)
                or not 0 <= rule['chance'] <= 1):
            raise ValueError('Check feature identity, habitat and work limits')
        seen.add(rule['id'])
    if sum(f['attempts'] for f in features) > 128 or sum(f['maximum'] for f in features) > 48:
        raise ValueError('Reduce the total feature budget')
    pitch = settings['pitch']
    if type(pitch) is not int or not 1700 <= pitch <= 2900:
        raise ValueError('Set pitch to an integer between 1700 and 2900')
    spacing = settings['main_spacing']
    if type(spacing) is not int or not 0 <= spacing <= 3200:
        raise ValueError('Set main_spacing to an integer between 0 and 3200')
    scale = settings['habitat_scale']
    if type(scale) not in (int, float) or not 0.25 <= scale <= 8:
        raise ValueError('Set habitat_scale between 0.25 and 8 in authoring/island-settings.json')
    _shape_updates(generator['components']['profiles'], settings)
    layout['pitch'] = pitch
    layout['main_spacing'] = spacing
    layout['habitat_scale'] = scale
    generator['river_program'] = settings['river_program']
    support['composed_villages'] = settings['composed_villages']
    generator['ore_program'] = settings['ore_program']
    generator['world_choices'] = choices
    generator['structure_program'] = settings['structure_program']
    generator['temperature']['enabled'] = settings['relative_temperature']
    return (json.dumps(preset, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode()


def island_sky(dimension):
    """Select the pack's dedicated sky effects without touching the vanilla Overworld."""
    if dimension.get('effects') != 'minecraft:overworld':
        raise ValueError('Review Skyweave sky effects before choosing the pack cloud height')
    return (json.dumps(dict(dimension, effects=ISLANDS), indent=2, ensure_ascii=False) + '\n').encode()


def add_to(entries, root):
    import yaml
    if PRESET in entries or DIMENSION_TYPE in entries:
        raise ValueError('The island preset and dimension type come from the Skyweave loader')
    dependencies = yaml.safe_load((root / 'empack.lock').read_bytes())['dependencies']
    if 'sky-archipelago' in dependencies:
        raise ValueError('Remove Sky Archipelago before building the regional preset')
    [source] = dependencies['skyweave']['files']
    [place] = source['placements']
    if place['destination'] != 'mods/skyweave.jar' or place['layer'] != 'common':
        raise ValueError('Expected the common Skyweave loader in mods/skyweave.jar')
    artifact = (root / 'pack/mods/skyweave.jar').read_bytes()
    if hashlib.sha512(artifact).hexdigest() != source['expected']['digests']['sha512']:
        raise ValueError('The Skyweave artifact differs from the lock. Run empack sync --materialize.')
    with ZipFile(BytesIO(artifact)) as loader:
        if any(loader.namelist().count(key) != 1 for key in (PRESET, DIMENSION_TYPE)):
            raise ValueError('Expected one Skylands preset and dimension type in the loader')
        settings = json.loads((root / 'authoring/island-settings.json').read_bytes())
        preset = configure(json.loads(loader.read(PRESET)), settings)
        dimension = island_sky(json.loads(loader.read(DIMENSION_TYPE)))
        entries.update({PRESET: preset, DIMENSION_TYPE: dimension})
