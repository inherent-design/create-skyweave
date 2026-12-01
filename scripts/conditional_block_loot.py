"""Guard reviewed self-drop tables whose items are not always registered."""
import json
import re


def entries(document):
    if document.get('schema') != 1:
        raise ValueError('Unsupported conditional block-loot schema')
    result = {}
    for group in document['groups']:
        names = list(group.get('items', []))
        for pattern in group.get('item_patterns', []):
            names.extend(pattern.format(color=color) for color in document['colors'])
        for name in names:
            item = group['namespace'] + ':' + name
            if not re.fullmatch(r'[a-z0-9_]+:[a-z0-9_]+', item):
                raise ValueError('Invalid reviewed block-drop item: ' + item)
            table = group['namespace'] + ':blocks/' + name
            pool = {'rolls': 1.0, 'entries': [{'type': 'minecraft:item', 'name': item}]}
            if group['explosion_condition']:
                pool.update(bonus_rolls=0.0, conditions=[{'condition': 'minecraft:survives_explosion'}])
            value = {'type': 'minecraft:block', 'pools': [pool],
                     'neoforge:conditions': [{'type': 'neoforge:item_exists', 'item': item}]}
            if group['random_sequence']:
                value['random_sequence'] = table
            path = 'data/' + group['namespace'] + '/loot_table/blocks/' + name + '.json'
            if path in result:
                raise ValueError('Duplicate reviewed block-drop table: ' + table)
            result[path] = (json.dumps(value, indent=2) + '\n').encode()
    return result


def add_to(resources, document):
    generated = entries(document)
    collisions = sorted(resources.keys() & generated.keys())
    if collisions:
        raise ValueError('Conditional block loot overlaps authored resources: ' + ', '.join(collisions))
    resources.update(generated)
