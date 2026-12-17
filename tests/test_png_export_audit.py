#!/usr/bin/env python3
"""PNG export audit: the optional preview keeps only the images it draws."""
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]

try:
    import numpy  # noqa: F401
    from PIL import Image
except ImportError:  # The audit itself needs Pillow and NumPy.
    Image = None


def load_audit():
    spec = importlib.util.spec_from_file_location('cax_iconset_png_audit', ROOT / 'scripts' / 'png_export_audit.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#000"><path d="M8 8H24"/></svg>'


def fake_png(size):
    # Transparent margin with a painted block, identical in both themes.
    image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    image.paste((40, 60, 80, 255), (size // 4, size // 4, size * 3 // 4, size * 3 // 4))
    return image


@unittest.skipIf(Image is None, 'Pillow and NumPy are required by png_export_audit.py')
class PreviewRetentionTests(unittest.TestCase):
    def test_preview_keeps_only_its_own_icons(self):
        # Issue #5: the audit decodes every PNG, but only the preview's
        # icons at the preview size may be copied and kept until the end.
        audit = load_audit()
        ids = list(audit.PREVIEW_IDS) + ['extra-icon-a', 'extra-icon-b']
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            icons = []
            for icon_id in ids:
                variants = {}
                for theme in audit.THEMES:
                    rel = f'{theme}/{icon_id}.svg'
                    (root / theme).mkdir(exist_ok=True)
                    (root / rel).write_bytes(SVG)
                    variants[theme] = {'file': rel, 'sha256': hashlib.sha256(SVG).hexdigest()}
                icons.append({'id': icon_id, 'variants': variants})
            (root / 'manifest.json').write_text(json.dumps({'icons': icons}), encoding='utf-8')

            def batch_render(entries, directory):
                for entry in entries:
                    for size in audit.SIZES:
                        fake_png(size).save(audit.output_path(directory, entry, size))

            kept = {}

            def preview(images, target):
                kept.update(images)

            version = mock.Mock(stdout='Inkscape test double')
            argv = ['png_export_audit.py', '--output', str(root / 'report.json'),
                    '--preview', str(root / 'preview.png')]
            with mock.patch.object(audit, 'ROOT', root), \
                    mock.patch.object(audit.shutil, 'which', return_value='/usr/bin/inkscape'), \
                    mock.patch.object(audit.subprocess, 'run', return_value=version), \
                    mock.patch.object(audit, 'batch_render', side_effect=batch_render), \
                    mock.patch.object(audit, 'render', side_effect=lambda source, target, size: fake_png(size)), \
                    mock.patch.object(audit, 'preview', side_effect=preview), \
                    mock.patch.object(sys, 'argv', argv), mock.patch('builtins.print'):
                self.assertEqual(audit.main(), 0)
            report = json.loads((root / 'report.json').read_text(encoding='utf-8'))

        self.assertEqual(report['pngCases'], len(ids) * len(audit.THEMES) * len(audit.SIZES))
        expected = {(icon_id, theme) for icon_id in audit.PREVIEW_IDS for theme in audit.THEMES}
        self.assertEqual(set(kept), expected)
        for image in kept.values():
            self.assertEqual(image.size, (audit.PREVIEW_SIZE, audit.PREVIEW_SIZE))


if __name__ == '__main__':
    unittest.main()
