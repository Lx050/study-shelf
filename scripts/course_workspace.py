#!/usr/bin/env python3
"""Add only requested courses to a pattern-based sparse checkout. Never push or remove files."""
import argparse
import json
import subprocess
from pathlib import Path

from shelf_index import IDENTIFIER, load_catalog

ROOT = Path(__file__).resolve().parents[1]


def git(*args, **kwargs):
    return subprocess.run(['git', *args], cwd=ROOT, text=True, check=True, **kwargs)


def add(patterns):
    present = git('sparse-checkout', 'list', capture_output=True).stdout.splitlines()
    missing = sorted(patterns.difference(present))
    if missing:
        git('sparse-checkout', 'add', '--stdin', input='\n'.join(missing) + '\n')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('slug', nargs='+')
    cli.add_argument('--media', action='store_true', help='Include large subdirectories such as slides')
    args = cli.parse_args()
    if any(not IDENTIFIER.fullmatch(s) for s in args.slug):
        cli.error('Invalid slug')
    for setting, expected in [('core.sparseCheckout', 'true'), ('core.sparseCheckoutCone', 'false')]:
        value = subprocess.run(['git', 'config', '--bool', '--get', setting], cwd=ROOT,
                               text=True, capture_output=True).stdout.strip()
        if value != expected:
            cli.error('Use a dedicated non-cone sparse clone as described in README.md')
    add({'/catalog.js', '/index.html', '/library-sources.html', '/scripts/', '/assets/*.css', '/assets/*.js', '/assets/*.svg',
         '/data/manual/', '/data/course-flow.json', '/data/subjects.json', '/data/library-manifest.json', '/data/nwu-sitemap.xml'})
    catalog = load_catalog()
    cards = {c['id']: c for c in catalog['courses']}
    groups = json.loads((ROOT / 'data/subjects.json').read_text(encoding='utf-8'))['groups']
    patterns = set()
    for slug in args.slug:
        if slug not in cards and not any(slug in members for _, members in groups.values()):
            cli.error(f'Unknown {slug}. Register a new slug in data/subjects.json first.')
        keys = [k for k, (_, members) in groups.items() if slug in members]
        if slug in cards:
            keys.append(cards[slug]['groups'][0])
        for key in keys:
            if not IDENTIFIER.fullmatch(key):
                cli.error('Invalid subject id')
            patterns.add(f'/assets/search/{key}.js')
        patterns.add(f'/data/course-materials/{slug}.json')
        if args.media:
            patterns.add(f'/courses/{slug}/')
        else:
            patterns.update({f'/courses/{slug}/*.html', f'/courses/{slug}/study.json', f'/courses/{slug}/cover.*'})
    add(patterns)
    print('Added:', ', '.join(args.slug))
    print('Check: python3 scripts/build_library.py ' + ' '.join('--slug ' + s for s in args.slug) + ' --dry-run')


if __name__ == '__main__':
    main()
