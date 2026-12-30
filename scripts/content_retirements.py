"""Compile exact construction cuts through the existing pack content-policy transport."""
import hashlib
import json
import re

DISABLED = {'neoforge:conditions': [{'type': 'neoforge:false'}]}

ID = re.compile(r'[a-z0-9_.-]+:[a-z0-9_./-]+\Z')


def entries(document):
    if set(document) != {'schema', 'groups'} or document['schema'] != 1:
        raise ValueError('Unsupported content retirement schema')
    retired = {'item': set(), 'block': set()}
    output = {}
    for group in document['groups']:
        for kind, field in [('item', 'disabled_items'), ('block', 'disabled_blocks'),
                            ('recipe', 'disabled_recipes'), ('advancement', 'disabled_advancements')]:
            values = group[field]
            if len(values) != len(set(values)) or any(not ID.fullmatch(x) or '..' in x for x in values):
                raise ValueError('Invalid or duplicate retirement identities: ' + field)
            if set(values) & set(group['retained']):
                raise ValueError('A retained identity cannot also be disabled')
            if kind in retired:
                if retired[kind] & set(values):
                    raise ValueError('An identity has more than one retirement owner')
                retired[kind].update(values)
            else:
                for value in values:
                    ns, path = value.split(':')
                    key = f'data/{ns}/{kind}/{path}.json'
                    if key in output:
                        raise ValueError('Duplicate retired resource: ' + key)
                    output[key] = DISABLED
    return output, retired


def verify_selected(root, document):
    import yaml
    lock = yaml.safe_load((root / 'empack.lock').read_text())
    for group in document['groups']:
        files = lock['dependencies'][group['dependency']]['files']
        if len(files) != 1 or files[0]['expected']['digests'].get('sha1') != group['input_sha1']:
            raise ValueError('Retired provider changed; review exact contents before building')
        paths = {p['destination'] for p in files[0]['placements']}
        if len(paths) != 1:
            raise ValueError('Ambiguous retired provider placement')
        path = root / 'pack' / paths.pop()
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() != group['input_sha256']:
            raise ValueError('Retired provider differs from its reviewed artifact')


def add_to(output, document):
    generated, retired = entries(document)
    if output.keys() & generated.keys():
        raise ValueError('Retired resources overlap another authored owner')
    for key, value in generated.items():
        output[key] = (json.dumps(value, indent=2) + '\n').encode()
    for kind, values in retired.items():
        key = f'data/skyweave_compat/tags/{kind}/retired_construction_{kind}s.json'
        if key in output:
            raise ValueError('Construction retirement tags overlap another authored owner')
        native = {'replace': False, 'values': [{'id': value, 'required': False} for value in sorted(values)]}
        output[key] = (json.dumps(native, indent=2) + '\n').encode()
