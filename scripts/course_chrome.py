"""Version the shared navigation on real course readers, excluding redirect/source pages."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = 'assets/course-chrome.js'
SRC = '../../' + SCRIPT
# This is the exact tag shape owned by this generator. Replace its URL in place.
TAG_RE = re.compile(r'(<script defer src=")' + re.escape(SRC) + r'(?:\?[^"]*)?("></script>)')
B10 = {'electrodynamics', 'solid-state-physics', 'embedded-systems', 'middle-eastern-religions', 'information-optics'}


def asset_url(root):
    version = hashlib.sha256((root / SCRIPT).read_bytes()).hexdigest()[:16]
    return f'{SRC}?v={version}'


def eligible(slug, src, known):
    return (slug not in B10 and (known or slug in {'dsp', 'sensors', 'xigai'})
            and '</head>' in src and not re.search(r"""http-equiv=["']refresh|location\.replace\(""", src[:1000], re.I))


def inject(slug, src, known, *, url=None):
    if not eligible(slug, src, known):
        return src
    url = url or asset_url(ROOT)
    replaced, count = TAG_RE.subn(lambda m: m[1] + url + m[2], src)
    if count > 1:
        raise ValueError(f'{slug}: duplicate course navigation scripts')
    if count:
        return replaced
    return src.replace('</head>', f'<script defer src="{url}"></script></head>', 1)


def apply(root, *, check=False):
    cat = json.loads((root / 'catalog.js').read_text(encoding='utf-8').split('=', 1)[1].rstrip(' ;\n'))
    url = asset_url(root)
    changes, listing = [], {}
    for c in cat['courses']:
        slug = c['id']
        if c['kind'] != 'course' or slug in B10:
            continue
        paths = []
        for f in sorted((root / 'courses' / slug).glob('*.html')):
            src = f.read_bytes().decode('utf-8')
            out = inject(slug, src, True, url=url)
            if out != src:
                changes.append(f.relative_to(root).as_posix())
                if not check:
                    f.write_bytes(out.encode('utf-8'))
            if TAG_RE.search(out):
                paths.append(f.name)
        if paths:
            listing[slug] = paths
    return changes, listing


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report stale reader script URLs without changing files')
    args = parser.parse_args()
    changes, rows = apply(ROOT, check=args.check)
    if args.check and changes:
        print('Stale course navigation:', *changes, sep='\n')
    print(f'{len(changes)} {"stale" if args.check else "updated"}; {len(rows)} courses, {sum(map(len,rows.values()))} reader pages')
    raise SystemExit(bool(args.check and changes))
