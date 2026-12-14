"""Nested asset inputs remain tied to their actual published container and child bytes."""
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from resource_inputs import open_archive, resolve_sources


def zipped(path, data):
    buffer = io.BytesIO()
    with ZipFile(buffer, 'w') as output:
        output.writestr(path, data)
    return buffer.getvalue()


class NestedResourceInputs(unittest.TestCase):
    def test_pinned_child_exposes_its_assets(self):
        child = zipped('assets/example/models/item/bucket.json', b'{}')
        parent = zipped('META-INF/jarjar/example.jar', child)
        source = {'archive_entry': 'META-INF/jarjar/example.jar',
                  'nested_sha512': hashlib.sha512(child).hexdigest()}
        with open_archive(parent, source) as result:
            self.assertEqual(result.read('assets/example/models/item/bucket.json'), b'{}')

    def test_wrong_child_digest_is_refused(self):
        child = zipped('asset', b'changed')
        parent = zipped('META-INF/jarjar/example.jar', child)
        with self.assertRaisesRegex(ValueError, 'Changed nested'):
            open_archive(parent, {'archive_entry': 'META-INF/jarjar/example.jar', 'nested_sha512': '0' * 128})

    def test_traversal_and_missing_child_are_refused(self):
        parent = zipped('asset', b'unchanged')
        for entry in ('../example.jar', '/example.jar', 'META-INF/jarjar/missing.jar'):
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                open_archive(parent, {'archive_entry': entry, 'nested_sha512': '0' * 128})


class NativePatchInputs(unittest.TestCase):
    def fixture(self, root):
        lock = {'schema': 3, 'dependencies': {'provider': {
            'selection': {'selection': {'provider': 'modrinth', 'id': 'selected'}},
            'files': [{'slot': 'primary', 'placements': [{'layer': 'common', 'destination': 'mods/provider.jar'}],
                       'expected': {'digests': {'sha512': 'a' * 128}},
                       'acquisition': {'downloads': ['https://example.com/selected.jar']}}]}}}
        (root / 'empack.lock').write_text(json.dumps(lock))
        return lock

    def test_derive_current_identity_without_mutating_recipe_or_nested_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.fixture(root)
            recipe = {'sources': {'provider': {'dependency': 'provider', 'archive_entry': 'nested.jar',
                                                'nested_sha512': 'b' * 128}}}
            before = copy.deepcopy(recipe)
            actual = resolve_sources(root, recipe)['sources']['provider']
            self.assertEqual(actual['path'], 'pack/mods/provider.jar')
            self.assertEqual(actual['version'], 'selected')
            self.assertEqual(actual['sha512'], 'a' * 128)
            self.assertEqual(actual['nested_sha512'], 'b' * 128)
            self.assertEqual(recipe, before)
            self.assertEqual(resolve_sources(root, {'sources': {'provider': actual}}),
                             {'sources': {'provider': actual}})

    def test_ambiguous_and_escaping_placements_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            lock = self.fixture(root)
            recipe = {'sources': {'provider': {'dependency': 'provider'}}}
            file = lock['dependencies']['provider']['files'][0]
            for destination in ('../outside.jar', '/outside.jar'):
                file['placements'][0]['destination'] = destination
                (root / 'empack.lock').write_text(json.dumps(lock))
                with self.assertRaisesRegex(ValueError, 'unsafe locked'):
                    resolve_sources(root, recipe)
            file['placements'][0]['destination'] = 'mods/provider.jar'
            lock['dependencies']['provider']['files'].append(copy.deepcopy(file))
            (root / 'empack.lock').write_text(json.dumps(lock))
            with self.assertRaisesRegex(ValueError, 'one locked input slot'):
                resolve_sources(root, recipe)

    def test_build_only_donor_keeps_its_explicit_acquisition(self):
        recipe = {'sources': {'donor': {'selection': 'build-only', 'path': 'donor.zip',
                                       'url': 'https://example.com/donor.zip', 'sha512': 'c' * 128}}}
        self.assertEqual(resolve_sources(Path('/unused'), recipe), recipe)


if __name__ == '__main__':
    unittest.main()
