"""Keep the released conditional policy bundles reproducible and side-correct."""
from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('parachutist_policies', ROOT / 'scripts/build-parachutist-policies.py')
POLICIES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(POLICIES)
EXPECTED = {
    'canopy-assembly-icons': ('client', 'assembly-icons', (1980, 1, 1, 0, 0, 0), zipfile.ZIP_DEFLATED, 0o100644,
                              '4841e17e68d50c9f50f89c28be0f8ddaf9578c31a9b24c595765bd4ea69dad95'),
    'parachutist-equipment': ('common', 'equipment', (1980, 1, 1, 0, 0, 0), zipfile.ZIP_STORED, 0o100644,
                             '899ebae03ca03509c53ed104f5f00c7dd657bda8534a22ef5f313699d0843eda'),
    'parachutist-red-bull-removal': ('common', 'red-bull', (2026, 11, 28, 0, 0, 0), zipfile.ZIP_DEFLATED, 0o644,
                                    '0937d43af99a7e28e3770e3550379e98e59f0955024c0ee9ded5d96890c4c069'),
}


class ParachutistPolicyTests(unittest.TestCase):
    def fixture(self, root):
        shutil.copytree(ROOT / 'authoring/parachutist-policies', root / 'authoring/parachutist-policies')

    def build(self, root, name, check=False):
        side, folder, stamp, compression, mode, digest = EXPECTED[name]
        with redirect_stdout(io.StringIO()):
            POLICIES.build(root, name, folder, stamp, compression, mode, digest, check)
        return root / 'overrides' / side / 'config/skyweave/data-packs' / (name + '.zip')

    def test_exact_admitted_bytes_and_client_only_icons(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            for name, (side, *_, digest) in EXPECTED.items():
                output = self.build(root, name)
                self.assertEqual(hashlib.sha256(output.read_bytes()).hexdigest(), digest)
                self.build(root, name, check=True)
                other = 'common' if side == 'client' else 'client'
                self.assertFalse((root / 'overrides' / other / 'config/skyweave/data-packs' / output.name).exists())
                with zipfile.ZipFile(output) as archive:
                    self.assertIsNone(archive.testzip())
                    self.assertIn('pack.mcmeta', archive.namelist())

    def test_source_change_refuses_before_replacing_the_last_qualified_bundle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            output = self.build(root, 'parachutist-equipment')
            before = output.read_bytes()
            source = root / 'authoring/parachutist-policies/equipment/pack.mcmeta'
            source.write_bytes(source.read_bytes() + b'\n')
            with self.assertRaisesRegex(ValueError, 'Qualified policy changed'):
                self.build(root, 'parachutist-equipment')
            self.assertEqual(output.read_bytes(), before)

    def test_check_requires_the_generated_bundle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            with self.assertRaisesRegex(ValueError, 'missing or stale'):
                self.build(root, 'canopy-assembly-icons', check=True)


if __name__ == '__main__':
    unittest.main()
