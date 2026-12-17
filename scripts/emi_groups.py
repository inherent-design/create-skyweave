"""Compile reviewed material and functional families to native Reliable EMI resources."""
import re

ID = re.compile(r'[a-z0-9_.-]+:[a-z0-9_./-]+\Z')
GROUP = re.compile(r'(?:material|function)/[a-z0-9_]+\Z')
MAX_MEMBERS = 1024
MAX_GROUPS = 256


def valid_id(value):
    return (isinstance(value, str) and ID.fullmatch(value) is not None
            and all(part not in {'', '.', '..'} for part in value.replace(':', '/').split('/')))


def generate(config):
    if not isinstance(config, dict) or set(config) != {'schema', 'groups', 'nativeOverrides'} or config['schema'] != 2:
        raise ValueError('Unsupported EMI family source schema')
    if not isinstance(config['groups'], list) or not isinstance(config['nativeOverrides'], list) or len(config['groups']) + len(config['nativeOverrides']) > MAX_GROUPS:
        raise ValueError('EMI families must be a bounded list')
    resources, names, claimed, ids = {}, {}, set(), set()
    for native, groups in ((False, config['groups']), (True, config['nativeOverrides'])):
        for group in groups:
            required = {'id', 'label', 'members'}
            if not isinstance(group, dict) or not required <= group.keys() or group.keys() - required - ({'componentVariants'} if not native else set()):
                raise ValueError('EMI family requires id, label, and members')
            key, label, members = group['id'], group['label'], group['members']
            if not isinstance(key, str) or not (valid_id(key) if native else GROUP.fullmatch(key)):
                raise ValueError('Invalid EMI family id')
            resource_id = key if native else 'create_skyweave:' + key
            if resource_id in ids:
                raise ValueError('Duplicate EMI family id')
            if not isinstance(label, str) or not label.strip() or len(label) > 120:
                raise ValueError('EMI family label must be readable text')
            component_variants = group.get('componentVariants', False)
            if type(component_variants) is not bool:
                raise ValueError('componentVariants must be a boolean')
            minimum = 0 if native else 1 if component_variants else 2
            if not isinstance(members, list) or not minimum <= len(members) <= MAX_MEMBERS or any(not valid_id(x) for x in members):
                raise ValueError(f'EMI family requires {minimum}–{MAX_MEMBERS} explicit item ids')
            if len(set(members)) != len(members) or claimed.intersection(members):
                raise ValueError('An item may belong to only one pack-owned EMI family')
            ids.add(resource_id)
            claimed.update(members)
            namespace, path = resource_id.split(':', 1)
            translation = 'emi.group.create_skyweave.' + ('native.' + namespace + '.' if native else '') + path.replace('/', '.')
            # Finite exact IDs do not deserialize absent optional-provider stacks.
            # An empty native override deliberately matches no item: it retires
            # a competing shape group without hiding or changing its members.
            resources[f'assets/{namespace}/stack_groups/{path}.json'] = {
                'type': 'remi:regex', 'name': translation, 'priority': 0 if native else 100,
                'regex': '^(?:' + '|'.join(re.escape(x) for x in members) + ')$' if members else '(?!)',
            }
            names[translation] = label
    if names:
        resources['assets/create_skyweave/lang/en_us.json'] = names
    return resources
