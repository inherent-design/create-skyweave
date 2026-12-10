#!/usr/bin/env python3
"""Derive Replay Studio from locked pack content, then build its empack snapshot."""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile

STUDIO = Path(__file__).resolve().parent
ROOT = STUDIO.parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from building_authoring.environment import locked_path, native_metadata
from pack_identity import MOD_PATH, identity, verify_resource


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_file(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Independent APFS clones avoid allocating duplicate large dependencies on macOS.
    if sys.platform == 'darwin':
        subprocess.run(['cp', '-c', str(source), str(destination)], check=True)
    else:
        shutil.copy2(source, destination)


def local_override(definition):
    """Admit an explicitly selected local candidate without changing the parent pin."""
    source = definition.get('source', {})
    if source.get('kind') != 'local':
        raise ValueError('Studio dependency overrides must select a local candidate')
    relative = Path(source['path'])
    path = (ROOT / relative).resolve(strict=True)
    if relative.is_absolute() or not path.is_relative_to(ROOT.resolve()):
        raise ValueError('Studio candidates must be inside the parent project')
    content = path.read_bytes()
    if definition.get('digests', {}).get('sha256') != hashlib.sha256(content).hexdigest():
        raise ValueError('Studio candidate SHA-256 disagrees with its selection')
    return path, content


def verify_locked_inputs(parent, derived, selected, overrides):
    """A derived profile inherits qualified versions and bytes, not latest resolution."""
    if set(derived) != set(selected):
        raise ValueError('Studio locked dependency closure differs from its parent selection')
    for key in sorted(set(selected) - set(overrides)):
        original, actual = parent[key], derived[key]
        if (original['selection'] != actual['selection'] or
                [file['expected'] for file in original['files']] !=
                [file['expected'] for file in actual['files']]):
            raise ValueError(f'Studio locked input differs from parent: {key}')


def feature_overrides(content, values):
    lines = content.decode().splitlines()
    for key, value in values.items():
        if not isinstance(value, bool) or not key or any(c in key for c in '=\r\n'):
            raise ValueError('Studio feature overrides require property names and booleans')
        matches = [i for i, line in enumerate(lines) if line.partition('=')[0].strip() == key]
        if len(matches) > 1:
            raise ValueError(f'Duplicate Studio feature property: {key}')
        line = f'{key}={str(value).lower()}'
        if matches:
            lines[matches[0]] = line
        else:
            lines.append(line)
    return ('\n'.join(lines) + '\n').encode()


def parent_resource(manifest, release_tag=None):
    expected = identity({'schema': 2, 'pack_id': manifest['pack']['id'],
                         'version': manifest['pack']['version']}, release_tag)
    path = ROOT / 'overrides/common' / MOD_PATH
    if not path.is_file():
        raise ValueError('Prepare the parent pack first with scripts/build-pack.py; Resource Patches is missing')
    data = path.read_bytes()
    verify_resource(data, expected)
    return data


def verify_snapshot(path, version, resource):
    """Keep Studio's consumer identity distinct from its inherited Resource Patches."""
    prefix = '.minecraft/.empack-consumer/'
    with ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or MOD_PATH in names or '.minecraft/' + MOD_PATH in names:
            raise ValueError('Replay Studio has duplicate entries or conflicting Resource Patches owners')
        if archive.testzip() is not None:
            raise ValueError('Replay Studio archive failed its CRC check')
        recipe = json.loads(archive.read(prefix + 'release.json'))
        if recipe.get('pack') != 'create_skyweave_replay_studio' or recipe.get('version') != version:
            raise ValueError('Replay Studio consumer identity disagrees with its manifest')
        entries = [entry for entry in recipe['files'] if entry['destination'] == MOD_PATH]
        expected_hash = hashlib.sha256(resource).hexdigest()
        expected_source = {'kind': 'asset', 'path': 'assets/' + expected_hash}
        if len(entries) != 1 or entries[0]['sha256'] != expected_hash or entries[0]['source'] != expected_source:
            raise ValueError('Replay Studio must carry exactly the prepared parent Resource Patches')
        if archive.read(prefix + expected_source['path']) != resource:
            raise ValueError('Replay Studio Resource Patches payload differs from its parent')


def projection_sources(root, dependency_paths):
    """Leave provider placements to empack; project only authored inputs."""
    return {path.relative_to(root).as_posix(): path
            for folder in ('overrides', 'templates')
            for path in sorted((root / folder).rglob('*'))
            if path.is_file() and path.name != '.DS_Store'
            and path.relative_to(root).as_posix() not in dependency_paths}


def prepare(check=False, release_tag=None):
    import yaml

    manifest = yaml.safe_load((ROOT / 'empack.yml').read_text())
    parent_resource(manifest, release_tag)
    lock = yaml.safe_load((ROOT / 'empack.lock').read_text())
    bindings = yaml.safe_load((ROOT / 'empack.bindings.yml').read_text())
    selection = json.loads((STUDIO / 'selection.json').read_text())
    excluded = set(selection['excluded'])
    if excluded - lock['dependencies'].keys():
        raise ValueError(f'Review retired exclusion keys: {sorted(excluded - lock["dependencies"].keys())}')
    selected = lock['dependencies'].keys() - excluded
    overrides = selection.get('dependencyOverrides', {})
    if overrides.keys() - selected:
        raise ValueError('Studio dependency overrides must name retained dependencies')
    for key in selected:
        missing = set(lock['required-edges'].get(key, [])) - selected
        if missing:
            raise ValueError(f'{key} still requires excluded providers: {sorted(missing)}')
    recipe = {'schema': manifest['schema'], 'pack': {
        'id': 'create_skyweave_replay_studio', 'name': 'Create Skyweave Replay Studio',
        'version': '0.1.0', 'authors': manifest['pack']['authors'],
        'description': 'Skyweave content, shaders, and replay editing without optional runtime optimizers.'},
        'runtime': deepcopy(manifest['runtime']), 'dependencies': {},
        'build': {'default': ['prism'], 'profiles': {'prism': deepcopy(manifest['build']['profiles']['prism'])}},
        'sources': deepcopy(manifest['sources'])}
    if 'dependency-policy' in manifest:
        recipe['dependency-policy'] = deepcopy(manifest['dependency-policy'])
    provided, required, removed = {}, {}, {}
    for key, entry in sorted(lock['dependencies'].items()):
        ids, needs = set(), set()
        if entry['content'] == 'mod':
            payloads = ([local_override(overrides[key])[1]] if key in overrides else
                        [locked_path(ROOT, file).read_bytes() for file in entry['files']])
            for payload in payloads:
                a, b = native_metadata(payload, connector='connector' in selected)
                ids.update(a)
                needs.update(b)
        if key not in selected:
            removed[key] = sorted(ids)
            continue
        provided[key], required[key] = ids, needs
        if key in overrides:
            dependency = deepcopy(overrides[key])
        elif key in manifest['dependencies']:
            dependency = deepcopy(manifest['dependencies'][key])
        else:
            project = entry['selection']['project']
            dependency = {'source': f"{project['provider']}:{project['project']}", 'type': entry['content']}
        if isinstance(dependency, str):
            dependency = {'source': dependency}
        # A fresh derived lock must not independently resolve newer provider versions.
        if key not in overrides and entry['selection'] is not None:
            dependency['pin'] = entry['selection']['selection']['id']
            dependency.pop('releases', None)
        source = dependency.get('source')
        if isinstance(source, dict) and source.get('kind') == 'local':
            original = (ROOT / source['path']).resolve(strict=True)
            relative = Path('.local-artifacts') / original.name
            dependency['source']['path'] = relative.as_posix()
            if not check and original != (STUDIO / relative).resolve():
                copy_file(original, STUDIO / relative)
        # Keep inherited transitive participation rather than promoting it to unrelated roots.
        if key in manifest['dependencies']:
            recipe['dependencies'][key] = dependency
    available = {'minecraft', 'neoforge', 'forge', 'java'}
    available.update(name for ids in provided.values() for name in ids)
    # Connector supplies the loader bridge; FFAPI aliases come from its descriptor above.
    if {'connector', 'forgified-fabric-api'} <= selected:
        available.add('fabricloader')
    absent = {k: sorted(v - available) for k, v in required.items() if v - available}
    if absent:
        raise ValueError(f'Native required mod IDs are missing: {absent}')
    omitted = set(selection['omittedConfigs'])
    omitted.update(p['destination'] for key in excluded for file in lock['dependencies'][key]['files']
                   for p in file['placements'])
    policies = {k: v for k, v in bindings['policies'].items() if k not in omitted and not k.startswith('config/bluemap/')}
    authored_bindings = {'schema': bindings['schema'], 'bindings': {
        k: deepcopy(v) for k, v in bindings['bindings'].items() if k in selected}, 'policies': policies}
    generated = {'empack.yml': yaml.safe_dump(recipe, sort_keys=False, allow_unicode=True),
                 'empack.bindings.yml': yaml.safe_dump(authored_bindings, sort_keys=False, allow_unicode=True)}
    dependency_paths = {f'overrides/{p["layer"]}/{p["destination"]}'
                        for entry in lock['dependencies'].values() for file in entry['files']
                        for p in file['placements']}
    files = {}
    for path, source in projection_sources(ROOT, dependency_paths).items():
        if path.startswith(('overrides/common/', 'overrides/client/')):
            relative = path.split('/', 2)[2]
            if relative in omitted or relative.startswith('config/bluemap/'):
                continue
            files[path] = source.read_bytes()
        elif path.startswith('templates/client/'):
            files[path] = source.read_bytes()
    template = 'templates/client/instance.cfg.template'
    files[template] = files[template].decode().replace('name=Create: Skyweave', 'name=Create: Skyweave Replay Studio').encode()
    sodium_path = 'overrides/common/config/sodium-options.json'
    sodium = json.loads(files[sodium_path])
    for option in ('animate_only_visible_textures', 'use_entity_culling', 'use_fog_occlusion', 'use_block_face_culling'):
        sodium['performance'][option] = False
    files[sodium_path] = (json.dumps(sodium, indent=2) + '\n').encode()
    flywheel = 'overrides/common/config/flywheel-client.toml'
    files[flywheel] = files[flywheel].replace(b'limitUpdates = true', b'limitUpdates = false')
    emf_path = 'overrides/client/config/entity_model_features.json'
    emf = json.loads(files[emf_path])
    emf['animationLODDistance'] = 0
    emf['animationFrameSkipDuringIrisShadowPass'] = False
    files[emf_path] = (json.dumps(emf, indent=2) + '\n').encode()
    flashback_path = 'overrides/client/config/flashback/flashback.json'
    flashback = json.loads(files[flashback_path])
    flashback['exporting'] = {'exportRenderDummyFrames': 0}
    flashback['internalExport']['audioCodec'] = 'AAC'
    files[flashback_path] = (json.dumps(flashback, indent=2) + '\n').encode()
    features = 'overrides/common/config/skyweave/skyweave_compat-features.properties'
    files[features] = feature_overrides(files[features], selection.get('featureOverrides', {}))
    if not check and not (STUDIO / 'empack.lock').exists():
        # Start with exact retained provider evidence. Native removal records the deliberate
        # participation change; deleting rows from a copied lock would forge that transition.
        for name in ('empack.yml', 'empack.bindings.yml', 'empack.lock'):
            shutil.copy2(ROOT / name, STUDIO / name)
        subprocess.run(['empack', '--workdir', str(STUDIO), '--yes', 'remove',
                        '--acknowledge-unknown', *sorted(excluded)], check=True)
    # Snapshot recipes retain player ownership after the initial install.
    for name, text in generated.items():
        if check:
            if not (STUDIO / name).is_file() or (STUDIO / name).read_text() != text:
                raise ValueError(f'Regenerate {name}: parent intent or Studio selection changed')
        else:
            (STUDIO / name).write_text(text)
    expected = set(files)
    existing = set(projection_sources(STUDIO, dependency_paths))
    if check and existing != expected:
        raise ValueError(f'Derived file list changed: {sorted(existing ^ expected)}')
    if not check:
        for relative in existing - expected:
            (STUDIO / relative).unlink()
    for relative, content in files.items():
        destination = STUDIO / relative
        if check:
            if destination.read_bytes() != content:
                raise ValueError(f'Derived input differs: {relative}')
        elif not destination.is_file() or destination.read_bytes() != content:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(content)
    report = {'source': {p: digest(ROOT / p) for p in ('empack.yml', 'empack.lock', 'empack.bindings.yml')},
              'selected': sorted(selected), 'excluded': selection['excluded'], 'removedModIds': removed,
              'dependencyOverrides': overrides, 'featureOverrides': selection.get('featureOverrides', {}),
              'requiredNativeModIdsMissing': absent, 'providedModIds': {k: sorted(v) for k, v in provided.items()},
              'derivedFiles': {p: hashlib.sha256(b).hexdigest() for p, b in files.items()},
              'nativeQualification': 'World loading and replay rendering are not established by derivation checks.'}
    if not check:
        (STUDIO / 'source-report.json').write_text(json.dumps(report, indent=2) + '\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true', help='Refresh source and exact manifest without empack acquisition/export')
    parser.add_argument('--check', action='store_true', help='Verify derived source and exact dependency closure without writes')
    parser.add_argument('--release-tag', help='Require the already prepared parent resources to match this exact release tag')
    args = parser.parse_args()
    import yaml

    report = prepare(args.check, args.release_tag)
    if args.check:
        parent = yaml.safe_load((ROOT / 'empack.lock').read_text())['dependencies']
        derived = yaml.safe_load((STUDIO / 'empack.lock').read_text())['dependencies']
        verify_locked_inputs(parent, derived, report['selected'], report['dependencyOverrides'])
    if not args.check and not args.prepare_only:
        subprocess.run(['empack', '--workdir', str(STUDIO), '--yes', 'sync', '--materialize'], check=True)
        parent = yaml.safe_load((ROOT / 'empack.lock').read_text())['dependencies']
        derived = yaml.safe_load((STUDIO / 'empack.lock').read_text())['dependencies']
        verify_locked_inputs(parent, derived, report['selected'], report['dependencyOverrides'])
        subprocess.run(['empack', '--workdir', str(STUDIO), 'build', '--yes', '--optional-defaults', 'prism'], check=True)
        output = json.loads(subprocess.check_output(
            ['empack', '--workdir', str(STUDIO), 'build', '--explain', '--json', '--profile', 'prism'], text=True))
        manifest = yaml.safe_load((ROOT / 'empack.yml').read_text())
        if output['pack_id'] != 'create_skyweave_replay_studio' or len(output['profiles']) != 1:
            raise ValueError('Expected one Replay Studio Prism snapshot')
        verify_snapshot(STUDIO / output['profiles'][0]['output'], output['version'],
                        parent_resource(manifest, args.release_tag))
    print(json.dumps({'selectedDependencies': len(report['selected']), 'excluded': list(report['excluded']),
                      'missingNativeProviders': report['requiredNativeModIdsMissing'], 'check': args.check}, indent=2))


if __name__ == '__main__':
    main()
