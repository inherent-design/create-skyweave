"""Compile the reviewed passive-furniture policy without unregistering saved identities."""
import hashlib
import json
from pathlib import Path
import re

ID = re.compile(r'refurbished_furniture:[a-z0-9_./]+\Z')
DISABLED = {'neoforge:conditions': [{'type': 'neoforge:false'}]}


def entries(document):
    expected = {'schema', 'input', 'disabled_items', 'disabled_blocks', 'disabled_recipes'}
    if set(document) != expected or document['schema'] != 1:
        raise ValueError('Unsupported Refurbished policy schema')
    for field in ['disabled_items', 'disabled_blocks', 'disabled_recipes']:
        values = document[field]
        if not isinstance(values, list) or not 1 <= len(values) <= 1024 or len(set(values)) != len(values):
            raise ValueError('Invalid or duplicate policy members: ' + field)
        if any(not isinstance(value, str) or not ID.fullmatch(value)
               or any(part in {'', '.', '..'} for part in value.split(':')[-1].split('/'))
               for value in values):
            raise ValueError('Policy members must name exact Refurbished identities: ' + field)
    result = {}
    for kind, field in [('item', 'disabled_items'), ('block', 'disabled_blocks')]:
        result[f'data/skyweave_compat/tags/{kind}/disabled_furniture_{kind}s.json'] = {
            'replace': False, 'values': [{'id': value, 'required': False} for value in document[field]],
        }
    for recipe in document['disabled_recipes']:
        namespace, path = recipe.split(':')
        result[f'data/{namespace}/recipe/{path}.json'] = DISABLED
    return result


def verify_selected(root, document):
    """Lock metadata works before materialization; acquired bytes add an exact artifact check."""
    import yaml
    lock = yaml.safe_load((root / 'empack.lock').read_text())
    files = lock['dependencies']['refurbished-furniture']['files']
    if len(files) != 1 or files[0]['expected']['digests'].get('sha1') != document['input']['sha1']:
        raise ValueError('Refurbished selection changed: review items, stations, recipes, and native writers before building')
    paths = {placement['destination'] for placement in files[0]['placements']}
    if len(paths) != 1:
        raise ValueError('Ambiguous Refurbished artifact placement')
    native = root / 'pack' / paths.pop()
    if native.is_file() and hashlib.sha256(native.read_bytes()).hexdigest() != document['input']['sha256']:
        raise ValueError('Materialized Refurbished artifact differs from the reviewed policy')


def add_to(output, document):
    for path, value in entries(document).items():
        if path in output:
            raise ValueError('Duplicate Refurbished resource owner: ' + path)
        output[path] = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
