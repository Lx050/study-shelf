"""Regression checks in a temporary one-course checkout, with no originals or network."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class IncrementalBuild(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        for item in ('index.html', 'catalog.js', 'library-sources.html', 'scripts', 'data/manual',
                     'data/nwu-sitemap.xml', 'data/subjects.json', 'data/library-manifest.json', 'data/course-flow.json',
                     'data/course-materials/management.json', 'data/public-learning-sources.json', 'courses/management',
                     'assets/course-chrome.js', 'assets/search/business.js', 'assets/library.js', 'assets/library.css',
                     'assets/shelf.js', 'assets/shelf.css', 'assets/course-flow.js', 'assets/course-flow.css',
                     'assets/course-illustrated.css', 'assets/course-mature.css', 'assets/course-art.js', 'assets/favicon.svg'):
            src, dst = ROOT / item, self.work / item
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__'))
            else:
                shutil.copyfile(src, dst)
        self.study = self.work / 'courses/management/study.json'

    def call(self, *args, script='build_library', ok=True):
        result = subprocess.run([sys.executable, f'scripts/{script}.py', *args], cwd=self.work,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout

    def modify(self, field):
        value = json.loads(self.study.read_text(encoding='utf-8'))
        value['modules'][0]['points'][0][field] += '。增量测试'
        self.study.write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')

    def test_only_required_outputs(self):
        self.call('--slug', 'management', '--check')
        self.modify('detail')
        before = (self.work / 'courses/management/guide.html').read_bytes()
        dry = self.call('--slug', 'management', '--dry-run')
        self.assertEqual((self.work / 'courses/management/guide.html').read_bytes(), before)
        # Practice renders the same knowledge point in its in-place help panel.
        self.assertEqual(set(dry.splitlines()[:-1]), {'courses/management/guide.html', 'courses/management/practice.html'})
        self.call('--slug', 'management', '--check', ok=False)
        self.assertEqual(dry, self.call('--slug', 'management'))
        self.modify('title')
        changes = self.call('--slug', 'management').splitlines()[:-1]
        self.assertEqual(set(changes), {'courses/management/guide.html', 'courses/management/practice.html', 'assets/search/business.js', 'catalog.js', 'index.html'})
        version = hashlib.sha256((self.work / 'catalog.js').read_bytes()).hexdigest()[:16]
        self.assertIn(f'src="catalog.js?v={version}"', (self.work / 'index.html').read_text())
        self.call('--slug', 'management', '--check')
        self.call('--slug', 'management', '--public-only', script='validate_library')

    def test_no_silent_downgrades(self):
        self.call('--check', ok=False)
        self.call('--slug', 'unknown', ok=False)
        self.study.unlink()
        self.call('--slug', 'management', ok=False)
        self.assertEqual((self.work / 'catalog.js').read_bytes(), (ROOT / 'catalog.js').read_bytes())
        self.assertEqual((self.work / 'courses/management/guide.html').read_bytes(),
                         (ROOT / 'courses/management/guide.html').read_bytes())

    def test_add_course_and_check_sprint(self):
        config = self.work / 'data/subjects.json'
        groups = json.loads(config.read_text(encoding='utf-8'))
        groups['groups']['business'][1].append('test-course')
        config.write_text(json.dumps(groups, ensure_ascii=False), encoding='utf-8')
        folder = self.work / 'courses/test-course'
        folder.mkdir()
        data = dict(title='测试课', overview='guide.html', sprint='guide.html#fast')
        (self.work / 'data/manual/test-course.json').write_text(json.dumps(data), encoding='utf-8')
        page = folder / 'guide.html'
        page.write_text('<main id="fast">30 分钟</main>', encoding='utf-8')
        self.call('--slug', 'test-course')
        self.call('--slug', 'test-course', '--check')
        self.call('--slug', 'test-course', '--public-only', script='validate_library')
        page.write_text('<main>missing</main>', encoding='utf-8')
        self.call('--slug', 'test-course', '--public-only', script='validate_library', ok=False)


if __name__ == '__main__':
    unittest.main()
