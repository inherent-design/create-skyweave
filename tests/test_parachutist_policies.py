"""Keep the released conditional policy bundles reproducible and side-correct."""
from contextlib import redirect_stdout
import hashlib
import io
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / 'scripts'))
import resource_bundles as POLICIES
import json
EXPECTED = {
    'canopy-assembly-icons': ('client', 'assembly-icons', (1980, 1, 1, 0, 0, 0), zipfile.ZIP_DEFLATED, 0o100644,
                              '4841e17e68d50c9f50f89c28be0f8ddaf9578c31a9b24c595765bd4ea69dad95'),
    'parachutist-equipment': ('common', 'equipment', (1980, 1, 1, 0, 0, 0), zipfile.ZIP_STORED, 0o100644,
                             '899ebae03ca03509c53ed104f5f00c7dd657bda8534a22ef5f313699d0843eda'),
    'parachutist-red-bull-removal': ('common', 'red-bull', (2026, 11, 28, 0, 0, 0), zipfile.ZIP_DEFLATED, 0o644,
                                    '0937d43af99a7e28e3770e3550379e98e59f0955024c0ee9ded5d96890c4c069'),
}


class ParachutistPolicyTests(unittest.TestCase):
    def fixture(self, root, legacy=True):
        shutil.copytree(ROOT / 'resource-patches/packs', root / 'resource-patches/packs')
        (root / 'authoring').mkdir()
        shutil.copy2(ROOT / 'authoring/resource-bundles.json', root / 'authoring/resource-bundles.json')
        if legacy:
            path = root / 'authoring/resource-bundles.json'
            document = json.loads(path.read_text())
            for bundle in document['bundles']:
                if bundle['id'] == 'island-ores':
                    continue
                side, _, stamp, compression, mode, digest = EXPECTED[bundle['id']]
                bundle['compatibility_export'] = dict(
                    path=f"overrides/{side}/config/skyweave/data-packs/{bundle['id']}.zip",
                    timestamp=stamp, compression='stored' if compression == zipfile.ZIP_STORED else 'deflated',
                    mode=mode, sha256=digest)
            path.write_text(json.dumps(document))

    def build(self, root, name, check=False):
        side, folder, stamp, compression, mode, digest = EXPECTED[name]
        with redirect_stdout(io.StringIO()):
            POLICIES.build(root, check)
        return root / 'overrides' / side / 'config/skyweave/data-packs' / (name + '.zip')

    def test_current_bundled_consumer_has_no_external_transport(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root, legacy=False)
            document = POLICIES.build(root, check=True)
            self.assertEqual({b['id'] for b in document['bundles']}, set(EXPECTED) | {'island-ores'})
            self.assertTrue(all('compatibility_export' not in b for b in document['bundles']))
            self.assertFalse((root / 'overrides').exists())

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
            source = root / 'resource-patches/packs/parachutist-equipment/pack.mcmeta'
            source.write_bytes(source.read_bytes() + b'\n')
            with self.assertRaisesRegex(ValueError, 'Qualified conditional resource pack changed'):
                self.build(root, 'parachutist-equipment')
            self.assertEqual(output.read_bytes(), before)

    def test_check_requires_the_generated_bundle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            with self.assertRaisesRegex(ValueError, 'missing or stale'):
                self.build(root, 'canopy-assembly-icons', check=True)

    def test_directory_content_identity_is_independent_of_zip_transport(self):
        entries = {'pack.mcmeta': b'{}', 'data/fixture/recipe/test.json': b'{"result":1}'}
        self.assertEqual(POLICIES.tree_digest(entries),
                         'f11901107620fa944ed33e519c224b19b468e30660b145a445d23f505e2f92e8')

    def test_registry_rejects_duplicate_packs_and_cross_side_resources_before_publication(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); self.fixture(root)
            path = root / 'authoring/resource-bundles.json'
            document = json.loads(path.read_text())
            document['bundles'].append(document['bundles'][0])
            path.write_text(json.dumps(document))
            with self.assertRaisesRegex(ValueError, 'duplicate'):
                POLICIES.build(root)
            self.assertFalse((root / 'overrides').exists())
            document['bundles'].pop()
            bundle = document['bundles'][0]
            source = root / 'resource-patches/packs' / bundle['id']
            foreign = source / 'data/fixture/recipe/test.json'
            foreign.parent.mkdir(parents=True); foreign.write_text('{}')
            bundle['tree_sha256'] = POLICIES.tree_digest(POLICIES.bundle_entries(source))
            path.write_text(json.dumps(document))
            with self.assertRaisesRegex(ValueError, 'resource sides'):
                POLICIES.build(root)
            self.assertFalse((root / 'overrides').exists())


if __name__ == '__main__':
    unittest.main()
