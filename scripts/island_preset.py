"""Apply the pack's saved settings to the selected Skyweave preset."""
import hashlib
from io import BytesIO
import json
from zipfile import ZipFile


PRESET = 'data/skyweave/worldgen/world_preset/islands.json'
ISLANDS = 'skyweave:islands'


def configure(preset, settings):
    """Fail closed when the producer changes the saved contract."""
    stems = preset['dimensions']
    if set(stems) != {'minecraft:overworld'}:
        raise ValueError('Skyweave must supply only the Overworld before the Compat dimensions load')
    world = stems['minecraft:overworld']
    generator = world['generator']
    if (world['type'] != ISLANDS or generator['type'] != ISLANDS
            or type(generator['generation_revision']) is not int or generator['generation_revision'] != 81):
        raise ValueError('Expected revision 81 of the Skyweave Islands generator')
    support = generator.get('ground_support')
    if (not isinstance(support, dict) or 'composed_villages' in support
            or {'river_program', 'ore_program'}.intersection(generator)
            or generator['temperature']['enabled'] is not False):
        raise ValueError('Review the new Skyweave defaults before applying pack settings')
    if (set(settings) != {'river_program', 'ore_program', 'composed_villages', 'relative_temperature'}
            or settings['composed_villages'] is not True
            or settings['river_program'] != 'catchments_14_v2'
            or settings['ore_program'] != 'island_ores_v1'
            or type(settings['relative_temperature']) is not bool):
        raise ValueError('Expected Dynamic Waters 14.1 catchments, village profiles, island ore rules, and a temperature switch')
    generator['river_program'] = settings['river_program']
    support['composed_villages'] = settings['composed_villages']
    generator['ore_program'] = settings['ore_program']
    generator['temperature']['enabled'] = settings['relative_temperature']
    return (json.dumps(preset, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode()


def add_to(entries, root):
    import yaml
    if PRESET in entries:
        raise ValueError('Use authoring/island-settings.json instead of a second island preset')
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
        if loader.namelist().count(PRESET) != 1:
            raise ValueError('Expected a single Skyweave Islands preset in the loader')
        settings = json.loads((root / 'authoring/island-settings.json').read_bytes())
        entries[PRESET] = configure(json.loads(loader.read(PRESET)), settings)
