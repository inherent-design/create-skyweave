"""Apply the pack's saved settings to the selected Skyweave preset."""
import hashlib
from io import BytesIO
import json
from zipfile import ZipFile


PRESET = 'data/skyweave/worldgen/world_preset/islands.json'
DIMENSION_TYPE = 'data/skyweave/dimension_type/islands.json'
ISLANDS = 'skyweave:islands'


def configure(preset, settings):
    """Fail closed when the producer changes the saved contract."""
    stems = preset['dimensions']
    if set(stems) != {'minecraft:overworld'}:
        raise ValueError('Skyweave must supply only the Overworld before the Compat dimensions load')
    world = stems['minecraft:overworld']
    generator = world['generator']
    if (world['type'] != ISLANDS or generator['type'] != ISLANDS
            or type(generator['generation_revision']) is not int or generator['generation_revision'] != 84):
        raise ValueError('Expected revision 84 of the Skylands generator')
    support = generator.get('ground_support')
    layout = generator.get('layout')
    if (not isinstance(support, dict) or 'composed_villages' in support
            or {'river_program', 'ore_program', 'structure_program'}.intersection(generator)
            or not isinstance(layout, dict) or type(layout.get('habitat_scale')) not in (int, float)
            or layout.get('pitch') != 2200 or layout['habitat_scale'] != 1 or generator['temperature']['enabled'] is not False):
        raise ValueError('Review the new Skyweave defaults before applying pack settings')
    if (set(settings) != {'river_program', 'ore_program', 'structure_program', 'composed_villages',
                          'pitch', 'habitat_scale', 'relative_temperature'}
            or settings['composed_villages'] is not True
            or settings['river_program'] != 'catchments_15_v2'
            or settings['ore_program'] != 'island_ores_v1'
            or settings['structure_program'] != 'island_sites_v2'
            or type(settings['relative_temperature']) is not bool):
        raise ValueError('Expected Dynamic Waters 15.0.1 catchments, island sites, village profiles, island ore rules, and a temperature switch')
    pitch = settings['pitch']
    if type(pitch) is not int or not 1700 <= pitch <= 2900:
        raise ValueError('Set pitch to an integer between 1700 and 2900')
    scale = settings['habitat_scale']
    if type(scale) not in (int, float) or not 0.25 <= scale <= 8:
        raise ValueError('Set habitat_scale between 0.25 and 8 in authoring/island-settings.json')
    layout['pitch'] = pitch
    layout['habitat_scale'] = scale
    generator['river_program'] = settings['river_program']
    support['composed_villages'] = settings['composed_villages']
    generator['ore_program'] = settings['ore_program']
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
