"""Inspect selected patch inputs and their authored references without acquiring or rewriting files."""
import argparse
import json
from pathlib import Path
from resource_inputs import resolve_sources
from village_outputs import owned_paths

ROOT = Path(__file__).resolve().parents[1]
RECIPES = ('visual-patches.json', 'resource-pack-repairs.json')


def inspect(root, dependency=None):
    selected = {}
    for name in RECIPES:
        recipe = resolve_sources(root, json.loads((root / 'authoring' / name).read_text()))
        for key, source in recipe['sources'].items():
            if dependency is None or key == dependency:
                selected.setdefault(key, []).append({'source': 'authoring/' + name, **source})
    references = []
    def visit(value, pointer, source):
        if isinstance(value, dict):
            for key, child in value.items():
                visit(child, pointer + '/' + key.replace('~', '~0').replace('/', '~1'), source)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                visit(child, pointer + '/' + str(index), source)
        elif isinstance(value, str) and value in selected:
            references.append({'input': value, 'source': source, 'pointer': pointer})
    for file in sorted((root / 'authoring').glob('*.json')):
        visit(json.loads(file.read_text()), '', file.relative_to(root).as_posix())
    return {'inputs': selected, 'references': references}


def output_owner(root, value):
    path = Path(value)
    if path.is_absolute() or '..' in path.parts:
        raise ValueError('Use an output path relative to the pack repository')
    name = path.as_posix()
    if name in owned_paths(root):
        return {'output': name, 'kind': 'generated', 'edit': 'authoring/villages.json',
                'prepare': 'python3 scripts/build-pack.py --prepare-only'}
    if name.startswith('overrides/common/config/ftbquests/quests/'):
        return {'output': name, 'kind': 'quest output; verify its ownership marker',
                'edit': 'authoring/quests/', 'prepare': 'python3 scripts/generate-quests.py --preview'}
    if name.startswith('resource-patches/') and (root / path).is_file():
        return {'output': name, 'kind': 'maintained static resource', 'edit': name,
                'prepare': 'python3 scripts/build-pack.py --prepare-only'}
    return {'output': name, 'kind': 'unclassified',
            'next': 'Consult docs/developers/patches.md; do not overwrite an unknown owner'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dependency', help='Patch input key to investigate')
    parser.add_argument('--output', help='Identify the source owner of a repository-relative output')
    parser.add_argument('--json', action='store_true', help='Emit the same inspection as structured JSON')
    args = parser.parse_args()
    report = output_owner(ROOT, args.output) if args.output else inspect(ROOT, args.dependency)
    if args.json:
        print(json.dumps(report, indent=2))
    elif args.output:
        print(json.dumps(report, indent=2))
    else:
        print(f"Selected patch inputs: {len(report['inputs'])}; authored references: {len(report['references'])}")
        for key, sources in report['inputs'].items():
            print(key)
            for source in sources:
                print(f"  {source['source']}: {source.get('path', 'unavailable')} ({source.get('version', 'unversioned')})")
            for reference in report['references']:
                if reference['input'] == key:
                    print(f"  Reference: {reference['source']}#{reference['pointer']}")
