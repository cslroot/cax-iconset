#!/usr/bin/env python3
"""Build publishing order: a failed build leaves the generated files alone."""
import importlib.util
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def load_build():
    spec = importlib.util.spec_from_file_location('cax_iconset_build', ROOT / 'scripts' / 'build.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BuildPublishingTests(unittest.TestCase):
    def test_invalid_later_record_writes_nothing(self):
        # Issue #4: every record is validated before any SVG, manifest or
        # catalog file is written or removed, so a failing build keeps the
        # published files consistent with each other.
        build = load_build()
        first_domain = next(iter(build.CORE))
        renamed = dict(build.CORE[first_domain][0], name='Renamed before a later failure')
        broken = dict(build.COVERAGE['CAD'][-1], id='broken-late-record')
        del broken['description']
        core = dict(build.CORE, **{first_domain: [renamed] + build.CORE[first_domain][1:]})
        coverage = dict(build.COVERAGE, CAD=build.COVERAGE['CAD'] + [broken])
        with mock.patch.object(build, 'CORE', core), mock.patch.object(build, 'COVERAGE', coverage), \
                mock.patch.object(Path, 'write_text', autospec=True) as write_text, \
                mock.patch.object(Path, 'unlink', autospec=True) as unlink, \
                mock.patch.object(Path, 'mkdir', autospec=True) as mkdir, \
                mock.patch('builtins.print'):
            with self.assertRaisesRegex(ValueError, 'CAD/broken-late-record missing description'):
                build.build()
        self.assertEqual(write_text.call_args_list, [])
        self.assertEqual(unlink.call_args_list, [])
        self.assertEqual(mkdir.call_args_list, [])

    def test_valid_build_writes_every_svg_before_manifest_and_catalog(self):
        build = load_build()
        with mock.patch.object(Path, 'write_text', autospec=True) as write_text, \
                mock.patch.object(Path, 'unlink', autospec=True), \
                mock.patch.object(Path, 'mkdir', autospec=True), \
                mock.patch('builtins.print'):
            build.build()
        written = [call.args[0].relative_to(ROOT).as_posix() for call in write_text.call_args_list]
        self.assertEqual(written[-2:], ['manifest.json', 'catalog.js'])
        self.assertTrue(all(path.startswith(('icons/', 'icons-dark/')) for path in written[:-2]))
        self.assertEqual(len(written[:-2]), len(set(written[:-2])))


if __name__ == '__main__':
    unittest.main()
