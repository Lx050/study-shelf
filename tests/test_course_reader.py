"""Regression tests for opt-in course reading routes. No network or private material."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from study_render import withheld_paths, review_label, citations, external_supplement, insert_legacy_anchors, legacy_anchors, plan_section, render_local_tools


class CourseReader(unittest.TestCase):
    def test_existing_course_stays_opted_out(self):
        self.assertEqual(('', ''), render_local_tools({}, Path('.')))
        self.assertEqual({}, legacy_anchors({'modules': []}))
        self.assertEqual('', external_supplement({}))
        self.assertEqual('<p>ok</p>', insert_legacy_anchors('<p>ok</p>', {}))

    def test_demo_is_local_and_escapes_labels(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)
            (p / 'lab.html').write_text('<title>Lab</title>')
            tool = {'href': 'lab.html', 'title': '<比对>', 'description': 'A & B'}
            button, section = render_local_tools({'local_tools': [tool]}, p)
            self.assertIn('href="#local-tools"', button)
            self.assertIn('href="lab.html"', section)
            self.assertIn('&lt;比对&gt;', section)
            self.assertIn('A &amp; B', section)
            for value in ['../other/lab.html', 'https://example.org/', 'x.js', 'missing.html',
                          'guide.html', 'lab.html#x', 'subdir/lab.html', 'a.txt']:
                with self.subTest(value=value), self.assertRaises(ValueError):
                    render_local_tools({'local_tools': [dict(tool, href=value)]}, p)
            with self.assertRaises(ValueError):
                render_local_tools({'local_tools': [tool, tool]}, p)

    def test_aliases_target_correct_section(self):
        course = dict(modules=[dict(id='m01')], legacy_anchors={'sprint':'rush','note-1':'m01'})
        aliases = legacy_anchors(course)
        page = insert_legacy_anchors('<section id="rush">计划</section><article id="m01">章节</article>', aliases)
        self.assertIn('<section id="rush"><span id="sprint"', page)
        self.assertIn('<article id="m01"><span id="note-1"', page)
        with self.assertRaises(ValueError):
            legacy_anchors(dict(course, legacy_anchors={'sprint':'missing'}))
        with self.assertRaises(ValueError):
            insert_legacy_anchors('<section id="rush">', aliases)

    def test_withheld_sources_have_no_public_link(self):
        records = {'abc': {'id':'abc','name':'资料','source_path':'/course/a'}}
        hidden = withheld_paths({'withheld_source_ids':['abc']}, records)
        self.assertEqual(hidden, {'/course/a':'abc'})
        self.assertNotIn('href', review_label(records['abc'], hidden))
        self.assertEqual(citations(['abc'], records), '')
        self.assertIn('#src-abc', citations(['abc'], records, 'guide.html'))
        for invalid in (['bad'], ['abc','abc'], 'abc'):
            with self.assertRaises(ValueError):
                withheld_paths({'withheld_source_ids':invalid}, records)
        for key in ('source_page', 'download_url'):
            with self.assertRaises(ValueError):
                withheld_paths({'withheld_source_ids':['abc']}, {'abc':dict(records['abc'], **{key:'https://example.test/private'})})

    def test_withheld_filename_is_neutral_in_all_generated_routes(self):
        import hashlib
        from build_library import apply_public_source_labels
        real, public = '/example/private-name.doc', '/example/学习笔记.doc'
        ident = hashlib.sha1(real.encode()).hexdigest()[:16]
        row = dict(id=ident, source_path=public, name='学习笔记.doc')
        course = dict(files=[real], study={'withheld_source_ids':[ident]})
        apply_public_source_labels(course, [row])
        self.assertEqual(course['files'], [public])
        for bad in (dict(row, source_page='https://example.org/x'), dict(row, source_path='/other/学习笔记.doc')):
            with self.assertRaises(ValueError):
                apply_public_source_labels(dict(course, files=[real]), [bad])

    def test_on_site_reading_without_originals(self):
        record={'a12345':dict(name='原件',source_page='https://source.example/doc')}
        self.assertIn('href="#src-a12345"',citations(record,record,''))
        self.assertIn('href="guide.html#src-a12345"',citations(record,record,'guide.html'))
        self.assertIn('href="https://source.example/doc"',citations(record,record))
        steps=[dict(title='先看这里',minutes=30,action='读并闭卷复述',module_ids=['m01'])]
        self.assertIn('href="#m01"',plan_section('30分钟','rush',steps,{'m01':'第一课'}))
        self.assertNotIn('href="#m01"',plan_section('30分钟','rush',steps))


if __name__ == '__main__':
    unittest.main()
