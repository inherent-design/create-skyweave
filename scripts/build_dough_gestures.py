"""Build the provisionally selected dough gestures for exact-bundle Compat admission."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path

from archive_output import archive_bytes, publish
from model_authoring import require

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = Path('overrides/client/config/skyweave/animation-packs/dough-gestures.zip')
INPUTS = ('authoring/dough-pull-trial.json', 'LICENSE', 'NOTICE')
ITEM = 'kaleidoscope_cookery:raw_dough'


def build(config, license_text, notice_text):
    require(config.get('schema') == 1 and config.get('status') == 'provisional-native-components',
            'Dough output requires the selected provisional candidate')
    require(config.get('items') == [ITEM], 'Dough trial requires the exact single native item')
    require(config.get('native_contract') == {
        'artifact_sha256': '49f61b54e38298d90bccd22d23af4ae2a43a5c260c97f2c90941845f11bd0aff',
        'release_minimum_ticks': 30, 'model_pull_divisor': 10,
        'predicate_thresholds': [0, .1, 1, 2, 3]}, 'Native dough model/release contract changed')
    bindings, profiles = config['body_bindings'], config['native_profiles']
    require(set(bindings) == {'format_version', 'items'} and bindings['format_version'] == 2
            and set(bindings['items']) == {ITEM} and set(profiles) == {'itemSpecific'}
            and set(profiles['itemSpecific']) == {ITEM}, 'Dough cannot override global or foreign bindings')
    binding = bindings['items'][ITEM]
    require(binding['sequence']['behavior'] == 'bow' and binding['sequence']['charge_ticks'] == 30
            and binding['sequence']['minimum_charge_ticks'] == 30,
            'Native body-use timeline must follow the 30-tick release threshold')
    body, fp = config['body_animations'], config['first_person_animations']
    require(set(body['animations']) == {f'skyweave_dough_pull_{name}{suffix}'
            for name in ('charge', 'hold', 'release') for suffix in ('', '_one')},
            'Expected six own dough body clips')
    require(set(binding['animations']) == {'charge', 'hold', 'release'}, 'Unexpected dough body action')
    for action, entry in binding['animations'].items():
        require(entry == {'clip': f'skyweave_dough_pull_{action}',
                          'one_handed': f'skyweave_dough_pull_{action}_one'}, 'Dough clip reference changed')
    require(set(fp['animations']) == {'skyweave_dough_fp_charge', 'skyweave_dough_fp_charge_one'},
            'Only active-use dough FP clips are admitted; no cached release/carry driver')
    for name, clip in body['animations'].items():
        require(set(clip['bones']) == ({'right_arm'} if name.endswith('_one') else {'right_arm', 'left_arm'}),
                'Dough body clips may affect only the declared hands')
        expected = (1, True) if '_hold' in name else (.25, False) if '_release' in name else (1.5, False)
        require((clip['animation_length'], clip['loop']) == expected, 'Dough body clock domain changed')
    for name, clip in fp['animations'].items():
        require(clip['animation_length'] == 1.5 and clip['loop'] == 'hold_on_last_frame',
                'Dough FP pose must reach and retain the native-ready frame')
        require(set(clip['bones']) == ({'right_arm'} if name.endswith('_one') else {'right_arm', 'left_arm'}),
                'Dough FP clip may affect only the declared hands')
    require(profiles['itemSpecific'][ITEM] == {'kind': 'FULL_BLOCK', 'armKind': 'FULL_BLOCK',
            'transforms': {'right': {'scale': 1.0}, 'left': {'scale': 1.0}}},
            'Dough trial preserves unit model scale; no gameplay/model replacement')
    def finite(value):
        if isinstance(value, dict):
            return all(finite(v) for v in value.values())
        if isinstance(value, list):
            return all(finite(v) for v in value)
        return type(value) not in (int, float) or math.isfinite(value)
    require(finite(config), 'Dough pose values must be finite')
    entries = {
        'pack.mcmeta': {'pack': {'pack_format': 34, 'description': 'Skyweave dough pulling trial'}},
        'assets/skyweave_compat/animation/dough_trial.json': {'schema': 1, 'items': [ITEM]},
        'assets/punchy_moves/compat/zzz_skyweave_dough_trial.json': bindings,
        'assets/punchy_moves/animations/skyweave_dough_trial.json': body,
        'assets/minecraft/punchy/animations/skyweave_dough_trial.animation.json': fp,
        'assets/minecraft/punchy/compat/zzz_skyweave_dough_trial.json': profiles,
    }
    encoded = {name: (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode()
               for name, value in entries.items()}
    encoded.update({'LICENSE': license_text, 'NOTICE': notice_text})
    return archive_bytes(encoded, (2026, 12, 11, 0, 0, 0))


def generate(root, output=None, check=False):
    before = {name: (root / name).read_bytes() for name in INPUTS}
    config = json.loads(before[INPUTS[0]])
    expected = config.get('sha256')
    require(isinstance(expected, str) and re.fullmatch(r'[0-9a-f]{64}', expected),
            'Expected the dough bundle SHA-256 matching Compat admission')
    data = build(config, before['LICENSE'], before['NOTICE'])
    digest = hashlib.sha256(data).hexdigest()
    require(digest == expected, f'Dough bundle changed ({digest}); review matching Compat admission before exporting')
    require(all((root / name).read_bytes() == value for name, value in before.items()),
            'Dough source changed during generation; previous output preserved')
    return publish(output or root / OUTPUT, data, check), digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed, digest = generate(args.root, args.output, args.check)
    print(f'Dough candidate: {"updated" if changed else "current"}, sha256 {digest}')


if __name__ == '__main__':
    main()
