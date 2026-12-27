"""Compact public metadata and lazy, per-subject search indexes. No HTML scraping."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'catalog.js'
SEARCH = ROOT / 'assets' / 'search'
PREFIX = 'window.shelfCatalog = '
IDENTIFIER = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
KINDS = ('course', 'outline', 'framework', 'reading')


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def read_js(path, prefix):
    text = path.read_text(encoding='utf-8')
    if not text.startswith(prefix) or not text.endswith(';\n'):
        raise ValueError(f'{path}: rebuild the full index before a partial update')
    return json.loads(text[len(prefix):-2])


def load_catalog():
    return read_js(CATALOG, PREFIX)


def shard_prefix(key):
    return f'window.shelfSearch["{key}"] = '


def read_shard(key):
    return read_js(SEARCH / f'{key}.js', shard_prefix(key))


def local_route(value, fragment=False):
    parsed = urlsplit(value)
    if not re.fullmatch(r'[a-zA-Z0-9_-]+\.html', parsed.path) or parsed.scheme or parsed.netloc:
        raise ValueError(f'Expected a relative course page, got {value!r}')
    if fragment and not parsed.fragment:
        raise ValueError(f'Missing sprint anchor in {value!r}')
    return value


def manual_record(slug, data):
    # Hand-written pages own their routing, including custom hash routers.
    card = dict(id=slug, title=data['title'], kind=data.get('kind', 'course'), count=0,
                overview=local_route(data['overview']), sprint=local_route(data['sprint'], True))
    if 'cover' in data:
        if not re.fullmatch(r'[a-zA-Z0-9_-]+\.(?:webp|svg|png|jpg)', data['cover']):
            raise ValueError(f'{slug}: invalid cover filename')
        card['cover'] = data['cover']
    topics = list(data.get('keywords', []))
    for label, route in data.get('shortcuts', []):
        topics.append([label, local_route(route)])
    return card, data.get('aliases', []), {'topics': topics, 'files': []}


def generated_record(c, relative_folder):
    study = c.get('study')
    kind = 'course' if study else 'outline' if c['deep_notes'] else 'framework' if c['topics'] else 'reading'
    card = dict(id=c['slug'], title=c['title'], kind=kind, count=len(c['files']),
                overview='guide.html', sprint='guide.html#rush' if study else 'guide.html#sprint')
    aliases = [c['short'], c['category'], re.sub(r'【\d+】', '', c['college'])]
    topics = list(c['topics'])
    if study:
        for module in study['modules']:
            destination = 'guide.html#' + module['id']
            topics.append([module['title'], destination])
            topics.extend([point['title'], destination] for point in module['points'])
        topics.extend([g['term'], 'guide.html#glossary'] for g in study['glossary'])
        topics.extend([f['name'], 'guide.html#formulas'] for f in study.get('formulas', []))
    else:
        topics.extend([n['title'], f'guide.html#note-{i}'] for i, n in enumerate(c['deep_notes'], 1))
    from exam_portal import SLUGS, path_for, search_topics as exam_topics
    if c['slug'] in SLUGS:
        card.update(title=SLUGS[c['slug']], overview=path_for(c['slug'],'overview'), sprint=path_for(c['slug'],'rush'))
        topics.extend(exam_topics(c['slug']))
    if c['slug'] == 'computer-networks':
        from computer_networks_portal import OVERVIEW, SPRINT, search_topics
        card.update(overview=OVERVIEW, sprint=SPRINT)
        topics.extend(search_topics())
    if c['slug'] == 'human-computer-interaction' and study and study.get('source_mode') == 'primary-web-original':
        card.update(overview='index.html#overview')
    from course_flow import enabled, OVERVIEW, SPRINT
    if enabled(c['slug']):
        card.update(overview=OVERVIEW, sprint=SPRINT)
        topics.extend([['六类资料与补充登记','index.html#resources'], ['全部题目','practice.html'], ['错题复盘','practice.html?mode=review']])
    names={}
    if enabled(c['slug']):
        from course_flow import configurations, checked
        if configurations()[c['slug']].get('display_names'):
            _,records=checked(c)
            names={r['source_path']:r['name'] for r in records.values()}
    files = [[names.get(p,PurePosixPath(p).name), relative_folder(c, p)] for p in c['files']]
    return card, aliases, {'topics': topics, 'files': files}


def build_index(courses, manual, selected, manifest, relative_folder):
    config = json.loads((ROOT / 'data/subjects.json').read_text(encoding='utf-8'))
    groups = config['groups']
    labels = {key: item[0] for key, item in groups.items()}
    if not all(IDENTIFIER.fullmatch(key) for key in groups):
        raise ValueError('Use stable English identifiers for subject groups')
    ids = {c['slug'] for c in courses} | set(manual)
    if len(ids) != len(courses) + len(manual):
        raise ValueError('Duplicate course id')
    if not all(IDENTIFIER.fullmatch(slug) for slug in ids):
        raise ValueError('Invalid course id')
    memberships = {slug: [] for slug in ids}
    for key, (_, members) in groups.items():
        for slug in members:
            if slug not in ids or key in memberships[slug]:
                raise ValueError(f'{key}: unknown or duplicate course {slug}')
            memberships[slug].append(key)
    missing = sorted(slug for slug, keys in memberships.items() if not keys)
    if missing:
        raise ValueError(f'Assign a subject in data/subjects.json: {missing}')
    if (set(config['first']) | set(config['aliases'])) - ids:
        raise ValueError('Unknown course in data/subjects.json first/aliases')

    previous = load_catalog() if selected else {}
    cards = {c['id']: c for c in previous.get('courses', [])}
    if selected:
        if set(cards) - ids or (ids - set(cards)) - selected:
            raise ValueError('Catalog membership changed outside selection, check the checkout and --slug')
        if previous['subjects'] != labels:
            raise ValueError('Subject names changed. Rebuild the full catalog.')
        for slug, card in cards.items():
            if slug not in selected and card['groups'] != memberships[slug]:
                raise ValueError(f'Include --slug {slug} for this subject change')
    affected = set(groups) if not selected else {memberships[s][0] for s in selected}
    affected.update(cards[s]['groups'][0] for s in (selected or ()) if s in cards)
    shards = {key: read_shard(key) if selected and key in previous['versions'] else {} for key in affected}
    for slug in selected or ():
        if slug in cards:
            del shards[cards[slug]['groups'][0]][slug]

    def add(record):
        card, names, detail = record
        slug = card['id']
        if card['kind'] not in KINDS or not card['title'].strip() or card['overview'] == card['sprint']:
            raise ValueError(f'{slug}: invalid title, kind or routes')
        card['groups'] = memberships[slug]
        aliases = list(dict.fromkeys(config['aliases'].get(slug, []) + names))
        card['aliases'] = [a for a in aliases if a and a != card['title']]
        cards[slug] = card
        shards[card['groups'][0]][slug] = detail

    for slug, data in manual.items():
        if not selected or slug in selected:
            add(manual_record(slug, data))
    for course in courses:
        if not selected or course['slug'] in selected:
            add(generated_record(course, relative_folder))

    outputs = {}
    versions = previous.get('versions', {}).copy()
    for key, records in sorted(shards.items()):
        # One row per course so unrelated edits merge cleanly.
        body = ',\n'.join(compact(k) + ':' + compact(records[k]) for k in sorted(records))
        source = shard_prefix(key) + '{\n' + body + '\n};\n'
        outputs[SEARCH / f'{key}.js'] = source
        versions[key] = digest(source)
    meta = {'subjects': labels, 'first': config['first'], 'resources': manifest['generated_resource_links'],
            'versions': dict(sorted(versions.items()))}
    body = ',\n'.join(compact(cards[k]) for k in sorted(cards))
    outputs[CATALOG] = PREFIX + compact(meta)[:-1] + ',"courses":[\n' + body + '\n]};\n'
    # Shelf URLs and catalog.js stay stable. Version only its reference so a changed
    # index cannot be paired with a browser/CDN copy for a previous deployment.
    home = ROOT / 'index.html'
    home_text, count = re.subn(r'(src="catalog\.js\?v=)[a-zA-Z0-9_-]+(")',
                               lambda m: m[1] + digest(outputs[CATALOG]) + m[2],
                               home.read_text(encoding='utf-8'))
    if count != 1:
        raise ValueError('Expected one versioned catalog.js script reference in index.html')
    outputs[home] = home_text
    return outputs
