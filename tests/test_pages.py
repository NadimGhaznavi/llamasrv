"""Check the published guide paths and reproducibility of the site artwork."""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'pages'
SITE_URL = re.compile(r"{{\s*'(/[^']*)'\s*\|\s*relative_url\s*}}(?:#([\w-]+))?")


class PagesTests(unittest.TestCase):
    def test_guide_navigation_and_assets(self):
        guides = {f'/pages/{path.stem}/': path for path in PAGES.glob('*.md')}
        pages = {'/': ROOT / 'index.md', '/CHANGELOG/': ROOT / 'CHANGELOG.md', **guides}
        keys = set()
        for url, page in pages.items():
            with self.subTest(page=page.name):
                _, header, body = page.read_text().split('---\n', 2)
                key = re.search(r'^translation_key: (\S+)$', header, re.M).group(1)
                self.assertNotIn(key, keys)
                keys.add(key)
                self.assertNotRegex(body, r'(?m)^# ')
                self.assertNotIn('site.baseurl', body)
                links = SITE_URL.findall(body)
                targets = {path for path, _ in links}
                if url == '/':
                    self.assertFalse(guides.keys() - targets)
                if url in guides:
                    self.assertIn('/', targets)
                for path, section in links:
                    if path.startswith('/pages/images/'):
                        self.assertTrue((ROOT / path.lstrip('/')).is_file(), path)
                        continue
                    self.assertIn(path, pages)
                    if section:
                        headings = re.findall(r'^## (.+)$', pages[path].read_text(), re.M)
                        self.assertIn(section, [h.lower().replace('.', '').replace(' ', '-')
                                                for h in headings])

    def test_published_architecture_matches_editable_source(self):
        with TemporaryDirectory() as directory:
            result = Path(directory) / 'architecture.en.svg'
            subprocess.run([
                sys.executable, '.agents/skills/bmforge-graphics/scripts/compose.py',
                'diagrams/architecture.en.svg', '--project', 'LlamaSrv',
                '--logo', 'pages/images/llamasrv-logo.png', '--output', str(result),
            ], cwd=ROOT, check=True)
            self.assertTrue(result.read_bytes() == (PAGES / 'images' / result.name).read_bytes(),
                            'Recompose the reviewed diagram after changing the foreground or logo.')
