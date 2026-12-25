#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(Path(path).read_text())


def validate(slug, *, check_files=True):
    errors = []
    base = ROOT / 'courses' / slug
    study_path = base / 'study.json'
    ledger_path = ROOT / 'data' / 'course-materials' / f'{slug}.json'
    if not study_path.is_file():
        return [f'{slug}: study.json is missing']
    if not ledger_path.is_file():
        return [f'{slug}: material ledger is missing']
    try:
        study = load(study_path)
    except Exception as exc:
        return [f'{slug}: invalid study.json: {exc}']
    from study_render import legacy_anchors, render_local_tools
    try:
        render_local_tools(study, base)
        legacy_anchors(study)
    except ValueError as exc:
        errors.append(f'{slug}: {exc}')
    ledger = load(ledger_path)
    from primary_sources import use_web_reader, check_web_sources
    web = use_web_reader(slug, study)
    if web:
        errors.extend(check_web_sources(slug, study, ledger))
    if not web and not ledger.get('complete'):
        errors.append(f'{slug}: material ledger is incomplete: {ledger.get("status_counts")}')
    for record in (ledger.get("records", []) if check_files and not web else []):
        raw = ROOT / record.get('local_file', '')
        text = ROOT / record.get('processed_text', '')
        if not raw.is_file():
            errors.append(f'{slug}/source-{record.get("id")}: downloaded raw file missing')
        elif raw.stat().st_size != record.get('size'):
            errors.append(f'{slug}/source-{record.get("id")}: raw file size mismatch')
        if not text.is_file():
            errors.append(f'{slug}/source-{record.get("id")}: processed text missing')
    if study.get('slug') != slug:
        errors.append(f'{slug}: study slug mismatch')
    if len(study.get('overview', '')) < 40:
        errors.append(f'{slug}: overview is too short')
    modules = study.get('modules', [])
    if len(modules) < 8:
        errors.append(f'{slug}: only {len(modules)} modules, need at least 8')
    module_ids = set()
    valid_sources = {r['id'] for r in (study['primary_sources'] if web else ledger.get('records', []))}
    used_sources = set()
    point_total = 0
    for mi, module in enumerate(modules, 1):
        label = module.get('id') or f'm{mi:02d}'
        if label in module_ids:
            errors.append(f'{slug}: duplicate module id {label}')
        module_ids.add(label)
        if not module.get('title'):
            errors.append(f'{slug}/{label}: title missing')
        if len(module.get('summary', '')) < 30:
            errors.append(f'{slug}/{label}: summary too short')
        points = module.get('points', [])
        point_total += len(points)
        if len(points) < 5:
            errors.append(f'{slug}/{label}: only {len(points)} points, need at least 5')
        for pi, point in enumerate(points, 1):
            if not point.get('title') or len(point.get('detail', '')) < 20:
                errors.append(f'{slug}/{label}/point-{pi}: title/detail missing or too short')
            ids = set(point.get('source_ids', []))
            if not ids:
                errors.append(f'{slug}/{label}/point-{pi}: source_ids required')
            if not ids <= valid_sources:
                errors.append(f'{slug}/{label}/point-{pi}: unknown source ids {sorted(ids - valid_sources)}')
            used_sources |= ids
        if len(module.get('pitfalls', [])) < 2:
            errors.append(f'{slug}/{label}: need at least 2 pitfalls')
        example = module.get('worked_example', {})
        for key in ('prompt', 'solution', 'answer'):
            if len(example.get(key, '')) < 5:
                errors.append(f'{slug}/{label}: worked_example.{key} missing')
        ids = set(example.get('source_ids', []))
        if not ids or not ids <= valid_sources:
            errors.append(f'{slug}/{label}: worked_example source ids invalid')
        used_sources |= ids
    if point_total < 40:
        errors.append(f'{slug}: only {point_total} points, need at least 40')
    glossary = study.get('glossary', [])
    if len(glossary) < 12:
        errors.append(f'{slug}: only {len(glossary)} glossary entries, need at least 12')
    for i, item in enumerate(glossary, 1):
        if not item.get('term') or len(item.get('definition', '')) < 10:
            errors.append(f'{slug}/glossary-{i}: incomplete')
    for formula in study.get('formulas', []):
        for key in ('name', 'expression', 'meaning', 'conditions'):
            if not formula.get(key):
                errors.append(f'{slug}: incomplete formula {formula.get("name", "unknown")}')
    expected_minutes = {'rush': 30, 'six_hour': 360, 'ten_hour': 600}
    for name, expected in expected_minutes.items():
        steps = study.get('plans', {}).get(name, [])
        if not steps:
            errors.append(f'{slug}: plan {name} missing')
            continue
        minutes = sum(step.get('minutes', 0) for step in steps)
        if minutes != expected:
            errors.append(f'{slug}: plan {name} totals {minutes}, expected {expected}')
        for i, step in enumerate(steps, 1):
            if not step.get('title') or len(step.get('action', '')) < 10:
                errors.append(f'{slug}/{name}/step-{i}: incomplete')
            if not set(step.get('module_ids', [])) <= module_ids:
                errors.append(f'{slug}/{name}/step-{i}: unknown module id')
    questions = study.get('questions', [])
    if len(questions) < 40:
        errors.append(f'{slug}: only {len(questions)} questions, need at least 40')
    question_ids = set()
    for qi, question in enumerate(questions, 1):
        label = question.get('id') or f'q{qi:02d}'
        if label in question_ids:
            errors.append(f'{slug}: duplicate question id {label}')
        question_ids.add(label)
        for key in ('prompt', 'answer', 'explanation'):
            if len(question.get(key, '')) < (20 if key == 'explanation' else 2):
                errors.append(f'{slug}/{label}: {key} missing or too short')
        if question.get('module_id') not in module_ids:
            errors.append(f'{slug}/{label}: invalid module_id')
        ids = set(question.get('source_ids', []))
        if not ids <= valid_sources:
            errors.append(f'{slug}/{label}: unknown source ids')
        if question.get('origin') == 'adapted' and not ids:
            errors.append(f'{slug}/{label}: adapted question requires source ids')
        if question.get('origin') not in {'adapted', 'self-authored'}:
            errors.append(f'{slug}/{label}: origin must be adapted or self-authored')
    review = study.get('source_review', [])
    review_ids = set()
    for item in review:
        ident = item.get('id')
        if ident in review_ids:
            errors.append(f'{slug}: duplicate source review {ident}')
        review_ids.add(ident)
        if len(item.get('note', '')) < 8:
            errors.append(f'{slug}/source-{ident}: review note too short')
    if review_ids != valid_sources:
        errors.append(f'{slug}: source_review mismatch, missing={sorted(valid_sources-review_ids)}, extra={sorted(review_ids-valid_sources)}')
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--slug', required=True)
    args = parser.parse_args()
    errors = validate(args.slug)
    if errors:
        print('\n'.join(errors))
        return 1
    study = load(ROOT / 'courses' / args.slug / 'study.json')
    print(json.dumps({'slug': args.slug, 'modules': len(study['modules']), 'points': sum(len(m['points']) for m in study['modules']), 'questions': len(study['questions']), 'sources_reviewed': len(study['source_review']), 'status': 'ok'}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
