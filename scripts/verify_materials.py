#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b''):
            value.update(block)
    return value.hexdigest()


def main():
    parser = argparse.ArgumentParser(description='Verify original files, SHA-256 hashes and processed texts.')
    parser.add_argument('--study-only', action='store_true', help='verify only courses with a complete study.json')
    parser.add_argument('--slug', action='append', default=[], help='Verify selected courses only; repeat for more.')
    parser.add_argument('--report', type=Path, help='Write a separate verification JSON to this path.')
    args = parser.parse_args()
    if args.slug and not args.report:
        parser.error('--slug requires --report so a partial run cannot replace the full-site record')
    errors = []
    course_summaries = []
    catalog_only = []
    manifest = json.loads((ROOT / 'data/library-manifest.json').read_text())
    courses = manifest['courses']
    if args.slug:
        selected = set(args.slug)
        if selected - {c['slug'] for c in courses}:
            parser.error('unknown selected course')
        courses = [c for c in courses if c['slug'] in selected]
    if args.study_only:
        courses = [course for course in courses if (ROOT / 'courses' / course['slug'] / 'study.json').is_file()]
    for index, course in enumerate(courses, 1):
        slug = course['slug']
        ledger_path = ROOT / 'data/course-materials' / f'{slug}.json'
        if not ledger_path.is_file():
            errors.append(f'{slug}: ledger missing')
            continue
        ledger = json.loads(ledger_path.read_text())
        if ledger.get('mode') == 'catalog-only-with-separate-web-references':
            from primary_sources import use_web_reader, check_web_sources
            study = json.loads((ROOT / 'courses' / slug / 'study.json').read_text())
            if not use_web_reader(slug, study) or ledger.get('expected') != course['files']:
                errors.append(f'{slug}: inconsistent web study/catalog mode')
            errors.extend(check_web_sources(slug, study, ledger))
            catalog_only.append({'slug':slug, 'catalog_entries':len(ledger['records']),
                                 'originals_verified':0, 'primary_web_references':len(study['primary_sources'])})
            continue
        if not ledger.get('complete'):
            errors.append(f'{slug}: ledger incomplete {ledger.get("status_counts")}')
        if ledger.get('expected') != course['files'] or len(ledger.get('records', [])) != course['files']:
            errors.append(f'{slug}: expected resource count mismatch')
        raw_bytes = 0
        text_chars = 0
        for record in ledger.get('records', []):
            ident = record.get('id')
            raw = ROOT / record.get('local_file', '')
            text = ROOT / record.get('processed_text', '')
            if not raw.is_file():
                errors.append(f'{slug}/{ident}: raw file missing')
                continue
            size = raw.stat().st_size
            if size != record.get('size'):
                errors.append(f'{slug}/{ident}: size mismatch')
            actual = digest(raw)
            if actual != record.get('sha256'):
                errors.append(f'{slug}/{ident}: sha256 mismatch')
            raw_bytes += size
            if not text.is_file():
                errors.append(f'{slug}/{ident}: processed text missing')
            else:
                text_chars += len(text.read_text(errors='replace'))
        course_summaries.append({'slug': slug, 'files': len(ledger.get('records', [])), 'bytes': raw_bytes, 'text_chars': text_chars})
        print(f'[{index}/{len(courses)}] {slug}: {len(ledger.get("records", []))} files, {raw_bytes} bytes', flush=True)
    report = {
        'scope': 'selected-courses' if args.slug else ('study-only' if args.study_only else 'all-courses'),
        'courses': len(course_summaries), 'files': sum(c['files'] for c in course_summaries),
        'bytes': sum(c['bytes'] for c in course_summaries), 'text_chars': sum(c['text_chars'] for c in course_summaries),
        'sha256_verified': not errors, 'errors': errors, 'course_summaries': course_summaries,
    }
    if catalog_only:
        report['catalog_only_courses'] = catalog_only
        report['note'] = 'SHA-256 and file counts cover only course_summaries, NOT catalog-only courses or web references.'
    (args.report or (ROOT / 'data/material-verification.json')).write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k not in {'errors', 'course_summaries'}}, ensure_ascii=False, indent=2))
    if errors:
        print('\n'.join(errors))
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
