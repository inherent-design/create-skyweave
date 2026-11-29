"""Generate the exact separately admitted E0 policy ZIPs from owned data."""
import argparse
import hashlib
import io
from pathlib import Path
import zipfile


def build(root, name, folder, timestamp, compression, mode, expected, check):
    source = root / 'authoring/parachutist-policies' / folder
    files = sorted(p for p in source.rglob('*') if p.is_file())
    if not files:
        raise ValueError('Policy source is empty: ' + str(source))
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w') as archive:
        for path in files:
            entry = zipfile.ZipInfo(path.relative_to(source).as_posix(), timestamp)
            entry.compress_type = compression
            entry.external_attr = mode << 16
            archive.writestr(entry, path.read_bytes())
    data = output.getvalue()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        raise ValueError('Qualified policy changed; obtain matching Compat admission: ' + name)
    side = 'client' if name == 'canopy-assembly-icons' else 'common'
    target = root / 'overrides' / side / 'config/skyweave/data-packs' / (name + '.zip')
    if check:
        if not target.is_file() or target.read_bytes() != data:
            raise ValueError('Generated policy is missing or stale: ' + str(target))
    elif not target.is_file() or target.read_bytes() != data:
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(target.name + '.tmp')
        temporary.write_bytes(data)
        temporary.replace(target)
    print(name + ': ' + actual)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    build(args.root, 'canopy-assembly-icons', 'assembly-icons', (1980, 1, 1, 0, 0, 0),
          zipfile.ZIP_DEFLATED, 0o100644,
          '4841e17e68d50c9f50f89c28be0f8ddaf9578c31a9b24c595765bd4ea69dad95', args.check)
    build(args.root, 'parachutist-equipment', 'equipment', (1980, 1, 1, 0, 0, 0),
          zipfile.ZIP_STORED, 0o100644,
          '899ebae03ca03509c53ed104f5f00c7dd657bda8534a22ef5f313699d0843eda', args.check)
    build(args.root, 'parachutist-red-bull-removal', 'red-bull', (2026, 11, 28, 0, 0, 0),
          zipfile.ZIP_DEFLATED, 0o644,
          '0937d43af99a7e28e3770e3550379e98e59f0955024c0ee9ded5d96890c4c069', args.check)


if __name__ == '__main__':
    main()
