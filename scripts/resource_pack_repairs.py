"""Pinned resource repairs and exclusions; upstream archives and identities stay intact."""
import hashlib
import json
from pathlib import Path, PurePosixPath

from archive_output import archive_bytes, publish
from model_authoring import require
from resource_inputs import inputs, resolve_sources


TIMESTAMP = (2026, 11, 17, 0, 0, 0)
KEYS = {'luminous-lanterns'}
NOTICE = 'SKYWEAVE-REPAIRS.json'
LANTERN_BASE_NAMES = ('lantern', 'soul_lantern', 'copper_lantern', 'exposed_copper_lantern',
                      'weathered_copper_lantern', 'oxidized_copper_lantern')
LANTERN_MODELS = {
    f'assets/minecraft/models/block/{name}{suffix}.json'
    for name in LANTERN_BASE_NAMES
    for suffix in ('', '_hanging')
}




def repair(key, archive, source):
    """Retain every unaffected resource byte and refuse changed upstream contracts."""
    require(key in KEYS, 'Unknown resource-pack repair')
    infos = archive.infolist()
    entry_limit = 20000
    require(len(infos) <= entry_limit and sum(info.file_size for info in infos) <= 256 * 1024 * 1024,
            'Resource repair input exceeds archive limits')
    require(len({info.filename for info in infos}) == len(infos), 'Duplicate resource repair input')
    require(all(not PurePosixPath(info.filename).is_absolute() and '\\' not in info.filename
                and '..' not in PurePosixPath(info.filename).parts for info in infos),
            'Unsafe resource repair input path')
    entries = {info.filename: archive.read(info) for info in infos if not info.is_dir()}
    require(NOTICE not in entries, 'Resource repair input is already patched')
    changes = []
    candidates = {}
    for name, data in entries.items():
        if not (name.startswith('assets/') and '/models/' in name and name.endswith('.json')):
            continue
        model = json.loads(data)
        affected = [(index, element['rotation'])
                    for index, element in enumerate(model.get('elements', []))
                    if any(axis in element.get('rotation', {}) for axis in ('x', 'y', 'z'))]
        if affected:
            candidates[name] = (model, affected)
    require(set(candidates) == LANTERN_MODELS, 'Lantern model coverage changed')
    for name, (model, affected) in sorted(candidates.items()):
        require(len(affected) == 1, 'Lantern rotation count changed')
        index, rotation = affected[0]
        require(set(rotation) == {'x', 'y', 'z', 'origin'}
                and (rotation['x'], rotation['y'], rotation['z']) == (0, 135, 0),
                'Lantern rotation changed; multi-axis conversion is not qualified')
        # Modefite unlocks the angle limit, but the native parser still needs
        # the legacy single-axis field names. Preserve the original pivot.
        replacement = {'origin': rotation['origin'], 'axis': 'y', 'angle': 135}
        model['elements'][index]['rotation'] = replacement
        entries[name] = (json.dumps(model, ensure_ascii=False, indent=2) + '\n').encode()
        changes.append({'replace': name, 'element': index, 'rotation': replacement})
    entries[NOTICE] = (json.dumps({
        'builder': 'https://github.com/inherent-design/create-skyweave/tree/main/scripts',
        'upstream': source, 'repairs': changes,
        'notice': ('Only the listed model-format repairs are by Create: Skyweave. ' +
                  'Original resources, credits and terms remain with their authors.')
    }, ensure_ascii=False, indent=2) + '\n').encode()
    return archive_bytes(entries, TIMESTAMP)


def generate(root, check=False):
    root = Path(root)
    recipe_path = root / 'authoring/resource-pack-repairs.json'
    captured = recipe_path.read_bytes()
    recipe = resolve_sources(root, json.loads(captured))
    require(recipe.get('schema') == 1 and set(recipe.get('sources', {})) == KEYS,
            'Unexpected resource-pack repair inputs')
    archives = inputs(root, recipe=recipe)
    try:
        outputs = []
        for key, source in recipe['sources'].items():
            path = PurePosixPath(source['path'])
            require(path.parts[:2] == ('pack', 'resourcepacks') and len(path.parts) == 3
                    and path.suffix == '.zip', 'Unexpected resource-pack input placement')
            outputs.append((root / 'overrides/client/resourcepacks' / path.name,
                            repair(key, archives[key], source)))
    finally:
        for archive in archives.values():
            archive.close()
    require(recipe_path.read_bytes() == captured, 'Resource repair recipe changed during generation')
    # Compute and qualify every archive before publishing any output.
    for output, data in outputs:
        changed = publish(output, data, check)
        print(f'{output.relative_to(root)}: {"updated" if changed else "current"}, '
              f'sha256 {hashlib.sha256(data).hexdigest()}')
    return outputs
