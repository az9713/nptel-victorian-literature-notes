# Validation records

Each record has its own scope. The course's earlier records are in `qa/`. The two publication checks write to this folder.

**Publication checks (run in CI on the public tree)**

- `checks.json`, written by `tools/check.py`. It covers:
  - `scripts/check_inventory.py`, in public mode when the private evidence is absent;
  - coverage of lectures 1–64 by 21 chapters, and exercise and solution counts;
  - every hash in `qa/review-hashes.json`;
  - local links and anchors in `index.html`, `source-map.html` and every committed Markdown file, and that every GitHub link from the reader names a committed file;
  - no links to blocked full-text hosts (unauthorized copies and course-reader PDFs);
  - caption timestamp bounds;
  - no media, third-party documents, caption files or personal paths;
  - a byte-for-byte rebuild of `index.html`, `source-map.html`, `status.json` and `parity-audit.json` from public files only. `source-manifest.json` is an input of that rebuild, not an output.
- `browser.json`, written by `tools/browser_check.py` with Playwright Chromium for `index.html` and `source-map.html` at 1440 and 390 px. It checks for:
  - console and page errors, and failed local requests;
  - horizontal overflow, also at a 24 px font size;
  - duplicate IDs and missing anchors;
  - 21 articles and 201 headings in the reader, 11 ledgers and 64 lecture rows in the map, and the dark background on both pages;
  - the coverage table opening and closing.

**Course records (from the private working copy, 30 November 2026)**

- `qa/inventory.json`: written by `scripts/check_inventory.py` with the private evidence present. It records 64 caption-track hashes, 64 ordered segment tracks and 63 retained-primary hashes. It also checks unique coverage, local references, timestamp bounds, the offline runtime and zero media. CI cannot repeat the hash checks, because the captions and primary copies are not published.
- `qa/static-checks.json`: the link, prose, TeX, code and SVG checkers of the private rigorous-explainer skill, run on the final `index.html` and `source-map.html`. The scripts are not in this repository. Results for `index.html`:
  - 111 internal links, 0 broken.
  - One prose advisory, a false positive explained in QA.md.
  - No TeX or code segments.
  - One file-size advisory.
  - For `source-map.html`: 22 internal links, 0 broken; 42 advisory "unlinked section references", which are the ledgers' plain-text references to chapter sections; no prose, TeX, code or SVG issues.
- `qa/reader-layout.json`: written by the course's Chrome check (`scripts/check_reader.py`, private: it imports a local skill script) at 1440 and 390 px.
- `qa/visual-review.json`: the screenshots that were viewed, what was seen, and the limits of the sample. The screenshots are not published.
- `qa/review-editorial-2026-11-30.md` and `qa/review-hashes.json`: the separate AI editorial review and the hashes of the 21 chapters and `index.html`.
  - 16 of the 22 files were rebound after packaging. Each keeps its reviewed hash as `reviewed_sha256`, with the reason.
  - The review report quotes elided originals as `](…)`. Those are not links.
- `../QA.md`: the dated course QA history. Later sections supersede earlier totals.
- `../parity-audit.json`: rendered words, sections and exercises per chapter.
- `../source-manifest.json` and `../sources/primary/retained-manifest.json`: the recording, caption-hash and primary-source records.

Mechanical checks cannot show that a literary or historical claim is correct. Caption checks cannot certify what the recordings show on screen. The review is an AI editorial review, not human expert approval.
