"""Build retained native visual repairs and EMI browsing resources."""
import argparse
import hashlib
import json
import struct
import sys
import zipfile
from pathlib import Path
from archive_output import archive_bytes, publish
from resource_inputs import inputs as load_inputs, verify_bytes, resolve_sources
from model_authoring import generate as generate_models, require, ModelRecipeError, rgba
from pane_lighting import build as build_pane_lighting
from emi_groups import generate as build_emi_groups

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'overrides/client/resourcepacks/skyweave-visual-patches-0.1.0.zip'
INPUT_FILES = ('authoring/visual-patches.json', 'authoring/model-recipes.json', 'authoring/emi-groups.json', 'scripts/emi_groups.py',
               'empack.yml', 'empack.lock', 'empack.bindings.yml', 'LICENSE', 'NOTICE',
               'authoring/visual-patches/pack.mcmeta', 'authoring/visual-patches/pack.png')


def verify_output(output):
    with zipfile.ZipFile(output) as archive:
        entries = archive.infolist()
        require(len(entries) <= 20000 and sum(info.file_size for info in entries) <= 256 * 1024 * 1024,
                'Resource archive exceeds its output limits')
        require(all(not info.filename.startswith('/') and '\\' not in info.filename
                    and '..' not in Path(info.filename).parts for info in entries), 'Invalid resource archive path')
        require(len({info.filename for info in entries}) == len(entries), 'Duplicate resource archive entry')
        require(json.loads(archive.read('pack.mcmeta'))['pack']['pack_format'] == 34,
                'Unsupported resource archive format')
        require(archive.testzip() is None, 'Resource archive checksum failed')


def clear_glass_cutout(archive):
    """Keep native Fusion CT; the selected clear block/pane sheet has binary alpha."""
    path = 'assets/minecraft/textures/block/mt-ct/glass.png.mcmeta'
    metadata = json.loads(archive.read(path))
    require(metadata.get('fusion') == {'type': 'connecting', 'render_type': 'translucent', 'layout': 'pieced'}
            and 'animation' not in metadata, 'Clear glass Fusion metadata changed; review its render contract')
    width, height, pixels = rgba(archive.read(path[:-7]))
    require((width, height) == (80, 16) and {pixel[3] for row in pixels for pixel in row} == {0, 255},
            'Clear glass now has partial alpha or a changed layout; preserve translucency and review')
    model = json.loads(archive.read('fusion/assets/minecraft/models/block/glass.json'))
    require(model.get('loader') == 'fusion:model' and model.get('type') == 'connecting'
            and model.get('parent') == 'minecraft:block/cube_all'
            and model.get('textures') == {'all': 'minecraft:block/mt-ct/glass'},
            'Clear glass model changed; review its shared texture consumers')
    # Preserve every native model, connection predicate, texture, and other metadata section.
    metadata['fusion']['render_type'] = 'cutout'
    return {path: metadata}


def chain_sounds(archive):
    """Repair missing native chain audio independently of optional model geometry."""
    sounds = json.loads(archive.read('assets/dndecor/sounds.json'))
    require(not any(name.endswith('.ogg') and 'chain' in name for name in archive.namelist()),
            'DnD now supplies chain audio; review fallback')
    result = {}
    for action in ('break', 'step', 'place', 'hit', 'fall'):
        name = 'large_chain_' + action
        original = sounds[name]
        require(original['sounds'] and all(sound['name'].startswith('design_decor:large_chain/')
                                          for sound in original['sounds']),
                'DnD chain sound contract changed')
        result[name] = {**original, 'replace': True, 'sounds': [
            {'type': 'event', 'name': 'minecraft:block.chain.' + action, 'volume': 0.9}]}
    return result


def catwalk_textures(archives):
    """Swap native sprite inputs while retaining Deco's model and CT sprite identities."""
    sources = []
    for material in ('andesite', 'brass', 'copper', 'industrial', 'iron', 'zinc'):
        deco = 'industrial_iron' if material == 'industrial' else material
        for suffix, size in (('', (16, 16)), ('_connected', (128, 128))):
            donor = f'dndecor:block/catwalks/{material}_catwalk{suffix}'
            recipient = f'createdeco:block/palettes/catwalks/{deco}_catwalk{suffix}'
            for owner, resource in (('create-design-n-decor', donor), ('create-deco', recipient)):
                namespace, path = resource.split(':')
                data = archives[owner].read(f'assets/{namespace}/textures/{path}.png')
                require(data[:8] == b'\x89PNG\r\n\x1a\n' and len(data) >= 24
                        and struct.unpack('>II', data[16:24]) == size,
                        'Native catwalk texture layout changed; review sprite aliases')
                require(f'assets/{namespace}/textures/{path}.png.mcmeta' not in archives[owner].namelist(),
                        'Native catwalk animation changed; review sprite aliases')
            # Resource names identify files, not other atlas aliases: this is not recursive.
            sources.extend([{'type': 'minecraft:single', 'resource': donor, 'sprite': recipient},
                            {'type': 'minecraft:single', 'resource': recipient, 'sprite': donor}])
    return {'assets/minecraft/atlases/blocks.json': {'sources': sources}}


