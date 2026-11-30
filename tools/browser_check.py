"""Check the rendered offline or live reader at desktop and mobile widths."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS, HEADINGS, LECTURES, LEDGERS = 21, 201, 64, 11
DARK = 'rgb(20, 22, 23)'
# The same DOM assertions as the course's scripts/check_reader.py, plus overflow of elements.
MEASURE = """() => {
  const ids = [...document.querySelectorAll('[id]')].map(x => x.id);
  const width = document.documentElement.clientWidth;
  return {
    pageWidth: document.documentElement.scrollWidth,
    viewport: width,
    duplicateIds: ids.filter((x, i) => ids.indexOf(x) !== i),
    chapters: document.querySelectorAll('article').length,
    headings: document.querySelectorAll('article h2').length,
    background: getComputedStyle(document.body).backgroundColor,
    strayDollars: (document.body.innerText.match(/[$]/g) || []).length,
    missingAnchors: [...document.querySelectorAll('a[href^="#"]')]
      .map(a => a.getAttribute('href').slice(1))
      .filter(id => !document.getElementById(id)),
    overflowing: [...document.querySelectorAll('main *')]
      .filter(e => e.getBoundingClientRect().right > width + 1
                   && !e.closest('.tablewrap') && getComputedStyle(e).position !== 'fixed')
      .slice(0, 5).map(e => e.tagName + (e.id ? '#' + e.id : '')),
    brokenImages: [...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).length
  };
}"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base-url')
    parser.add_argument('--chrome', help='optional browser executable instead of Playwright Chromium')
    args = parser.parse_args()
    paths = sorted(ROOT.glob('*.html'))
    failures, rows, errors, failed_requests = [], [], [], []
    screenshots = ROOT / 'validation/screenshots'
    screenshots.mkdir(parents=True, exist_ok=True)

    def target(name):
        if args.base_url:
            return args.base_url.rstrip('/') + '/' + name
        return (ROOT / name).as_uri()

    def short(url):
        # Report file URLs relative to the repository, never as absolute local paths.
        root = ROOT.as_uri()
        return url[len(root) + 1:] if url.startswith(root) else url

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome)
        for width, height in ((1440, 1000), (390, 844)):
            page = browser.new_page(viewport=dict(width=width, height=height))
            page.on('pageerror', lambda error: errors.append(f'page error: {error}'))
            page.on('console', lambda message: errors.append(f'console {message.type}: {message.text}')
                    if message.type == 'error' else None)
            page.on('requestfailed', lambda request: failed_requests.append(
                dict(url=short(request.url), failure=request.failure)))
            for path in paths:
                response = page.goto(target(path.name), wait_until='load')
                if response and not response.ok:
                    failures.append(f'{path.name}: HTTP {response.status}')
                result = page.evaluate(MEASURE)
                result.update(page=path.name, width=width)
                rows.append(result)
                if result['pageWidth'] > width or result['overflowing']:
                    failures.append(f'{path.name} at {width}px: horizontal overflow {result["overflowing"]}')
                for key in ('duplicateIds', 'missingAnchors'):
                    if result[key]:
                        failures.append(f'{path.name} at {width}px: {key} {result[key][:5]}')
                if result['strayDollars'] or result['brokenImages']:
                    failures.append(f'{path.name} at {width}px: stray dollars or broken images')
                if result['background'] != DARK:
                    failures.append(f'{path.name}: background {result["background"]} is not the dark theme')
                if path.name == 'source-map.html':
                    rows_shown = page.locator('#lectures + .tablewrap tbody tr').count()
                    if result['chapters'] != LEDGERS or rows_shown != LECTURES:
                        failures.append(f'source-map.html: {result["chapters"]} ledgers, {rows_shown} lecture rows')
                    page.screenshot(path=str(screenshots / f'{path.stem}-{width}.png'))
                if path.name == 'index.html':
                    if (result['chapters'], result['headings']) != (CHAPTERS, HEADINGS):
                        failures.append(f'index.html: {result["chapters"]} articles, {result["headings"]} headings')
                    # The lecture coverage table is the reader's disclosure control.
                    coverage = page.locator('details#coverage')
                    if coverage.evaluate('e => e.open'):
                        failures.append('coverage table should start closed')
                    coverage.locator('summary').click()
                    rows_visible = page.locator('details#coverage tbody tr:visible').count()
                    if not coverage.evaluate('e => e.open') or rows_visible != LECTURES:
                        failures.append(f'coverage table failed to open ({rows_visible} visible rows)')
                    if page.evaluate('document.documentElement.scrollWidth') > width:
                        failures.append(f'coverage table overflows the page at {width}px')
                    coverage.locator('summary').click()
                    if coverage.evaluate('e => e.open'):
                        failures.append('coverage table failed to close')
                    page.screenshot(path=str(screenshots / f'{path.stem}-{width}.png'))
            page.close()
        # Large text often exposes layout failures hidden at the default font size.
        page = browser.new_page(viewport=dict(width=390, height=844))
        large_text = {}
        for path in paths:
            page.goto(target(path.name))
            page.add_style_tag(content='body{font-size:24px!important}')
            measured = page.evaluate(MEASURE)
            large_text[path.name] = dict(pageWidth=measured['pageWidth'], overflowing=measured['overflowing'])
            if measured['pageWidth'] > 390:
                failures.append({f'large_text_overflow {path.name}': measured['overflowing']})
        browser.close()
    failures += errors + failed_requests
    report = dict(status='passed' if not failures else 'failed',
                  context='live' if args.base_url else 'offline file reader',
                  browser='custom executable' if args.chrome else 'Playwright Chromium',
                  page_viewport_checks=len(rows), failures=failures,
                  large_text_check=large_text,
                  pages=rows)
    output = ROOT / 'validation' / ('browser-live.json' if args.base_url else 'browser.json')
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'page_viewport_checks', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
