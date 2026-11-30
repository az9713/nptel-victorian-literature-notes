# Victorian Literature — final QA record

Checked 30 November 2026. All 64 recordings have source records and authored coverage in 21 cohesive chapters: 69,289 rendered-text words, 201 major sections, and 105 worked exercises. All modules are marked assistant-self-reviewed; status.json reports complete. This is the authorized local study set, with no publication or deployment.

## Source integrity and scope

All 64 preferred caption tracks were read sequentially. Raw uploader-supplied tracks are preferred over comparison automatic tracks, but uploader supply does not establish human authorship or accuracy. Endpoint fractions range approximately 0.97861–0.99270; those figures do not establish internal completeness or transcription correctness. No full audiovisual review is claimed, and an apparent caption defect is not automatically a demonstrated lecturer error.

The source manifest records exact recording IDs, titles, durations, track classifications, hashes, and normalized segment paths. Source ledgers map major topics/examples to chapters and identify consequential corrections. Original recording order remains visible despite topical grouping: L42/L45 have explicit nonconsecutive spans; L59 is split at 472 seconds between Dorian and Dracula, cross-referenced without duplicate inventory coverage.

The retained primary manifest contains 63 successful body-file records with SHA256 checks. Failed 403/503 responses are not represented as literary works. Full files and selected reading are distinguished. Some archival passages, modern scholarship, and exact correspondence remain lecture-mediated or access-limited; the ledgers state those boundaries beside the associated claims.

## Substantive self-review

Lecture 1 remains the calibrated model: precise terms, an explanatory problem, evidence, competing interpretations, and reasoned exercises. The later chapters use coherent lecture groups and independent teaching prose rather than a template per lecture. No irrelevant mathematics or code was introduced into literary analysis.

The complete set covers authority and empire; Jane Eyre and material culture; poetry, time and grief; aestheticism; Hard Times and ethical measurement; Macaulay and Toru Dutt; Seacole, race, care and infrastructure; Aurora Leigh; Goblin Market; late-century voices; Hardy; ecology; Jekyll/Hyde; crime and the city; embodied reading; print and celebrity; Dorian; Dracula; and Eliot's sympathy and extraction.

Primary checking corrects consequential chronology, plot and attribution rather than inheriting caption errors. Examples include Aurora's 1856 publication; Hardy's proposal before financial loss; Goblin Market's complete rescue and storytelling coda; Jekyll's mixed self and conjectural impurity; Fenning's actual tentatively dated 1829 pamphlet about an 1815 case; Hardy's V.R. poem in January 1901; Dorian's cruelty before news of Sibyl's death and its refusal-to-confess ending; Carson's role in the libel case; Stoker's 1872 draft actually sent in 1876; Dracula's pre-1895 notes, retained mirror rule and mixed archive; and the specific flood/wharf-wreckage mechanism in Mill on the Floss.

Historical treatment claims in Seacole and fictional medical scenes remain distinct from established clinical efficacy. Racial and degeneration theories are historicized, not endorsed. Queer interpretations do not become psychiatric diagnoses or settled sexual biographies. Anthropocene formal status is dated against the owning ICS/SQS March 2024 decision, separately from informal critical use. Coal resources are not declared infinite, the Manhattan Project is dated to 1942, and a fictional equinoctial flood is not treated as proof of astronomical storm folklore.

Brief quotations and original paraphrase are used for modern copyrighted criticism and translations. Authored notes reproduce no full copyrighted poem/story or long modern excerpt. Public-domain primary sources are separately identified. No claim is made to have read every work cited by the lectures or underlying scholarship.

## Mechanical and rendered checks

