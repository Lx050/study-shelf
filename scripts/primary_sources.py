"""Validate the intentional boundary between an independent HCI course and its catalog."""
from urllib.parse import urlsplit

PRIMARY_HOSTS = {'www.w3.org', 'www.nngroup.com', 'www.yorku.ca', 'www.gov.uk', 'www.itl.nist.gov'}


def use_web_reader(slug, study):
    return slug == 'human-computer-interaction' and study.get('source_mode') == 'primary-web-original'


def check_web_sources(slug, study, ledger):
    errors = []
    records = ledger.get('records', [])
    if (ledger.get('mode') != 'catalog-only-with-separate-web-references'
            or ledger.get('slug') != slug or ledger.get('complete') is not False
            or not records or ledger.get('expected') != len(records)
            or any(ledger.get(k) != 0 for k in ('bytes', 'text_chars', 'downloaded', 'processed'))):
        errors.append(f'{slug}: original files must be identified as catalog-only and unread')
    blocked = {'source_page', 'download_url', 'sha256', 'local_file', 'processed_text'}
    for row in records:
        if (not row.get('name') or not row.get('source_path') or not row.get('id')
                or row.get('download_status') != 'not_downloaded' or row.get('process_status') != 'catalog_only'
                or any(row.get(k) for k in blocked)):
            errors.append(f'{slug}: misleading catalog row')
    sources = study.get('primary_sources', [])
    ids = [s.get('id') for s in sources]
    if not ids or len(set(ids)) != len(ids) or set(ids) & {r.get('id') for r in records}:
        errors.append(f'{slug}: empty, duplicate or catalog reference IDs')
    for source in sources:
        url = urlsplit(source.get('url',''))
        if (not source.get('id') or not source.get('title') or not source.get('note')
                or url.scheme != 'https' or url.netloc not in PRIMARY_HOSTS):
            errors.append(f'{slug}: invalid public first-party source')
    if any(q.get('origin') != 'self-authored' or not q.get('source_ids') for q in study.get('questions', [])):
        errors.append(f'{slug}: original questions need concept references, never catalog-only evidence')
    return errors
