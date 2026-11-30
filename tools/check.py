"""Check the public tree: records, review hashes, links, privacy and a source-free rebuild."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
# source-manifest.json is an input in public mode (it is rebuilt only from the private captions).
BUILD_OUTPUTS = ['index.html', 'source-map.html', 'status.json', 'parity-audit.json']
PAGES = ['index.html', 'source-map.html']
BLOB = 'https://github.com/az9713/nptel-victorian-literature-notes/blob/main/'
# Hosts of unauthorized or course-reader full-text copies; links to them are not allowed.
BLOCKED_HOSTS = ('scribd.com', 'studylib.net', 'monoskop.org', 'academia.edu', 'bookrags.com',
                 'classic-literature.net', 'scriptorium.ro', 'adagraves.com', 'squarespace.com',
                 'classicslaunch.org', 'kingjamesbibleonline.org', 'saylor.org', 'english.washington.edu',
                 'd.umn.edu', 'dhr.history.vt.edu', 'opentextbc.ca', 'oscarwilde.ie')
MEDIA = {'.mp4', '.webm', '.mkv', '.mov', '.avi', '.mp3', '.m4a', '.wav', '.ogg', '.flac'}
# Third-party documents, caption formats and copies of texts are never published.
DOCUMENTS = {'.pdf', '.epub', '.xhtml', '.htm', '.djvu', '.mobi', '.json3', '.vtt', '.srt', '.ttml'}
PRIVATE_NAMES = {'HANDOFF.md', 'WORKING.md', 'README.txt', 'playlist.json', 'fetch-log.json',
                 'failed-body-cleanup.json', 'check_reader.py'}
# Personal-path patterns, assembled so that this file does not match itself.
PERSONAL = re.compile('|'.join([
    r'[A-Za-z]:[\\/]+Users[\\/]', '/c/' + 'Users/', 'App' + 'Data'] + [re.escape(t) for t in os.environ.get('PRIVATE_TERMS', '').split(',') if t.strip()]))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_files():
    """Committed files when a git index exists; otherwise every file (extracted tree, CI)."""
    if (ROOT / '.git').exists():
        names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8')
        return sorted(n for n in names.split('\0') if n)
    skip = ('.git/', 'validation/screenshots/')
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                  if p.is_file() and not p.relative_to(ROOT).as_posix().startswith(skip)
                  and '__pycache__' not in p.parts)


def local_target(base, value):
    split = urlsplit(value)
    if split.scheme or split.netloc or not split.path:
        return None
    return (base / unquote(split.path)).resolve()


def main():
    failures = []
    files = public_files()
    manifest = json.loads((ROOT / 'source-manifest.json').read_text('utf-8'))
    durations = {r['video_id']: r['duration_seconds'] for r in manifest['lectures']}
    modules = json.loads((ROOT / 'modules.json').read_text('utf-8'))
    status = json.loads((ROOT / 'status.json').read_text('utf-8'))

    # 1. The course's own validator (public mode when private evidence is absent).
    env = dict(os.environ, PYTHONUTF8='1')
    run = subprocess.run([sys.executable, 'scripts/check_inventory.py'], cwd=ROOT,
                         capture_output=True, text=True, encoding='utf-8', env=env)
    inventory = 'passed' if run.returncode == 0 else 'failed'
    if run.returncode:
        failures.append('scripts/check_inventory.py: ' + run.stderr.strip()[-400:])
    inventory_mode = 'public' if 'private_evidence' in run.stdout else 'private evidence present'

    # 2. Coverage and counts.
    covered = sorted(n for m in modules for n in m['lectures'])
    if covered != list(range(1, 65)) or len(manifest['lectures']) != 64:
        failures.append('modules do not cover lectures 1-64 exactly once')
    if status.get('status') != 'complete' or len(modules) != 21:
        failures.append('status is not complete for 21 chapters')
    chapters = []
    for module in modules:
        path = ROOT / 'chapters' / module['file']
        text = path.read_text('utf-8')
        exercises = len(re.findall(r'^### Exercise\s+\d+', text, flags=re.M))
        solutions = len(re.findall(r'\*\*(?:Worked solution|Solution)\.\*\*', text))
        if exercises < 6 or exercises != solutions:
            failures.append(f'{module["file"]}: {exercises} exercises, {solutions} solutions')
        chapters.append(dict(path=f'chapters/{module["file"]}', lectures=module['lectures'],
                             exercises=exercises, solutions=solutions))
    audit = json.loads((ROOT / 'parity-audit.json').read_text('utf-8'))

    # 3. Review hashes bind the reviewed files to their current bytes.
    review = json.loads((ROOT / 'qa/review-hashes.json').read_text('utf-8'))
    expected = {f'chapters/{m["file"]}' for m in modules} | {'index.html'}
    if {f['path'] for f in review['files']} != expected:
        failures.append('review-hashes.json does not cover all 21 chapters and index.html')
    for record in review['files']:
        if digest(ROOT / record['path']) != record['sha256']:
            failures.append(f'review hash stale: {record["path"]}')
        if digest(ROOT / record['report']) != record['report_sha256']:
            failures.append(f'review report changed: {record["report"]}')
    rebound = sum('reviewed_sha256' in r for r in review['files'])

    # 4. Local links in the reader pages and in every committed Markdown file.
    soups = {name: BeautifulSoup((ROOT / name).read_text('utf-8'), 'html.parser') for name in PAGES}
    soup = soups['index.html']
    timestamps, local_refs, blob_refs, external = 0, 0, 0, set()
    for page, page_soup in soups.items():
        ids = [e['id'] for e in page_soup.select('[id]')]
        if len(ids) != len(set(ids)):
            failures.append(f'{page}: duplicate ids')
        for element in page_soup.select('[href], [src]'):
            value = element.get('href') or element.get('src')
            split = urlsplit(value)
            if split.scheme in ('http', 'https'):
                external.add(split.netloc)
                if element.name in ('script', 'link', 'img', 'iframe'):
                    failures.append(f'{page}: remote runtime resource {value}')
                if value.startswith(BLOB):
                    blob_refs += 1
                    if unquote(split.path.split('/blob/main/', 1)[1]) not in files:
                        failures.append(f'{page}: GitHub link to an unpublished file {value}')
                if page == 'index.html' and split.netloc == 'www.youtube.com' and 't' in parse_qs(split.query):
                    timestamps += 1
                    query = parse_qs(split.query)
                    seconds = float(query['t'][0].rstrip('s'))
                    video = query.get('v', [''])[0]
                    if video not in durations or not 0 <= seconds < durations[video]:
                        failures.append(f'{page}: timestamp outside recording {value}')
                continue
            if split.scheme:
                failures.append(f'{page}: unexpected URL scheme {value}')
                continue
            local_refs += 1
            target = local_target(ROOT, value) or ROOT / page
            if not target.is_relative_to(ROOT) or not target.is_file():
                failures.append(f'{page}: missing local target {value}')
            elif split.fragment and target.name in soups and not soups[target.name].find(id=unquote(split.fragment)):
                failures.append(f'{page}: missing anchor {value}')
    markdown_refs = 0
    for name in files:
        if not name.endswith('.md'):
            continue
        path = ROOT / name
        for link in re.findall(r'\]\(([^)\s]+)\)', path.read_text('utf-8')):
            if link == '…':
                continue  # literal elision in a quoted original, not a link
            target = local_target(path.parent, link)
            if target is None:
                continue
            markdown_refs += 1
            if not target.is_relative_to(ROOT) or not target.exists():
                failures.append(f'{name}: missing local link {link}')
            elif target.is_file() and target.relative_to(ROOT).as_posix() not in files:
                failures.append(f'{name}: link to an unpublished file {link}')

    # 5. Privacy and redistribution: no blocked full-text hosts, media, documents, captions or personal paths.
    for name in files:
        if name.endswith(('.md', '.html')):
            for url in re.findall(r'https?://[^\s)"<>]+', (ROOT / name).read_text('utf-8')):
                host = urlsplit(url).netloc.lower()
                if any(host == h or host.endswith('.' + h) for h in BLOCKED_HOSTS):
                    failures.append(f'{name}: link to a blocked full-text host {url}')
    personal_hits = []
    for name in files:
        path = ROOT / name
        suffix = path.suffix.lower()
        if suffix in MEDIA:
            failures.append(f'media file present: {name}')
        if suffix in DOCUMENTS or (suffix == '.html' and name not in PAGES) or (
                suffix == '.txt' and name != 'requirements.txt'):
            failures.append(f'third-party document or caption file present: {name}')
        if path.name in PRIVATE_NAMES or name.endswith(('_segments.json', '.info.json')):
            failures.append(f'private working file present: {name}')
        if suffix != '.png' and PERSONAL.search(path.read_text('utf-8', errors='replace')):
            personal_hits.append(name)
    failures += [f'personal path or identity string in {n}' for n in personal_hits]

    # 6. Rebuild from the public files only and compare the build outputs byte for byte.
    with tempfile.TemporaryDirectory(prefix='victorian-rebuild-') as folder:
        clean = Path(folder)
        for name in files:
            target = clean / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        build = subprocess.run([sys.executable, 'scripts/build.py'], cwd=clean,
                               capture_output=True, text=True, encoding='utf-8', env=env)
        if build.returncode:
            failures.append('clean build failed: ' + build.stderr.strip()[-400:])
        for name in BUILD_OUTPUTS:
            if not (clean / name).exists() or digest(clean / name) != digest(ROOT / name):
                failures.append(f'clean rebuild differs: {name}')

    report = dict(
        status='passed' if not failures else 'failed', failures=failures,
        public_files=len(files), check_inventory=inventory, check_inventory_mode=inventory_mode,
        lectures=len(manifest['lectures']), chapters=len(chapters),
        exercises=sum(c['exercises'] for c in chapters),
        solutions=sum(c['solutions'] for c in chapters),
        rendered_words=sum(a['words'] for a in audit),
        major_sections=sum(a['major_sections'] for a in audit),
        review_files=len(review['files']), review_files_rebound_after_review=rebound,
        reader_local_references=local_refs, github_blob_links=blob_refs, markdown_local_links=markdown_refs,
        timestamp_links=timestamps, external_hosts=len(external),
        personal_path_hits=len(personal_hits), clean_rebuild_files=BUILD_OUTPUTS,
        chapter_records=chapters)
    out = ROOT / 'validation' / 'checks.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'public_files', 'check_inventory_mode', 'exercises',
                                             'rendered_words', 'timestamp_links', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
