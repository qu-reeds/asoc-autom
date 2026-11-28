"""Offline smoke test for build-time discovery; no swarm or network."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from build import project


class ProjectionTest(unittest.TestCase):
    def test_discovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(['git', 'init', '-q', tmp], check=True)
            files = {
                'README.md': '# Original\n',
                'lines/README.md': '# Lines\n',
                'lines/the-companion.md': '---\ntitle: Companion\n---\n[Readme](../README.md#thing)\n',
                'new/branch/fresh.md': '# New work\n',
                'new/branch/img.svg': '<svg/>',
                'blog/2026-11-28-test.md': '---\ntitle: A test\n---\n# A test\n',
                'website/pages/observatory/index.md': '# Observatory\n',
                'docs/index.html': '<html>live</html>',
                'holds/private': 'abc',
                'flux/run.json': '{}',
                '.hidden/x.md': 'no',
                'tools/a.py': 'print(1)',
            }
            for name, body in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding='utf-8')
            subprocess.run(['git', '-C', tmp, 'add', '.'], check=True)
            target = project(root)
            self.assertTrue((target / 'new/branch/fresh.md').exists())
            self.assertTrue((target / 'new/branch/img.svg').exists())
            self.assertTrue((target / 'new/branch/index.md').exists())
            self.assertTrue((target / 'new/index.md').exists())
            self.assertIn('new/index.md', (target / 'index.md').read_text())
            self.assertEqual((target / 'observatory/live.html').read_text(), '<html>live</html>')
            self.assertIn('../project.md#thing', (target / 'lines/the-companion.md').read_text())
            self.assertIn('A test', (target / 'blog/index.md').read_text())
            self.assertFalse((target / 'holds').exists())
            self.assertFalse((target / 'flux/run.json').exists())
            self.assertFalse((target / '.hidden').exists())
            self.assertTrue((target / 'tools/a.py').exists())
            self.assertEqual((root / 'lines/the-companion.md').read_text(), files['lines/the-companion.md'])
            (target / 'stale.md').write_text('old')
            project(root)
            self.assertFalse((target / 'stale.md').exists())


if __name__ == '__main__':
    unittest.main()
