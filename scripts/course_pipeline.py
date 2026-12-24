#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path, PurePosixPath
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '.course-data'
LEDGERS = ROOT / 'data' / 'course-materials'
sys.path.insert(0, str(ROOT / 'scripts'))
from build_library import build_courses, resource_url, source_paths

LOCK = threading.Lock()
AGENT = 'StudyShelfCoursePipeline/1.0'


def courses():
    return {c['slug']: c for c in build_courses(source_paths(ROOT / 'data/nwu-sitemap.xml'))}


def rid(path):
    return hashlib.sha1(path.encode()).hexdigest()[:16]


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.part')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    os.replace(tmp, path)


def sha256(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            value.update(block)
    return value.hexdigest()


def safe_name(path):
    name = PurePosixPath(path).name
    name = re.sub(r'[\x00-\x1f/\\:*?"<>|]+', '_', name).strip()
    return (name[:150] or 'resource')


def local_paths(slug, source):
    ident = rid(source)
    base = DATA / slug
    return {
        'id': ident,
        'raw': base / 'originals' / f'{ident}-{safe_name(source)}',
        'record': base / 'records' / f'{ident}.json',
        'text': base / 'processed' / f'{ident}.txt',
        'parts': base / 'processed' / f'{ident}-parts',
    }


def relative(path):
    return path.relative_to(ROOT).as_posix()


def download_one(course, source, retries=4):
    paths = local_paths(course['slug'], source)
    old = None
    if paths['record'].is_file():
        try:
            old = json.loads(paths['record'].read_text())
        except (OSError, ValueError):
            old = None
    if old and old.get('download_status') == 'downloaded' and paths['raw'].is_file():
        if old.get('size') == paths['raw'].stat().st_size and old.get('sha256') == sha256(paths['raw']):
            return old
    record = {
        'id': paths['id'], 'slug': course['slug'], 'source_path': source,
        'name': PurePosixPath(source).name, 'source_page': resource_url(source),
        'download_url': 'https://nwu.icu/api/resources/file/?path=' + quote(source, safe=''),
        'local_file': relative(paths['raw']), 'processed_text': relative(paths['text']),
        'download_status': 'pending', 'process_status': 'pending',
    }
    error = ''
    for attempt in range(retries):
        try:
            paths['raw'].parent.mkdir(parents=True, exist_ok=True)
            part = paths['raw'].with_suffix(paths['raw'].suffix + '.part')
            digest = hashlib.sha256()
            size = 0
            with requests.get(record['download_url'], headers={'User-Agent': AGENT}, stream=True, timeout=(20, 180)) as response:
                response.raise_for_status()
                content_type = response.headers.get('content-type', '')
                suffix = paths['raw'].suffix.lower()
                if 'text/html' in content_type and suffix not in {'.html', '.htm'}:
                    raise ValueError('download API returned HTML instead of the source file')
                expected = int(response.headers.get('content-length') or 0)
                with part.open('wb') as stream:
                    for block in response.iter_content(1024 * 1024):
                        if block:
                            stream.write(block)
                            digest.update(block)
                            size += len(block)
                if expected and size != expected:
                    raise IOError(f'length mismatch: {size} != {expected}')
                if size == 0:
                    raise IOError('empty download')
            os.replace(part, paths['raw'])
            record.update({
                'download_status': 'downloaded', 'size': size,
                'sha256': digest.hexdigest(), 'content_type': content_type,
                'downloaded_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            })
            atomic_json(paths['record'], record)
            return record
        except Exception as exc:
            error = f'{type(exc).__name__}: {exc}'
            time.sleep(min(12, 2 ** attempt))
    record.update({'download_status': 'failed', 'process_status': 'blocked', 'error': error})
    atomic_json(paths['record'], record)
    return record


def ocr_bytes(payload, timeout=300):
    env = dict(os.environ)
    env['OMP_THREAD_LIMIT'] = '1'
    result = subprocess.run(
        ['tesseract', 'stdin', 'stdout', '-l', 'chi_sim+eng', '--psm', '6'],
        input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, env=env,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode('utf-8', 'replace')[-500:])
    return result.stdout.decode('utf-8', 'replace').strip()


def extract_pdf(source, target):
    import pymupdf
    pages = 0
    ocr_pages = 0
    warnings = []
    with pymupdf.open(source) as document, target.open('w', encoding='utf-8') as output:
        for number, page in enumerate(document, 1):
            pages += 1
            text = page.get_text('text', sort=True).strip()
            if len(text) < 12:
                try:
                    pixmap = page.get_pixmap(matrix=pymupdf.Matrix(1.15, 1.15), colorspace=pymupdf.csGRAY, alpha=False)
                    ocr = ocr_bytes(pixmap.tobytes('png'))
                    if len(ocr) > len(text):
                        text = ocr
                    ocr_pages += 1
                except Exception as exc:
                    warnings.append(f'page {number} OCR: {type(exc).__name__}: {exc}')
            output.write(f'\n\n===== PDF PAGE {number} =====\n{text}\n')
    return {'pages': pages, 'ocr_pages': ocr_pages, 'extractor': 'pymupdf+ocr', 'warnings': warnings}


def extract_docx(source, target):
    from docx import Document
    document = Document(source)
    lines = []
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            lines.append(paragraph.text)
    for table in document.tables:
        for row in table.rows:
            lines.append('\t'.join(cell.text for cell in row.cells))
    target.write_text('\n'.join(lines), encoding='utf-8')
    return {'extractor': 'python-docx', 'paragraphs': len(document.paragraphs), 'tables': len(document.tables), 'warnings': []}


def extract_pptx(source, target):
    from pptx import Presentation
    presentation = Presentation(source)
    warnings = []
    ocr_slides = 0
    with target.open('w', encoding='utf-8') as output:
        for number, slide in enumerate(presentation.slides, 1):
            lines = []
            images = []
            for shape in slide.shapes:
                if hasattr(shape, 'text') and shape.text.strip():
                    lines.append(shape.text.strip())
                if getattr(shape, 'shape_type', None) == 13:
                    try:
                        images.append(shape.image.blob)
                    except Exception:
                        pass
            text = '\n'.join(lines)
            if len(text) < 12 and images:
                try:
                    ocr = '\n'.join(ocr_bytes(blob) for blob in images)
                    text += '\n' + ocr
                    ocr_slides += 1
                except Exception as exc:
                    warnings.append(f'slide {number} OCR: {type(exc).__name__}: {exc}')
            output.write(f'\n\n===== SLIDE {number} =====\n{text}\n')
    return {'extractor': 'python-pptx+ocr', 'pages': len(presentation.slides), 'ocr_pages': ocr_slides, 'warnings': warnings}


def extract_xlsx(source, target):
    from openpyxl import load_workbook
    workbook = load_workbook(source, read_only=True, data_only=True)
    lines = []
    cells = 0
    for sheet in workbook.worksheets:
        lines.append(f'===== SHEET {sheet.title} =====')
        for row in sheet.iter_rows(values_only=True):
            values = ['' if value is None else str(value) for value in row]
            if any(values):
                lines.append('\t'.join(values))
                cells += len(values)
    target.write_text('\n'.join(lines), encoding='utf-8')
    return {'extractor': 'openpyxl', 'sheets': len(workbook.worksheets), 'cells': cells, 'warnings': []}


def extract_image(source, target):
    from PIL import Image
    with Image.open(source) as image:
        metadata = f'format={image.format}\nsize={image.width}x{image.height}\nmode={image.mode}'
        payload = source.read_bytes()
    text = ocr_bytes(payload)
    target.write_text(metadata + '\n\n' + text, encoding='utf-8')
    return {'extractor': 'pillow+tesseract', 'text_chars': len(text), 'warnings': []}


def extract_office(source, target, paths):
    converted = paths['parts'] / 'converted'
    profile = paths['parts'] / 'libreoffice-profile'
    converted.mkdir(parents=True, exist_ok=True)
    profile.mkdir(parents=True, exist_ok=True)
    command = [
        'libreoffice', '--headless', f'-env:UserInstallation={profile.resolve().as_uri()}',
        '--convert-to', 'pdf', '--outdir', str(converted), str(source),
    ]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    outputs = list(converted.glob('*.pdf'))
    if result.returncode or not outputs:
        raise RuntimeError('LibreOffice conversion failed: ' + (result.stderr or result.stdout).decode('utf-8', 'replace')[-1000:])
    stats = extract_pdf(outputs[0], target)
    stats['extractor'] = 'libreoffice+' + stats['extractor']
    stats['converted_pdf'] = relative(outputs[0])
    return stats


def ffprobe(source):
    result = subprocess.run([
        'ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', str(source),
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90)
    if result.returncode:
        raise RuntimeError(result.stderr.decode('utf-8', 'replace')[-500:])
    return json.loads(result.stdout)


def extract_binary(source, target, media=False):
    metadata = {'size': source.stat().st_size, 'sha256': sha256(source), 'suffix': source.suffix.lower()}
    if media:
        metadata.update(ffprobe(source))
    result = subprocess.run(['strings', '-n', '6', str(source)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    strings = result.stdout.decode('utf-8', 'replace')[:200000]
    target.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n\n===== PRINTABLE STRINGS =====\n' + strings, encoding='utf-8')
    return {'extractor': 'ffprobe+strings' if media else 'binary-metadata+strings', 'warnings': ['binary format; metadata and printable strings extracted']}


def extract_archive(source, target, paths, depth=0):
    output = paths['parts'] / 'unpacked'
    output.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(['unar', '-q', '-f', '-D', '-nr', '-o', str(output), str(source)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=1800)
    if result.returncode:
        raise RuntimeError('unar failed: ' + (result.stderr or result.stdout).decode('utf-8', 'replace')[-1000:])
    entries = [p for p in output.rglob('*') if p.is_file() and not p.is_symlink()]
    warnings = []
    with target.open('w', encoding='utf-8') as combined:
        for index, entry in enumerate(entries, 1):
            rel = entry.relative_to(output).as_posix()
            combined.write(f'\n\n===== ARCHIVE ENTRY {index}: {rel} =====\n')
            suffix = entry.suffix.lower()
            supported = {'.pdf', '.doc', '.docx', '.ppt', '.pptx', '.xls', '.xlsx', '.txt', '.md', '.html', '.htm', '.jpg', '.jpeg', '.png', '.zip', '.rar', '.7z'}
            if suffix not in supported:
                combined.write(f'file_size={entry.stat().st_size}\n')
                continue
            part_target = paths['parts'] / 'archive-texts' / (hashlib.sha1(rel.encode()).hexdigest()[:16] + '.txt')
            part_target.parent.mkdir(parents=True, exist_ok=True)
            part_paths = dict(paths)
            part_paths['parts'] = paths['parts'] / 'nested' / hashlib.sha1(rel.encode()).hexdigest()[:16]
            try:
                stats = extract_any(entry, part_target, part_paths, depth + 1)
                combined.write(part_target.read_text(errors='replace'))
                if stats.get('warnings'):
                    warnings.extend(f'{rel}: {w}' for w in stats['warnings'])
            except Exception as exc:
                warnings.append(f'{rel}: {type(exc).__name__}: {exc}')
                combined.write(f'EXTRACTION FAILED: {type(exc).__name__}: {exc}\n')
    return {'extractor': 'unar+recursive-extract', 'archive_entries': len(entries), 'warnings': warnings}


def extract_text(source, target):
    payload = source.read_bytes()
    for encoding in ('utf-8-sig', 'gb18030', 'big5', 'utf-16'):
        try:
            text = payload.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = payload.decode('utf-8', 'replace')
    target.write_text(text, encoding='utf-8')
    return {'extractor': 'text-decode', 'text_chars': len(text), 'warnings': []}


def extract_html(source, target):
    from bs4 import BeautifulSoup
    raw = source.read_bytes()
    soup = BeautifulSoup(raw, 'html.parser')
    for node in soup(['script', 'style', 'noscript']):
        node.decompose()
    text = soup.get_text('\n', strip=True)
    target.write_text(text, encoding='utf-8')
    return {'extractor': 'beautifulsoup', 'text_chars': len(text), 'warnings': []}


def extract_any(source, target, paths, depth=0):
    target.parent.mkdir(parents=True, exist_ok=True)
    suffix = source.suffix.lower()
    if depth > 4:
        target.write_text('maximum archive nesting reached', encoding='utf-8')
        return {'extractor': 'depth-limit', 'warnings': ['maximum archive nesting reached']}
    with source.open('rb') as stream:
        magic = stream.read(16)
    if suffix == '.tmp':
        if magic.startswith(b'%PDF'):
            suffix = '.pdf'
        elif magic.startswith(b'PK'):
            suffix = '.zip'
        elif magic.startswith(b'Rar!'):
            suffix = '.rar'
        elif magic.startswith(b'7z'):
            suffix = '.7z'
    if suffix == '.pdf':
        return extract_pdf(source, target)
    if suffix == '.docx':
        return extract_docx(source, target)
    if suffix == '.pptx':
        return extract_pptx(source, target)
    if suffix == '.xlsx':
        return extract_xlsx(source, target)
    if suffix in {'.doc', '.ppt', '.xls'}:
        return extract_office(source, target, paths)
    if suffix in {'.txt', '.md', '.csv', '.json'}:
        return extract_text(source, target)
    if suffix in {'.html', '.htm'}:
        return extract_html(source, target)
    if suffix in {'.jpg', '.jpeg', '.png', '.gif'}:
        return extract_image(source, target)
    if suffix in {'.zip', '.rar', '.7z'}:
        return extract_archive(source, target, paths, depth)
    if suffix in {'.mp3', '.mp4'}:
        return extract_binary(source, target, media=True)
    return extract_binary(source, target)


def process_one(course, source):
    paths = local_paths(course['slug'], source)
    record = {}
    if paths['record'].is_file():
        record = json.loads(paths['record'].read_text())
    if not paths['raw'].is_file():
        record.update({'download_status': 'failed', 'process_status': 'blocked', 'error': 'raw file is missing'})
        atomic_json(paths['record'], record)
        return record
    digest = sha256(paths['raw'])
    if record.get('process_status') in {'processed', 'processed_with_warning'} and record.get('sha256') == digest and paths['text'].is_file():
        return record
    try:
        stats = extract_any(paths['raw'], paths['text'], paths)
        text_chars = len(paths['text'].read_text(errors='replace')) if paths['text'].is_file() else 0
        warnings = stats.get('warnings', [])
        record.update(stats)
        record.update({
            'sha256': digest, 'size': paths['raw'].stat().st_size,
            'download_status': 'downloaded', 'process_status': 'processed_with_warning' if warnings else 'processed',
            'processed_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'text_chars': text_chars, 'error': '',
        })
    except Exception as exc:
        record.update({'process_status': 'failed', 'error': f'{type(exc).__name__}: {exc}'})
    atomic_json(paths['record'], record)
    return record


def write_ledger(course):
    records = []
    for source in course['files']:
        path = local_paths(course['slug'], source)['record']
        if path.is_file():
            records.append(json.loads(path.read_text()))
        else:
            records.append({'id': rid(source), 'slug': course['slug'], 'source_path': source, 'name': PurePosixPath(source).name, 'download_status': 'pending', 'process_status': 'pending'})
    counts = {}
    for record in records:
        counts[record['process_status']] = counts.get(record['process_status'], 0) + 1
    ledger = {
        'slug': course['slug'], 'title': course['title'], 'expected': len(course['files']),
        'downloaded': sum(r['download_status'] == 'downloaded' for r in records),
        'processed': sum(r['process_status'] in {'processed', 'processed_with_warning'} for r in records),
        'bytes': sum(r.get('size', 0) for r in records if r['download_status'] == 'downloaded'),
        'text_chars': sum(r.get('text_chars', 0) for r in records), 'status_counts': counts,
        'complete': len(records) == course['files'].__len__() and all(r['download_status'] == 'downloaded' and r['process_status'] in {'processed', 'processed_with_warning'} for r in records),
        'records': records,
    }
    atomic_json(LEDGERS / f"{course['slug']}.json", ledger)
    corpus = DATA / course['slug'] / 'corpus.txt'
    corpus.parent.mkdir(parents=True, exist_ok=True)
    with corpus.open('w', encoding='utf-8') as output:
        for record in records:
            output.write(f"\n\n######## SOURCE {record['id']} | {record['name']} | {record['source_path']} ########\n")
            text = ROOT / record.get('processed_text', '')
            if text.is_file():
                output.write(text.read_text(errors='replace'))
            else:
                output.write(f"NOT PROCESSED: {record.get('error', record['process_status'])}\n")
    return ledger


def run(course, workers, download=True, process=True):
    records = []
    if download:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(download_one, course, source): source for source in course['files']}
            for index, future in enumerate(as_completed(futures), 1):
                record = future.result()
                print(f"download {index}/{len(futures)} {record['download_status']} {record['name']}", flush=True)
    if process:
        for index, source in enumerate(course['files'], 1):
            record = process_one(course, source)
            print(f"process {index}/{len(course['files'])} {record['process_status']} {record.get('name', PurePosixPath(source).name)}", flush=True)
    ledger = write_ledger(course)
    print(json.dumps({k: v for k, v in ledger.items() if k != 'records'}, ensure_ascii=False, indent=2))
    return 0 if ledger['complete'] else 2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--slug', required=True, choices=sorted(courses()))
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--download-only', action='store_true')
    parser.add_argument('--process-only', action='store_true')
    args = parser.parse_args()
    return run(courses()[args.slug], max(1, args.workers), not args.process_only, not args.download_only)


if __name__ == '__main__':
    raise SystemExit(main())
