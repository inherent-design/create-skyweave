"""Compile reviewed browsing families to native Reliable EMI client resources."""
import re

ID = re.compile(r'[a-z0-9_.-]+:[a-z0-9_./-]+\Z')
GROUP = re.compile(r'[a-z0-9_]+(?:/[a-z0-9_]+)+\Z')


def generate(config):
    if not isinstance(config, dict) or set(config) != {'schema', 'groups'} or config['schema'] != 1:
        raise ValueError('Unsupported EMI family source schema')
    if not isinstance(config['groups'], list) or len(config['groups']) > 512:
        raise ValueError('EMI families must be a bounded list')
    resources, names, claimed, ids = {}, {}, set(), set()
    for group in config['groups']:
        if not isinstance(group, dict) or set(group) != {'id', 'label', 'members'}:
            raise ValueError('EMI family requires exactly id, label, and members')
        key, label, members = group['id'], group['label'], group['members']
        if not isinstance(key, str) or not GROUP.fullmatch(key) or key in ids:
            raise ValueError('Invalid or duplicate EMI family id')
        if not isinstance(label, str) or not label.strip() or len(label) > 120:
            raise ValueError('EMI family label must be readable text')
        if not isinstance(members, list) or not 2 <= len(members) <= 64 or any(not isinstance(x, str) or not ID.fullmatch(x) for x in members):
            raise ValueError('EMI family requires 2–64 explicit item ids')
        if len(set(members)) != len(members) or claimed.intersection(members):
            raise ValueError('An item may belong to only one pack-authored EMI family')
        ids.add(key)
        claimed.update(members)
        translation = 'emi.group.create_skyweave.' + key.replace('/', '.')
        # A finite exact-ID regex stays empty when a provider is absent; native
        # group parsing never has to deserialize an unknown optional item stack.
        resources[f'assets/create_skyweave/stack_groups/{key}.json'] = {
            'type': 'remi:regex', 'name': translation, 'priority': 100,
            'regex': '^(?:' + '|'.join(re.escape(x) for x in members) + ')$',
        }
        names[translation] = label
    if names:
        resources['assets/create_skyweave/lang/en_us.json'] = names
    return resources
