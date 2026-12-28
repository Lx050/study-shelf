#!/usr/bin/env python3
"""Validate generated Study Shelf pages and their local/external link contracts."""
from __future__ import annotations

import json
import argparse
from collections import Counter

from shelf_index import load_catalog, read_shard, local_route, digest, SEARCH, IDENTIFIER
from html import escape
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
        self.resource_names = []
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
            self.resource_names.append(values["data-resource"].strip())
        if 'data-check' in values:
            self.checks += 1


def inspect(path: Path) -> Inspector:
    parser = Inspector()
    parser.feed(path.read_text())
    return parser


def contains_local_path(text: str, reviewed_hrefs: tuple[str, ...]) -> bool:
    """Only exempt exact reviewed public link attributes, never visible prose or local hrefs."""
    if '/home/' not in text and '/tmp/' not in text:
        return False
    for href in reviewed_hrefs:
        text = text.replace('href="' + escape(href, quote=True) + '"', 'href="reviewed-public-link"')
    return '/home/' in text or '/tmp/' in text


def main() -> int:
    cli = argparse.ArgumentParser()
    cli.add_argument('--require-study', action='store_true')
    cli.add_argument('--slug', action='append', help='Validate just this course. Repeat for several.')
    cli.add_argument('--public-only', action='store_true', help='Check published content without private originals')
    args = cli.parse_args()
    selected = set(args.slug or [])
    catalog = load_catalog()
    cards = {c['id']: c for c in catalog['courses']}
    expected = {c['slug'] for c in MANIFEST['courses']} | set(MANIFEST['manual_courses'])
    if selected - expected:
        cli.error(f'Unknown courses: {sorted(selected - expected)}')
    if set(cards) != expected or len(cards) != len(catalog['courses']) or len(cards) != MANIFEST['total_courses']:
        cli.error('Catalog and manifest course ids or totals disagree')
    if catalog['resources'] != MANIFEST['generated_resource_links'] or sum(c['count'] for c in cards.values()) != MANIFEST['resource_entries']:
        cli.error('Catalog resource totals are stale')
    if not selected:
        selected = expected
    errors = []
    pages = {}
    for course in MANIFEST['courses']:
        slug = course['slug']
        if slug not in selected:
            continue
        base = ROOT / 'courses' / slug
        study_path = base / 'study.json'
        if (args.require_study or slug in MANIFEST['study_courses']) and not study_path.is_file():
            errors.append(f'{slug}: missing study.json')
        if study_path.is_file():
            from validate_study import validate
            errors.extend(validate(slug, check_files=not args.public_only))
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
    if not {'query','courses','card','sort','subject','kind'} <= set(pages[home.resolve()].ids):
        errors.append('index.html: missing shelf controls')
    details = {}
    for key, version in catalog['versions'].items():
        if not IDENTIFIER.fullmatch(key):
            cli.error(f'Invalid shard id: {key}')
        members = {c['id'] for c in cards.values() if c['groups'][0] == key}
        if args.slug and not members.intersection(selected):
            continue
        path = SEARCH / f'{key}.js'
        if not path.is_file() or digest(path.read_text(encoding='utf-8')) != version:
            errors.append(f'{key}: missing or stale search index')
            continue
        shard = read_shard(key)
        if members != set(shard):
            errors.append(f'{key}: search shard membership does not match catalog')
        details.update(shard)
    for slug in sorted(selected):
        c = cards[slug]
        root = ROOT / 'courses' / slug
        if not c['groups'] or set(c['groups']) - set(catalog['subjects']):
            errors.append(f'{slug}: missing subject')
        if c.get('cover') and not (root / c['cover']).is_file():
            errors.append(f'{slug}: missing cover')
        if c['overview'] == c['sprint']:
            errors.append(f'{slug}: identical overview and sprint')
        if slug not in details:
            errors.append(f'{slug}: missing search data')
            continue
        files = details[slug]['files']
        if len(files) != c['count']:
            errors.append(f'{slug}: wrong indexed file count')
        manual = slug in MANIFEST['manual_courses']
        if not manual:
            guide = pages.get((root / 'guide.html').resolve())
            if guide and Counter(f'{name} {folder}'.strip() for name, folder in files) != Counter(guide.resource_names):
                errors.append(f'{slug}: search data does not match course file list')
            expected_hash = 'rush' if slug in MANIFEST['study_courses'] else 'sprint'
            if urlsplit(c['sprint']).fragment != expected_hash:
                errors.append(f'{slug}: incorrect sprint route')
        targets = [c['overview'], c['sprint']]
        if not manual:
            targets.extend(t[1] for t in details[slug]['topics'] if isinstance(t, list))
        for route in set(targets):
            parsed = urlsplit(local_route(route, route == c['sprint']))
            target = (root / parsed.path).resolve()
            if not target.is_file():
                errors.append(f'{slug}: missing target {route}')
            elif parsed.fragment:
                if manual:
                    # A hand-written app may use a hash router instead of static IDs.
                    text = target.read_text(encoding='utf-8')
                    if not any(token in text for token in ('id="' + parsed.fragment + '"', '#' + parsed.fragment,
                                                             "'" + parsed.fragment + "'", '"' + parsed.fragment + '"')):
                        errors.append(f'{slug}: unknown hand-written route {route}')
                else:
                    # Some generated courses have separate hand-written practice entry pages.
                    target_page = pages.get(target) or inspect(target)
                    if parsed.fragment not in target_page.ids:
                        errors.append(f'{slug}: missing search or sprint anchor {route}')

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
            if args.slug and path in (home, sources) and target.is_relative_to(ROOT / 'courses'):
                # Sparse checkouts deliberately omit other course directories.
                if target.relative_to(ROOT / 'courses').parts[0] in expected - selected:
                    continue
            if not target.exists():
                errors.append(f'{relative}: broken local link {link}')
                continue
            if parsed.fragment and target.suffix == '.html' and target in pages:
                target_ids = pages[target].ids
                if parsed.fragment not in target_ids:
                    errors.append(f'{relative}: missing target anchor {link}')
    from public_learning import ledger as public_ledger
    reviewed_hrefs = tuple(row['url'] for row in public_ledger()[0]['sources']
                           if '/home/' in row['url'] or '/tmp/' in row['url'])
    for path in (ROOT / 'courses').glob('*/guide.html'):
        if path.resolve() not in pages:
            continue
        text = path.read_text()
        if contains_local_path(text, reviewed_hrefs):
            errors.append(f'{path.relative_to(ROOT)}: leaked local path')
        if 'https://nwu.icu/disk' not in text:
            errors.append(f'{path.relative_to(ROOT)}: no NWU.icu source links')
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'OK: {len(selected)} courses, {len(selected)*2} main routes, '
          f'{sum(cards[s]["count"] for s in selected)} indexed files, {len(pages)} parsed HTML pages')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
