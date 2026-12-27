"""The cache key follows the exact navigation bytes, including on partial course rebuilds."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from course_chrome import apply, asset_url, inject


class NavigationAsset(unittest.TestCase):
    def test_version_and_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / 'assets/course-chrome.js'
            script.parent.mkdir()
            script.write_bytes(b'first release')
            course = root / 'courses/test'
            course.mkdir(parents=True)
            page = course / 'guide.html'
            page.write_bytes(b'<head><script defer src="../../assets/course-chrome.js?v=1"></script></head>\r\n')
            redirect = course / 'old.html'
            redirect.write_text('<head><meta http-equiv="refresh" content="0;url=guide.html"></head>')
            (root / 'catalog.js').write_text('const catalog=' + json.dumps({'courses':[{'id':'test','kind':'course'}]}) + ';')
            original = page.read_bytes()
            old_redirect = redirect.read_bytes()
            changes, rows = apply(root, check=True)
            self.assertEqual(changes, ['courses/test/guide.html'])
            self.assertEqual(rows, {'test':['guide.html']})
            self.assertEqual(page.read_bytes(), original)
            apply(root)
            self.assertEqual(page.read_bytes(), original.replace(b'?v=1', b'?v=' + hashlib.sha256(b'first release').hexdigest()[:16].encode()))
            self.assertEqual(apply(root, check=True)[0], [])
            script.write_bytes(b'next release')
            self.assertEqual(apply(root, check=True)[0], changes)
            apply(root)
            self.assertEqual(page.read_text().count(asset_url(root)), 1)
            self.assertEqual(redirect.read_bytes(), old_redirect)
            self.assertEqual(inject('electrodynamics','<head></head>', True, url=asset_url(root)), '<head></head>')


if __name__ == '__main__':
    unittest.main()