def build(archives, config, *, metadata, icon, notices=None, emi_groups=None, recipes=None):
    require(metadata['pack']['pack_format'] == 34, 'Unsupported visual pack format')
    compatibility = config.get('compatibility', {})
    require(set(compatibility) <= {'fusion_pane_lighting', 'fusion_clear_glass_cutout', 'dnd_chain_sounds', 'catwalk_texture_swap'},
            'Retired elective visual settings belong on the punched-3D branch')
    require(all(type(value) is bool for value in compatibility.values()),
            'Visual repair selections must be booleans')
    entries = {'pack.mcmeta': metadata}
    if recipes is not None:
        require(all('bars' in recipe['id'] or (recipe.get('delivery') == 'lootr-styled-profile' and not recipe['enabled']) for recipe in recipes['recipes']),
                'Only retained bars may ship; profile geometry stays disabled')
        shipping = {**recipes, 'recipes': [recipe for recipe in recipes['recipes']
                                           if recipe.get('delivery') != 'lootr-styled-profile']}
        additions, _ = generate_models(shipping, archives)
        entries.update(additions)
    if compatibility.get('fusion_clear_glass_cutout', False):
        entries.update(clear_glass_cutout(archives['mt-ct-d']))
    if compatibility.get('fusion_pane_lighting', False):
        entries.update(build_pane_lighting(archives['mt-ct-d']))
    if compatibility.get('dnd_chain_sounds', False):
        entries['assets/dndecor/sounds.json'] = chain_sounds(archives['create-design-n-decor'])
    if compatibility.get('catwalk_texture_swap', False):
        entries.update(catwalk_textures(archives))
    if emi_groups is not None:
        groups = build_emi_groups(emi_groups)
        require(not entries.keys() & groups.keys(), 'EMI group resources collide with a visual repair')
        entries.update(groups)
    encoded = {path: value if isinstance(value, bytes) else json.dumps(value, ensure_ascii=False, sort_keys=True,
                        separators=(',', ':')).encode() + b'\n' for path, value in entries.items()}
    credits = config.get('credits', [])
    require(isinstance(credits, list) and all(isinstance(line, str) for line in credits),
            'Resource credits must be a list of text lines')
    if credits:
        encoded['CREDITS.txt'] = ('\n\n'.join(credits) + '\n').encode()
    encoded['pack.png'] = icon
    if notices is not None:
        for name in ('LICENSE', 'NOTICE'):
            encoded[name] = notices[name]
    return archive_bytes(encoded, (2026, 10, 23, 0, 0, 0))


def generate_pack(root=ROOT, output=OUTPUT, check=False):
    before = {name: (root / name).read_bytes() for name in INPUT_FILES}
    config = resolve_sources(root, json.loads(before['authoring/visual-patches.json']))
    # Lootr remains available to the separate local profile author, not the shipping ZIP.
    recipe = {**config, 'sources': {key: value for key, value in config['sources'].items()
                                  if key in ('mt-ct-d', 'create-design-n-decor', 'create', 'create-deco', 'minecraft')}}
    archives = load_inputs(root, recipe=recipe)
    try:
        data = build(archives, config,
                     metadata=json.loads(before['authoring/visual-patches/pack.mcmeta']),
                     icon=before['authoring/visual-patches/pack.png'],
                     notices={name: before[name] for name in ('LICENSE', 'NOTICE')},
                     emi_groups=json.loads(before['authoring/emi-groups.json']),
                     recipes=json.loads(before['authoring/model-recipes.json']))
    finally:
        for archive in archives.values():
            archive.close()
    require(all((root / name).read_bytes() == value for name, value in before.items()),
            'Pack inputs changed during generation; previous output preserved. Retry after finishing edits.')
    changed = publish(output, data, check)
    if not check:
        report = root / 'dist/patches/inputs.json'
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps({'inputs': recipe['sources'],
            'sourceSha256': hashlib.sha256(before['authoring/visual-patches.json']).hexdigest(),
            'lockSha256': hashlib.sha256(before['empack.lock']).hexdigest(),
            'outputSha256': hashlib.sha256(data).hexdigest()}, indent=2) + '\n')
    return changed, hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify inputs and the existing ZIP without rewriting it')
    parser.add_argument('--root', type=Path, default=ROOT, help='Pack source root')
    parser.add_argument('--output', type=Path, help='Output ZIP; defaults to the pack override')
    parser.add_argument('--check-output', type=Path, help='Validate an existing output ZIP without rebuilding')
    args = parser.parse_args()
    if args.check_output:
        verify_output(args.check_output)
        print('Resource archive is valid')
        raise SystemExit(0)
    output = args.output or args.root / 'overrides/client/resourcepacks/skyweave-visual-patches-0.1.0.zip'
    changed, digest = generate_pack(root=args.root, output=output, check=args.check)
    print(f'{output}: {"updated" if changed else "current"}, sha256 {digest}')


if __name__ == '__main__':
    try:
        main()
    except ModelRecipeError as error:
        print(error.json_line(), file=sys.stderr)
        print(f'Invalid model recipe: {str(error)[:2048]}', file=sys.stderr)
        raise SystemExit(2)
