"""Validate conditional packs inside Resource Patches and emit required legacy transports."""
import hashlib
import io
import json
import re
import zipfile
from archive_output import publish


def bundle_entries(source):
    if source.is_symlink() or not source.is_dir():
        raise ValueError('Conditional resource pack must be a real directory')
    entries = {}
    for path in sorted(source.rglob('*')):
        if path.is_symlink():
            raise ValueError('Conditional resource packs cannot contain symbolic links')
        if path.is_file():
            name = path.relative_to(source).as_posix()
            if not re.fullmatch(r'[A-Za-z0-9_./-]+', name):
                raise ValueError('Invalid conditional resource path')
            entries[name] = path.read_bytes()
    if 'pack.mcmeta' not in entries:
        raise ValueError('Conditional resource pack is missing pack.mcmeta')
    return entries


def tree_digest(entries):
    digest = hashlib.sha256()
    for name, data in sorted(entries.items()):
        digest.update(name.encode())
        digest.update(b'\0')
        digest.update(hashlib.sha256(data).hexdigest().encode())
        digest.update(b'\n')
    return digest.hexdigest()


def compatibility_archive(entries, definition):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w') as archive:
        for name, data in sorted(entries.items()):
            entry = zipfile.ZipInfo(name, tuple(definition['timestamp']))
            entry.compress_type = {'stored': zipfile.ZIP_STORED, 'deflated': zipfile.ZIP_DEFLATED}[definition['compression']]
            entry.external_attr = definition['mode'] << 16
            archive.writestr(entry, data)
    data = stream.getvalue()
    if hashlib.sha256(data).hexdigest() != definition['sha256']:
        raise ValueError('Qualified compatibility export changed')
    return data


def build(root, check=False):
    document = json.loads((root / 'authoring/resource-bundles.json').read_text())
    if set(document) != {'schema', 'bundles'} or document['schema'] != 1:
        raise ValueError('Unsupported resource bundle schema')
    seen = set()
    outputs = []
    for bundle in document['bundles']:
        name = bundle['id']
        if not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', name) or name in seen:
            raise ValueError('Invalid or duplicate conditional resource pack')
        seen.add(name)
        if bundle['type'] not in ('client_resources', 'server_data') or not re.fullmatch(r'[a-z0-9_.]+', bundle['feature']):
            raise ValueError('Invalid resource bundle type or feature')
        entries = bundle_entries(root / 'resource-patches/packs' / name)
        if tree_digest(entries) != bundle['tree_sha256']:
            raise ValueError('Qualified conditional resource pack changed: ' + name)
        forbidden = 'data/' if bundle['type'] == 'client_resources' else 'assets/'
        if any(path.startswith(forbidden) for path in entries):
            raise ValueError('Conditional resource pack crosses resource sides: ' + name)
        legacy = bundle.get('compatibility_export')
        if legacy is not None:
            side = 'client' if bundle['type'] == 'client_resources' else 'common'
            expected = f'overrides/{side}/config/skyweave/data-packs/{name}.zip'
            if legacy['path'] != expected:
                raise ValueError('Compatibility export must use its reviewed side and path')
            outputs.append((root / expected, compatibility_archive(entries, legacy)))
    actual = {path.name for path in (root / 'resource-patches/packs').iterdir() if path.is_dir()}
    if actual != seen:
        raise ValueError('Resource pack directories disagree with the bundle registry')
    # Validate every input before publishing any transport.
    for path, data in outputs:
        publish(path, data, check)
    return document
