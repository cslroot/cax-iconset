#!/usr/bin/env python3
"""Doc generators: they write documentation and do not read baselines.

The baseline JSON files are compared against the catalog by tests, not by
the scripts that write the matching documentation.
"""
import runpy
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
BASELINES = {'published693_baseline.json', 'gui_expansion_baseline.json'}
# The tests that actually compare each baseline with the current catalog.
CHECKED_BY = {
    'binding_docs.py': ('test_bindings.py', 'test_published_693_records_and_svg_bytes_unchanged'),
    'coverage_docs.py': ('test_catalog.py', 'test_systematic_coverage_set_and_delivered449_preservation'),
}


class DocGeneratorInputTests(unittest.TestCase):
    def run_generator(self, name):
        read = []
        original = Path.read_text

        def read_text(path, *args, **kwargs):
            read.append(Path(path).name)
            return original(path, *args, **kwargs)

        with mock.patch.object(Path, 'read_text', autospec=True, side_effect=read_text), \
                mock.patch.object(Path, 'write_text', autospec=True) as write_text, \
                mock.patch('builtins.print'):
            runpy.run_path(str(ROOT / 'scripts' / name), run_name='__main__')
        return read, [Path(call.args[0]).name for call in write_text.call_args_list]

    def test_generators_read_no_baseline(self):
        # Issue #7: loading a baseline the script never compares makes the
        # generated "unchanged" statement look checked by this script.
        for name, (test_file, test_name) in CHECKED_BY.items():
            with self.subTest(name):
                read, written = self.run_generator(name)
                self.assertTrue(written)
                self.assertFalse(BASELINES & set(read), read)
                self.assertIn(f'def {test_name}(', (ROOT / 'tests' / test_file).read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
