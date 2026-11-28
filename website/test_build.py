"""Offline smoke tests of discovery, not a gate on the research."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from build import project


class ProjectionTest(unittest.TestCase):
    def test_discovery_and_collisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(['git', 'init', '-q', tmp], check=True)
            files = {
                'README.md': '# Original\n',
                'lines/README.md': '# Lines\n',
                'lines/the-companion.md': '---\ntitle: A title: with a colon\nstatus: open\n---\n[Readme](../README.md#thing)\n',
                'lines/the-companion/notes.md': '# Notes\n',
                'new/branch/fresh.md': '# New work\n',
                'new/branch/img.svg': '<svg/>',
                'new/branch/README.md': '# Other readme\n',
                'new/branch/index.md': '# Other index\n[Readme](README.md)\n',
                'blog/2026-11-28-test.md': '---\ntitle: A test\n---\n# A test\n',
                'website/pages/observatory/index.md': '# Observatory\n',
                'observatory/README.md': '# Protocol\n',
                'docs/index.html': '<html>live</html>',
                'holds/private': 'abc',
                'holds/README.md': '# Holds\n',
                'flux/run.json': '{}',
                'observatory/runs/live.json': '{}',
                '.hidden/x.md': 'no',
                'tools/a.py': 'print(1)',
                'texts/automate-asocial/index.md': '%series_toc%\n',
            }
            for name, body in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding='utf-8')
            subprocess.run(['git', '-C', tmp, 'add', '.'], check=True)
            (root / 'untracked.md').write_text('not public')
            target = project(root)
            for name in ('new/branch/fresh.md', 'new/branch/img.svg', 'new/branch/index.md', 'new/index.md',
                         'lines/the-companion.md', 'lines/the-companion/index.md', 'observatory/README-source.md',
                         'observatory/index.md', 'tools/a.py', 'holds/README.md'):
                self.assertTrue((target / name).exists(), name)
            self.assertIn('new/index.md', (target / 'index.md').read_text())
            self.assertEqual((target / 'observatory/live.html').read_text(), '<html>live</html>')
            self.assertIn('../project.md#thing', (target / 'lines/the-companion.md').read_text())
            self.assertIn('title: "A title: with a colon"', (target / 'lines/the-companion.md').read_text())
            self.assertIn('README-source.md', (target / 'new/branch/index.md').read_text())
            self.assertIn('A test', (target / 'blog/index.md').read_text())
            self.assertIn('translation.md', (target / 'texts/automate-asocial/index.md').read_text())
            for name in ('holds/private', 'flux/run.json', 'observatory/runs/live.json', '.hidden', 'untracked.md'):
                self.assertFalse((target / name).exists(), name)
            for name, body in files.items():
                self.assertEqual((root / name).read_text(), body)
            (target / 'stale.md').write_text('old')
            project(root)
            self.assertFalse((target / 'stale.md').exists())


if __name__ == '__main__':
    unittest.main()
