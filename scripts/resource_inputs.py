"""Exact archive acquisition shared by the resource builder and model editor."""
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
from urllib.request import Request, urlopen
import zipfile
from copy import deepcopy
from model_authoring import require


def resolve_sources(root, recipe):
    """Derive selected dependency files from Empack; keep donors and transformation guards explicit."""
    result = deepcopy(recipe)
    if not any('dependency' in source for source in result['sources'].values()):
        return result
    import yaml
    lock = yaml.safe_load((Path(root) / 'empack.lock').read_text())
    require(lock.get('schema') == 3, 'Patch input references require Empack lock schema 3')
    for key, source in result['sources'].items():
        if 'dependency' not in source:
            continue
        dependency = source['dependency']
        require(dependency == key and set(source) <= {'dependency', 'slot', 'archive_entry', 'nested_sha512'},
                f'{key}: invalid dependency reference; keep acquisition in Empack')
        selected = lock['dependencies'].get(dependency)
        require(selected is not None, f'{key}: dependency is missing from the lock')
        files = [file for file in selected['files'] if file['slot'] == source.get('slot', 'primary')]
        require(len(files) == 1, f'{key}: expected one locked input slot')
        file = files[0]
        places = [place for place in file['placements'] if place['layer'] == 'common']
        require(len(places) == 1, f'{key}: expected one common materialized input placement')
        destination = Path(places[0]['destination'])
        require(not destination.is_absolute() and '..' not in destination.parts,
                f'{key}: unsafe locked patch input path')
        pin = selected['selection']['selection']
        downloads = file['acquisition']['downloads']
        sha512 = file['expected']['digests'].get('sha512')
        require(pin['provider'] == 'modrinth' and downloads and isinstance(sha512, str),
                f'{key}: patch input needs a provider identity and SHA-512 evidence')
        source.update(version=pin['id'], path='pack/' + destination.as_posix(),
                      url=downloads[0], sha512=sha512)
        del source['dependency']
    return result


def verify_bytes(data, source):
    require(hashlib.sha512(data).hexdigest() == source['sha512'],
            f"Changed patch input: {source['path']}; review before updating its pin")
    return data


def open_archive(data, source):
    archive = zipfile.ZipFile(io.BytesIO(data))
    entry = source.get('archive_entry')
    if entry is None:
        return archive
    try:
        require(isinstance(entry, str) and not Path(entry).is_absolute()
                and '..' not in Path(entry).parts and entry.endswith('.jar'), 'Invalid nested resource archive')
        require(entry in archive.namelist() and archive.getinfo(entry).file_size <= 64 * 1024 * 1024,
                'Missing or oversized nested resource archive')
        nested = archive.read(entry)
        require(hashlib.sha512(nested).hexdigest() == source.get('nested_sha512'),
                'Changed nested resource archive; review its owner before updating the pin')
        return zipfile.ZipFile(io.BytesIO(nested))
    finally:
        archive.close()


def inputs(root, *, download=True, recipe=None):
    if recipe is None:
        recipe = json.loads((root / 'authoring/visual-patches.json').read_text())
    require(recipe['schema'] == 1, 'Unsupported resource patch recipe')
    recipe = resolve_sources(root, recipe)
    empack = shutil.which('empack') or str(Path.home() / '.local/bin/empack')
    archives = {}
    for key, source in recipe['sources'].items():
        require(source.get('selection', 'dependency') in ('dependency', 'build-only'),
                f'{key}: unknown input selection mode')
        if key != 'minecraft' and source.get('selection') != 'build-only':
            info = json.loads(subprocess.check_output(
                [empack, '--workdir', str(root), 'manifest', 'explain', key, '--json'], text=True))
            if source.get('provider', 'modrinth') == 'url':
                effective = info['effective']
                selected = effective['selection']
                current = (info['locked_selection'] is None and info['source_binding_current'] is None
                           and effective['source']['kind'] == 'url'
                           and source['url'] in effective['source']['downloads']
                           and selected['mode'] == 'content-assertions'
                           and selected['digests'].get('sha512') == source['sha512'])
            else:
                require(source.get('provider', 'modrinth') == 'modrinth', 'Unknown patch input provider')
                current = (info['source_binding_current'] and
                           info['locked_selection'] == {'id': source['version'], 'provider': 'modrinth'})
            require(info['selection_satisfied'] and current,
                    f'{key}: patch recipe no longer matches the selected dependency')
        path = root / source['path']
        if path.is_file():
            data = path.read_bytes()
        else:
            require(download, f'Materialize the pinned input first: {source["path"]}')
            # Fresh CI checkouts acquire the pinned patch inputs, not the whole pack.
            request = Request(source['url'], headers={'User-Agent': 'Skyweave-Visual-Patches/1'})
            with urlopen(request, timeout=60) as response:
                data = response.read()
        archives[key] = open_archive(verify_bytes(data, source), source)
        if key == 'minecraft':
            require(json.loads(archives[key].read('version.json'))['id'] == source['version'],
                    'Vanilla asset version differs from its pin')
    return archives
