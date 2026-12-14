"""Prepare mode-bound resource identity, build selected exports and inspect their payloads."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from pack_identity import explanation, identity, verify_export


# One preparation order shared by local builds, CI, and derived consumers.
PREPARERS = (
    'build-parachutist-policies.py',
    'build-resource-pack-repairs.py',
    'build-resource-patches.py',
    'build-visual-patches.py',
    'build-animation-packs.py',
    'build_package_gestures.py',
    'build_dough_gestures.py',
)


def prepare(root, report, release_tag=None, check=False):
    """Regenerate owned outputs, or verify them; input acquisition may use the network."""
    identity(report, release_tag)  # Refuse a bad release context before any effects.
    completed = []
    for name in PREPARERS:
        command = [sys.executable, str(root / 'scripts' / name)]
        if name == 'build-resource-patches.py' and release_tag is not None:
            command += ['--release-tag', release_tag]
        if check:
            command.append('--check')
        try:
            subprocess.run(command, cwd=root, check=True, stdout=sys.stderr)
        except (subprocess.CalledProcessError, OSError):
            action = 'Verification' if check else 'Preparation'
            print(f'{action} failed in {name}; completed: {", ".join(completed) or "none"}. '
                  'The failed step may have partial effects. Inspect generated changes before retrying.',
                  file=sys.stderr)
            raise
        completed.append(name)
    return completed


def export_prepared(root, report, release_tag=None, delivery=None):
    """Export the prepared source and verify the exact native output identities."""
    expected = identity(report, release_tag)
    command = ['empack', 'build', '--yes', '--optional-defaults']
    if delivery is not None:
        command += ['--delivery', delivery]
    for profile in report['profiles']:
        command += ['--profile', profile['name']]
    subprocess.run(command, cwd=root, check=True, stdout=sys.stderr)
    receipts = []
    for profile in report['profiles']:
        relative = Path(profile['output'])
        if relative.is_absolute() or relative.parts[:1] != ('dist',) or '..' in relative.parts:
            raise ValueError('Build output must stay inside dist')
        receipts.append(verify_export(root / relative, expected))
    print(json.dumps({'packIdentity': expected.properties(), 'exports': receipts}, indent=2))
    return receipts


def build(root, report, release_tag=None, delivery=None):
    prepare(root, report, release_tag)
    return export_prepared(root, report, release_tag, delivery)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', action='append', default=[], help='Native empack profile; default uses the manifest selection')
    parser.add_argument('--delivery', choices=('references', 'bundled'), help='Override native dependency delivery; default uses each profile')
    parser.add_argument('--release-tag', help='Exact manifest release tag; default embeds DEV')
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--prepare-only', action='store_true', help='Regenerate owned outputs without building exports; may acquire inputs')
    action.add_argument('--check-prepared', action='store_true', help='Verify existing outputs without rewriting them; may acquire missing inputs')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    report = explanation(root, args.profile, args.delivery)
    if args.prepare_only or args.check_prepared:
        steps = prepare(root, report, args.release_tag, args.check_prepared)
        print(json.dumps({'action': 'verified' if args.check_prepared else 'prepared', 'steps': steps}))
    else:
        build(root, report, args.release_tag, args.delivery)