- `qa/inventory.json`: all 64 track hashes and ordered segment tracks; 63 retained-primary hashes; unique L1–64 coverage; module/status agreement; Markdown and HTML local paths; known-recording timestamp/duration bounds; offline runtime; zero media. All passed.
- `qa/static-checks.json`: 106 internal links, zero broken; zero TeX/code/SVG hard issues. The prose checker raises one false-positive advisory for “at the cost of which irreparable losses,” an interrogative determiner rather than its targeted stiff relative construction. The SVG checker has one file-size advisory for the 551 KB HTML reader, not a rendering failure. No mathematics/code/SVG segments are required by this subject.
- `qa/reader-layout.json`: one installed-Chrome run at 1440 and 390 pixels, all 21 articles and 201 article-level headings. Both widths have zero horizontal overflow, duplicate IDs, missing anchors, math errors, stray dollars, or swallowed prose; dark background rgb(20,22,23).
- Screenshots capture the top and every article opening at both widths. The final eight new-chapter opening screens and mobile top were visually inspected: readable contrast, wrapping headings and links, no overlap or clipping in those samples. Earlier module opening samples were reviewed in their completed batches. This is not an exhaustive visual inspection of every paragraph.

The editable Markdown chapters were rendered into the same HTML in the build; no separate rewritten HTML prose layer is maintained. The literature set has no mathematical expressions requiring a divergent TeX mirror. Root collection audits and final catalog integration are the parent agent's responsibility and are not represented as rerun here.

## Completion and cleanup

All local checks have completed; no acquisition, browser, or other QA process remains pending. The user required deleting task-downloaded video after extraction and validation. Acquisition used skip-download: no video/audio was ever downloaded, none required deletion, and none remain. Captions, source ledgers, primary texts and needed images remain. See `deletion-receipt.json`.

The limits remain substantive: assistant self-review, selected primary verification, no independent expert review, no comprehensive audiovisual inspection, and no complete live-link crawl. Local completion does not imply external publication.

## 2026-11-30 exercise top-up

This section supersedes the exercise and word totals stated above. The course now has 127 worked exercises (previously 105) and 73,650 rendered-text words (previously 69,289), measured by `parity-audit.json` after the rebuild. Every chapter has at least six exercises: chapter 21 has seven, all others six. Major sections remain 201.

Added 22 exercises: chapters 1–4 two each (Ex 5–6), chapter 5 three (Ex 4–6), and chapters 6, 7, 9, 11, 12, 13, 14, 15, 16, 17 and 18 one each (Ex 6). Chapters 8, 10, 19, 20 and 21 are unchanged. Each new exercise follows its chapter's existing convention: chapters 1–11 use `### Exercise N — title` with `**Worked solution.**`; chapters 12–21 use `### Exercise N: title` with `**Solution.**`. Every solution states its reasoning, names its evidence, and states the limit of its claim.

