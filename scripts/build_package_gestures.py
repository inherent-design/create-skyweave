"""Build independently authored package gestures for optional exact-bundle Compat admission."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path

from archive_output import archive_bytes, publish
from model_authoring import require

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = Path('overrides/client/config/skyweave/animation-packs/package-gestures.zip')
INPUTS = ('authoring/package-gestures.json', 'LICENSE', 'NOTICE')
ITEMS = [f'create:cardboard_package_{size}' for size in ('10x12', '10x8', '12x10', '12x12')]


def build(config, license_text, notice_text):
    require(config.get('schema') == 1 and config.get('items') == ITEMS,
            'Package gestures require the exact four supported item IDs')
    bindings = config['body_bindings']
    body = config['body_animations']
    first_person = config['first_person_animations']
    profiles = config['native_profiles']
    require(set(bindings) == {'format_version', 'items'} and set(profiles) == {'itemSpecific'},
            'Package resources cannot override global bindings or tuning')
    require(bindings.get('format_version') == 2 and set(bindings['items']) == set(ITEMS)
            and set(profiles['itemSpecific']) == set(ITEMS), 'Package bindings/profile scope changed')
    require(len(body['animations']) == 8 and all(name.startswith('skyweave_package_')
            for name in body['animations']), 'Expected eight independently authored package body clips')
    require(set(first_person['animations']) == {'skyweave_package_fp_charge', 'skyweave_package_fp_release'},
            'Only native-owner package charge and release clips are supported')
    require(first_person['animations']['skyweave_package_fp_charge']['loop'] == 'hold_on_last_frame',
            'Native package charge must retain its final frame')
    for item in ITEMS:
        binding = bindings['items'][item]
        require(binding['sequence']['behavior'] == 'bow' and binding['sequence']['charge_ticks'] == 20,
                'Expected the native generic charged-use body timeline')
        for entry in binding['animations'].values():
            require(set(entry) == {'clip', 'one_handed'} and all(name in body['animations']
                    for name in entry.values()), 'Package body binding references a missing clip')
        profile = profiles['itemSpecific'][item]
        require(profile['kind'] == profile['armKind'] == 'FULL_BLOCK'
                and profile['transforms'] == {'right': {'scale': 1.0}, 'left': {'scale': 1.0}},
                'Package fitting must preserve unit item scale and native geometry')
        require(profile['customAnimation'] == [
            {'type': 'use_trident', 'name': 'skyweave_package_fp_charge'},
            {'type': 'use_trident_throw', 'name': 'skyweave_package_fp_release'}],
            'Expected original charged-throw controller bindings')
    def finite(value):
        if isinstance(value, dict):
            return all(finite(v) for v in value.values())
        if isinstance(value, list):
            return all(finite(v) for v in value)
        return type(value) not in (int, float) or math.isfinite(value)
    require(finite(config), 'Package gesture values must be finite')
    entries = {
        'pack.mcmeta': {'pack': {'pack_format': 34, 'description': 'Skyweave package gestures'}},
        'assets/skyweave_compat/animation/package_gestures.json': {'schema': 1, 'items': ITEMS},
        'assets/punchy_moves/compat/zzz_skyweave_package_gestures.json': bindings,
        'assets/punchy_moves/animations/skyweave_package_gestures.json': body,
        'assets/minecraft/punchy/animations/skyweave_package_gestures.animation.json': first_person,
        'assets/minecraft/punchy/compat/zzz_skyweave_package_gestures.json': profiles,
    }
    encoded = {name: (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode()
               for name, value in entries.items()}
    encoded.update({'LICENSE': license_text, 'NOTICE': notice_text})
    return archive_bytes(encoded, (2026, 12, 11, 0, 0, 0))


def generate(root=ROOT, output=None, check=False):
    before = {name: (root / name).read_bytes() for name in INPUTS}
    config = json.loads(before[INPUTS[0]])
    expected = config.get('sha256')
    require(isinstance(expected, str) and re.fullmatch(r'[0-9a-f]{64}', expected),
            'Expected the package bundle SHA-256 matching Compat admission')
    data = build(config, before['LICENSE'], before['NOTICE'])
    digest = hashlib.sha256(data).hexdigest()
    require(digest == expected, f'Package bundle changed ({digest}); review matching Compat admission before exporting')
    require(all((root / name).read_bytes() == value for name, value in before.items()),
            'Package gesture inputs changed during generation; previous output preserved')
    return publish(output or root / OUTPUT, data, check), digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed, digest = generate(args.root, args.output, args.check)
    print(f'Package gestures: {"updated" if changed else "current"}, sha256 {digest}')


if __name__ == '__main__':
    main()
