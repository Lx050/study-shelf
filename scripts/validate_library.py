#!/usr/bin/env python3
"""Validate generated Study Shelf pages and their local/external link contracts."""
from __future__ import annotations

import json
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'data/library-manifest.json').read_text())


class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.resources = 0
        self.checks = 0
        self.has_main = False
        self.has_title = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.append(values['id'])
        if tag == 'main':
            self.has_main = True
        if tag == 'title':
            self.has_title = True
        if tag in {'a', 'link'} and values.get('href'):
            self.links.append(values['href'])
        if tag == 'script' and values.get('src'):
            self.links.append(values['src'])
        if tag == 'img' and values.get('src'):
            self.links.append(values['src'])
        if 'data-resource' in values:
            self.resources += 1
        if 'data-check' in values:
            self.checks += 1


def inspect(path: Path) -> Inspector:
    parser = Inspector()
    parser.feed(path.read_text())
    return parser


def main() -> int:
    cli = argparse.ArgumentParser()
    cli.add_argument('--require-study', action='store_true')
    args = cli.parse_args()
    errors = []
    pages = {}
    for course in MANIFEST['courses']:
        slug = course['slug']
        base = ROOT / 'courses' / slug
        study_path = base / 'study.json'
        if args.require_study and not study_path.is_file():
            errors.append(f'{slug}: missing study.json')
        if study_path.is_file():
            from validate_study import validate
            errors.extend(validate(slug))
            study = json.loads(study_path.read_text())
        else:
            study = None
        for name in ('index.html', 'guide.html', 'practice.html'):
            path = base / name
            if not path.is_file():
                errors.append(f'missing: {path.relative_to(ROOT)}')
                continue
            pages[path.resolve()] = inspect(path)
        guide = pages.get((base / 'guide.html').resolve())
        practice = pages.get((base / 'practice.html').resolve())
        if guide and guide.resources != course['files']:
            errors.append(f'{slug}: resource count {guide.resources} != {course["files"]}')
        if practice and practice.checks < 3:
            errors.append(f'{slug}: only {practice.checks} practice checks')
        if study and practice and practice.checks != len(study['questions']):
            errors.append(f'{slug}: rendered question count {practice.checks} != {len(study["questions"])}')
    sources = ROOT / 'library-sources.html'
    pages[sources.resolve()] = inspect(sources)
    home = ROOT / 'index.html'
    pages[home.resolve()] = inspect(home)
    expected_home_stats = f'{MANIFEST["total_courses"]} 门学科 · {MANIFEST["generated_resource_links"]:,} 份 NWU.icu 原资料'
    if expected_home_stats not in home.read_text():
        errors.append(f'index.html: stale course/resource totals; expected {expected_home_stats}')

    for path, parser in pages.items():
        relative = path.relative_to(ROOT.resolve())
        if not parser.has_title or (path.name != 'index.html' and not parser.has_main):
            errors.append(f'{relative}: missing main/title')
        duplicates = {value for value in parser.ids if parser.ids.count(value) > 1}
        if duplicates:
            errors.append(f'{relative}: duplicate ids {sorted(duplicates)}')
        for link in parser.links:
            if link.startswith(('http://', 'https://', 'mailto:', 'javascript:', 'data:')):
                continue
            parsed = urlsplit(link)
            if not parsed.path:
                if parsed.fragment and parsed.fragment not in parser.ids:
                    errors.append(f'{relative}: missing local anchor #{parsed.fragment}')
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            if not target.exists():
                errors.append(f'{relative}: broken local link {link}')
                continue
            if parsed.fragment and target.suffix == '.html' and target in pages:
                target_ids = pages[target].ids
                if parsed.fragment not in target_ids:
                    errors.append(f'{relative}: missing target anchor {link}')
    for path in (ROOT / 'courses').glob('*/guide.html'):
        if path.resolve() not in pages:
            continue
        text = path.read_text()
        if '/home/' in text or '/tmp/' in text:
            errors.append(f'{path.relative_to(ROOT)}: leaked local path')
        if 'https://nwu.icu/disk' not in text:
            errors.append(f'{path.relative_to(ROOT)}: no NWU.icu source links')
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'OK: {MANIFEST["generated_courses"]} generated courses, {len(pages)} HTML pages, {MANIFEST["generated_resource_links"]} unique resource links')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