Types: close reading of a quoted passage (Jane Eyre XXIV; Wilde's 1891 Preface; Hard Times I.5; Hardy's 1895 Madding preface; Darwin's 1859 clover chain; James's 1890 Sensation chapter; Hardy's *Lausanne*); testing an unsupported inference (the 1830 diaries; Mill's rescue story; Macaulay's paragraph 10; Hyde's deformity; the Rossetti suffrage summary); comparing two readings (Oliphant and Bulwer; Browning's disclaimer; Cameron's soft focus); historical-context checks (Bell 1914 against the 1878 trial; Waitangi and the 1841 separate colony; the Contagious Diseases Acts against the 1885 Act); argument design (Said's necessity claim; mourning trade; the laureate parable). Each is grounded in that chapter's lecture captions; timestamps were located in `sources/lectureNN_segments.json`.

Quotation control: a script extracted all 66 curly-quoted strings from the 22 new exercise blocks and matched them against the retained texts in `sources/primary/` (whitespace and quote marks normalized; `jane-eyre.html` included). 57 matched. The other 9 are not primary quotations: five are invented student, summary or timeline lines set up for correction, one is the title "Porphyria's Lover", and three are caption phrases ("could not have existed", L5; "hardly touched", L43; "finally, in 1885,", L51), each confirmed in the normalized captions. Hardy's request that readers "refuse steadfastly to believe" in Wessex inhabitants is paraphrased and was checked against the full preface sentence. Material available only through the lecture (the Dyott and Greville diaries, Oliphant and Bulwer, Browning's 1842 advertisement, the *Times* letters, Howells and *Punch*, Said, Hardy's Jubilee travel motive) is paraphrased with attribution, and each solution states its lecture-mediated status. Lecture percentages for mourning costs are not reused. No new date was taken from memory; dates come from the chapter body or the source maps. One lecture phrase ("partly real, partly dream-country") is not in the retained Madding text and was not used. One grounding exception: chapter 5, Exercise 4 uses Wilde's 1891 Preface, which Lecture 15 does not read; the chapter body supports the connection (L15's list of the movement's figures includes Wilde and Morris, and section 5.3 discusses Whistler's musical title), and the exercise is a teaching construction.

Preservation: the rendered text of every article in the baseline `index.html` was diffed block by block against the new build. The only changes are inserted exercise blocks (three blocks per exercise: heading, prompt, solution) in modules 1–7, 9 and 11–18; there are zero changed or deleted blocks, and the text outside the articles is identical.

Checks after the change, all on the final build:

- `python -X utf8 scripts/build.py`: passed; 21 chapters, 64 caption tracks. `status.json` regenerated as complete, `review_type` assistant_self_review.
- `python -X utf8 scripts/check_inventory.py`: passed (hashes, coverage, references, timestamps, offline runtime, zero media).
- `python -X utf8 scripts/check_reader.py`: passed at 1440 and 390 pixels; 21 articles, 201 headings, no overflow, duplicate IDs, missing anchors, math errors or stray dollars. One earlier run failed on a Playwright screenshot timeout (not an assertion); the rerun passed.
- Static checks rerun into `qa/static-checks.json`: 111 internal links, 0 broken, 0 unlinked section references (five new `§` references were linked to their headings after the first run flagged them); the same single prose false-positive as before; 0 TeX/code issues; one size advisory, now 581 KB.
- Visual: one screen at the start of the new exercises in chapters 1, 5, 11 and 15 was captured at 1440 and 390 pixels, and all 8 images were viewed. They show 7 of the 22 new exercises, wholly or in part: readable contrast, wrapped headings and quotations, working section links, no overlap or clipping. The other 15 new exercises were checked by the DOM assertions only. `qa/visual-review.json` still describes the earlier opening-screen sample.

Limits unchanged: assistant self-review only, no independent expert review, no audiovisual review. A separate reviewer is expected to examine these additions.

## 2026-11-30 separate editorial review

This section supersedes the review status and word total stated above. A separate AI editorial reviewer read all 21 chapters, including all 127 exercises. This reviewer is not the course author. Three read-only helper readers covered chapters 01–07, 08–14 and 15–21. The reviewer checked every candidate defect against its source before any edit, and read the 22 new exercises and the L42/L45 and L59 route statements directly. Full record: `qa/review-editorial-2026-11-30.md`. Hashes: `qa/review-hashes.json`.

Repairs:

- `chapters/01-…md:95`: a condensed caption claim was shown as one continuous quotation (“rotary steam press,” “the 1820s”).
- `chapters/04-…md:136`: Exercise 6 treated mourning examples from three occasions as one event.
- `chapters/07-…md:61`: the elided Macaulay phrase "English … in intellect".
- `chapters/10-…md:100`: Aurora “was four”, not “nearly four”; the line “When scarcely I was four years old” is now quoted.
- `chapters/16-…md:25`: a citation sentence without a verb.
- `chapters/18-…md:59`: Hannigan's title is "The Tyranny of the Modern Novel", as in the L55 caption at 1097–1102 s.
- `chapters/20-…md:63`: "an timeless" changed to "a timeless".
- Two matching ledger lines were also repaired: `sources/lectures33-37-map.md:28` and `sources/lectures55-64-map.md:24`.

Quotation control: after the repairs, 170 quoted strings were matched against the retained primaries and captions. 116 match a primary text and 21 match captions only. Of the 33 unmatched strings, 31 are constructed claims, questions or labels, and 2 are attributions that no retained file holds (Carlyle, Schaffer). These 2 are not independently verified. Before the repairs, the figures were 168, 113, 19 and 36.

`scripts/build.py` now writes `review_type` `separate_ai_editorial_review` and the matching limitation and header sentence, so the status survives rebuilds. `status` remains complete.

Checks after the repairs:

- `build.py`: passed.
- `check_inventory.py`: passed.
- `check_reader.py`: passed at 1440 and 390 px. Two rounds were run, and both passed.
- Rendered total: 73,711 words, 201 sections, 127 exercises.

`qa/static-checks.json` and `qa/visual-review.json` were not regenerated. Limits: this is not human specialist certification, no audiovisual review was done, and the caption checks were spot-checks.

## 2026-11-30 public packaging

This section records the changes made to package the course as a standalone public GitHub Pages repository. It supersedes earlier statements that nothing was published and that the reader links to the collection catalog. No chapter prose was changed.

Reader and build (`scripts/build.py`):

- The collection back-link `../index.html` was removed from the reader navigation, so the reader is standalone.
- The header sentence "All 64 source caption tracks are archived locally." now reads "All 64 source caption tracks were read; captions are not redistributed."
- The coverage `<details>` has the id `coverage`, so the README can link to it.
- The template style was read from a private skill path. It is now bundled as `scripts/reader-base.css`, byte for byte.
- Outputs are written with LF line endings on every platform.
- Without the private captions, the build reads the lecture rows from the committed `source-manifest.json`. Before the content edits, a public-mode rebuild reproduced `index.html`, `status.json` and `parity-audit.json` byte for byte, after LF normalization.

Chapters (34 links in chapters 10–21): links to private retained copies under `../sources/primary/` pointed to files that are not published. Each now points to the source URL recorded for that copy in `sources/primary/retained-manifest.json`, and `#page=` and `#chapter-` fragments are kept. The fragment ids were confirmed in the retained HTML copies. In chapters 12, 14 and 17, the words "retained locally" followed a link to the same source, so the link on "locally" was removed. The rendered text of every block is unchanged; the diff against the pre-packaging `index.html` shows only the header sentence and link targets. After this step the totals were unchanged: 73,711 words, 201 sections and 127 exercises.

Line endings: files committed to the repository were converted from CRLF to LF before hashing (`.gitattributes` `* text=auto eol=lf`), so the hashes match on Windows and Linux. Raw captions and primary copies were not touched, and their hashes still pass `scripts/check_inventory.py`.

Review hashes: the final rebinding is recorded at the end of this section.

Other files:

- `deletion-receipt.json`: the absolute local path in `resolved_scope` was replaced with the course-folder name.
- `scripts/check_inventory.py`: it runs its caption and primary hash checks only when the private evidence is present. Without that evidence, it skips those checks and does not rewrite `qa/inventory.json`.
- `qa/static-checks.json` was regenerated on the final `index.html`, with relative paths:
  - `index.html`: 111 internal links, 0 broken, 0 unlinked section references.
  - The same prose false-positive as before.
  - 0 TeX and 0 code issues.
  - One size advisory for `index.html` (580 KB in the final run).
- `scripts/check_reader.py` was rerun and passed at 1440 and 390 px: 21 articles, 201 headings, no overflow, no duplicate IDs, no missing anchors. `qa/reader-layout.json` is from that run. The screenshots that were viewed are listed in `qa/visual-review.json`.

Not published:

- Raw captions, caption metadata, normalized transcripts and the playlist dump.
- Primary-text copies and acquisition logs.
- `HANDOFF.md`, `WORKING.md` and screenshots.
- `scripts/check_reader.py`, which imports a private skill script. `tools/browser_check.py` runs its DOM assertions publicly.

### Third-party link policy and the source map (lead's rules, same day)

Rule 1, links to full-text copies: a link to a full-text copy is kept only when the rights holder or a recognized open archive hosts it. 22 links in 9 chapters were changed. Only hrefs and link text changed; no prose changed.

- Replaced with Project Gutenberg (ebook number confirmed from a Gutenberg mirror or the Internet Archive copy of the Gutenberg file): chapter 02, *Dombey and Son* (821; link text now names the book); chapter 10, *Aurora Leigh* (56621; four passage links, PDF page fragments dropped) and the Browning–Barrett letters, vol. 1 (16182); chapter 19, both Wilde letters (33689, Stuart Mason's *Art and Morality*, which prints "Mr. Oscar Wilde Again" and the *Daily Chronicle* letter).
- Replaced with Internet Archive library scans (title, date and contributing library read from the item metadata; the cited passage found in the item's text where noted): chapter 06, Engels 1887 (`conditionofworki00enge_0`) and Martineau's Comte, vol. 1, 1896 (`positivephiloso01comtgoog`); chapter 08, *Notes on Nursing*, 1860 (`notesonnursingwh00nigh`, link text now "Primary text (1860 edition)"); chapter 10, Kenyon's *Letters of Elizabeth Barrett Browning*, vol. 1, 1897 (`letterselizabet02browgoog`; the "grandmothers" passage found); chapter 11, Bell's 1898 biography (`christinarossett00belluoft`; the suffrage-letter extracts found; link text now "Primary biography and letter extracts (Bell, 1898)"); chapter 18, *Poems of the Past and the Present*, 1902 (`poemsofpastprese00hardrich`; both "Lausanne" and "V.R. 1819–1901" found) and *Contemporary Review* vol. 49, 1886 (`in.ernet.dli.2015.20977`; "Government by Journalism" found).
- Replaced with Wikisource: chapter 11, Revelation 18 in the King James Bible.
- Unlinked, citation kept, because the sentence describes the specific private copy or no legitimate host matches it: chapter 03, Woolf's 1931 address (open-textbook copy; the essay may still be in copyright in the United States); chapter 07, the University of Washington transcription of Macaulay's Minute (the chapter refers to its numbered paragraphs; the Wikisource text has no paragraph numbers and reads "English in taste"); chapter 10, "Our retained primary text" (a course-reader PDF); chapter 11, the Goblin Market reproduction "retained locally"; chapter 18, the 1915 James text that the sentence describes.

Rendered totals after rule 1: 73,716 words (three link texts gained five words), 201 sections, 127 exercises. A rendered-text diff against the original reviewed `index.html` shows only the header sentence and the changed link texts. `tools/check.py` now fails on any link to the blocked hosts.

Rule 2, source map as HTML: `scripts/build.py` now also writes `source-map.html`. It holds the 64-lecture table (lecture, recording, chapter) and the 11 ledgers rendered from `sources/*-map.md`, with long unspaced ledger tokens allowed to wrap. Chapter links to a ledger now point to `source-map.html#map-<ledger>` in the built reader; the Markdown chapters are unchanged by this. The reader navigation links the map and the GitHub views of `QA.md`, the review report and `source-manifest.json`. Chapter links to their own Markdown source stay.

Final review-hash rebinding: `qa/review-hashes.json` is rebound for 20 of its 22 files. Each keeps its reviewed hash as `reviewed_sha256` and gives the reason in `post_review_change`.

- Chapters 01 and 04: LF only.
- Chapters 02, 03, 06 and 08: rule-1 links.
- Chapter 07: rule-1 link and LF.
- Chapters 12, 13 and 14: private-copy link retargeting.
- Chapter 11: private-copy retargeting and rule-1 links.
- Chapters 15, 16, 17, 20 and 21: private-copy retargeting and LF.
- Chapters 10, 18 and 19: private-copy retargeting, rule-1 links and LF.
- `index.html`: rebuilt.

Chapters 05 and 09 are unchanged. The review report is unchanged, and its `report_sha256` still matches.

The publication checks are `tools/check.py` and `tools/browser_check.py` (see `validation/README.md`). Both passed in a clean extract of the committed tree.
