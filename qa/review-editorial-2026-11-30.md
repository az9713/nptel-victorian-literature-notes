# Separate editorial review: chapters 01–21

Date: 30 November 2026. Scope: separate AI editorial pass; not human specialist certification.

## Verdict

Yes, after the localized repairs recorded below. A reader new to Victorian studies can follow each chapter's argument, check its quotations against the retained texts, and work the 127 exercises from the chapter text. The chapters keep three kinds of claim apart: what a lecture says, what a primary text says, and what the chapter constructs for teaching. No unresolved blocking defect was found within this review's scope.

The review found seven defects in the chapters and two matching errors in the source ledgers. All of them are repaired:

- one factual error in a new exercise solution;
- one wrong title;
- one imprecise age;
- two quotations that join separated words as if they were continuous;
- two text faults.

This review was made by a different AI agent from the author. It is not independent human expert review, and it is not a complete audiovisual review.

## Scope and evidence

**Division of the reading.**

- This reviewer used three read-only helper readers, forked from this review session. They read the 21 chapters in full, in three groups: chapters 01–07, 08–14 and 15–21.
- Each helper read every section, exercise and solution. Each helper reported candidate defects with file:line, the exact original text and the evidence file.
- The helpers reported six candidate defects. This reviewer checked each one against its source before any edit and accepted all six. The helpers also gave three notes that they themselves marked as not defects (see "Checked and not repaired").
- This reviewer found the seventh defect (repair 7) during the quotation control.
- This reviewer read these parts directly: all 22 exercises added on 30 November 2026, the route statements of chapters 12, 19 and 20, and every repaired passage.

**Standard applied.** This review used the five-part standard of the science-editor skill, adapted to literary and historical claims:

1. A precise statement.
2. Each critical term defined.
3. Evidence quoted or cited accurately.
4. The limit of the claim stated.
5. A tie to a specific text, passage or record.

**Quotation control, all chapters.** A script extracted every curly-quoted and straight-quoted string from the 21 chapters. It matched each string against the retained texts in `sources/primary/` and the 64 normalized caption files. Where a quotation has an ellipsis, the script matched each fragment separately.

| Strings | Before the repairs | After the repairs |
|---|---|---|
| All quoted strings | 168 | 170 |
| Match a primary text | 113 | 116 |
| Match captions only | 19 | 21 |
| Match neither | 36 | 33 |

The figures below are the final ones.

- **116 strings match a primary text.** For each substantive quotation, the matched file is the work that the sentence names:
  - *Jane Eyre*, *Hard Times*, the Macaulay Minute and *Aurora Leigh*;
  - Bell's Rossetti biography, *Recessional* and *Far from the Madding Crowd*;
  - the *Origin*, *Jekyll and Hyde*, James's *Principles* chapter and *Lausanne*;
  - the Stead and Stoker texts, and *Middlemarch* ("mine of truth").
  
  The one- and two-word matches are scare quotes or titles, not quotations.
- **21 strings match captions only.**
  - Each is a title, a phrase that the chapter assigns to the lecture, or a caption misreading that the chapter names as such. One example is "a theist" at L37, against the primary "Atheist".
  - Two of the 21 are repaired strings: "rotary steam press" with "the 1820s" (repair 7), and "The Tyranny of the Modern Novel" (repair 5).
- **33 strings match neither.**
  - 31 are not quotations of any source. They are invented student claims, summaries or timeline entries that the chapters set up for correction, the chapters' own questions, or labels for a reading or a category.
  - This reviewer read each of the 31 strings. The helpers read the chapters around them. This reviewer also opened the full lines of the four least obvious: 01:75 "peaceful reform", 11:111 "only conservative" / "secretly wholly subversive", 12:107 "cheap newspapers democratized knowledge" and 20:49 "foreign person entering England".
  - 2 are real attributions that no retained file holds: "Close thy Byron; open thy Goethe", given as Carlyle's *Sartor Resartus*, Book II, chapter IX; and "A Wilde Desire Took Me", given as the title of Schaffer's essay.
  - L60 at 704–725 s cites Schaffer's essay in *ELH* and its 1994 date. The caption at 683–700 s dates Stoker's censorship demand to 1912. `chapters/20-…md:101–103` already corrects this to the retained 1908 essay.

**Dates, names and route.**

- Dates and names were checked against the source ledgers (`sources/lecture01-map.md` to `sources/lectures55-64-map.md`) and the retained texts. No date was repaired from memory.
- These sources give the same route: chapters 12, 19 and 20, `modules.json` and `sources/lectures55-64-map.md:11`.
- Chapter 12 (lines 3–5) states that it joins L42 and L45, which are not consecutive, and it states the recording order. Its claims about the laureate, *Punch* and the press are in the L42 captions. Its claims about the definition of the period and the Gothic are in L45.
- The L59 split was confirmed in `sources/lecture59_segments.json`:
  - The Dorian conclusion ends with the segment at 465.7–471.6 s.
  - The segment "Now, as we transition from this novel to another one…" starts at 471.7 s.
  - Chapter 19 (line 7) and chapter 20 (line 7) both give 07:52 (472 s). Both say that the inventory assigns L59 once, to chapter 20.

**Caption spans checked (lecture, seconds).** These are spot-checks, not a complete caption audit.

| Chapter | Spans |
|---|---|
| 01 | L1 95–129; 694–1076; 1596–1653 |
| 02 | L2 1402–1446; L5 297–465 |
| 03 | L7 405–436; L8 480–506; L10 535–563 |
| 04 | L11 520–630; L11 1393–1405; L13 859–887; L13 1095–1222; L14 469–496 |
| 05 | L15 471–493; L15 903–988 |
| 06 | L16 705–736; L19 69–99; L19 996–1019 |
| 07 | L22 1185–1232; L24 581–607; L26 795–826 |
| 08 | L28 670–735; L30 368–433 |
| 09 | L31 745–800; L31 1096–1112; L32 1009–1064 |
| 10 | L35 507–557; L37 816–866 |
| 11 | L39 917–987; L41 1751–1796 |
| 12 | L42 1109–1154; L45 156–196; L45 1586–1626 |
| 13 | L43 298–338; L44 1115–1155; L44 1531–1566 |
| 14 | L46 401–441; L47 344–379; L48 513–553 |
| 15 | L49 421–481; L49 735–795; L50 987–1047 |
| 16 | L51 198–248; L52 1045–1105 |
| 17 | L53 40.7–51.8; L53 1100–1140; L54 798–848 |
| 18 | L55 109–149; L55 804–834; L55 1086–1111; L55 1557–1606 |
| 19 | L56 763–793; L58 436–466; L59 244–274; L59 430–520 |
| 20 | L59 472–502; L60 97–127; L60 683–725; L60 935–960; L61 767–797 |
| 21 | L62 1216–1251; L63 569–594; L63 1248–1364; L64 1521–1610 |

**References opened.**

- Retained texts in `sources/primary/`:
  - jane-eyre.html, macaulay-minute.txt, dutt-baugmaree.html, seacole-adventures.txt, aurora-leigh.txt;
  - bell-rossetti-biography.txt (lines 7070–7105), hardy-madding.txt, middlemarch.txt, darwin-origin-1859.txt, stevenson-jekyll.txt;
  - james-sensation.txt, hardy-lausanne.txt, hardy-vr-1901.txt, wilde-dorian-1891.txt;
  - wilde-letter-mr-oscar-wilde-again.txt, wilde-letter-dorian-gray.txt;
  - stoker-dracula.txt, stoker-whitman-letters.txt, eliot-mill-floss.txt and wilde-earnest.html.
- Outside sources: one helper opened two web pages to confirm the Hannigan title and periodical: <https://ricardiana0.tripod.com/vr/bibliographies.html> and the Routledge Historical Resources entry for the *Westminster Review*, volume 143 (1895). Repair 5 depends only on the L55 caption, so it adds no date from these pages.
- These checks support the specific points named. They are not a full audit of those works.

**Not independently verified.** No source was opened for the items below. Nothing in the retained material conflicts with them.

- The Carlyle location (*Sartor Resartus* II.ix).
- The exact Schaffer title. The L60 caption gives only *ELH* and 1994.
- The Wordsworth and Barrett Browning rhyme schemes in chapter 07. A helper confirmed them from recall, not from a retained file.
- Dates outside the retained files, for example Newcomen 1712, the stages of the Education Acts, the March 2024 Anthropocene decision and Bell's *Art* of 1914.

## Located repairs

### 1. Chapter 04, Exercise 6: two "sides" from different occasions shown as one event

Location: `chapters/04-poetry-time-and-friendship.md:136`.

Original passage:

> The lecture's examples fit both sides: a Nottingham report anticipating demand for black lace, and drapers complaining that stock bought in advance became unsaleable. The argument can therefore claim that the same national event redistributed income between trades.

The evidence is in L13:

- The black-lace report is tied to "the death of Wellington" (859–878 s).
- The linen-draper's letter is tied to George IV's illness (1103–1131 s).
- The Drapers' Chamber letter is tied to Victoria's death on 22 January 1901 (1195–1222 s).

The examples come from three occasions. They do not show one event that causes both a gain and a loss. This exercise was added on 30 November 2026.

Applied replacement:

> The lecture's examples fit both sides, but they come from different occasions: a Nottingham report on the death of Wellington anticipating demand for black lace, and drapers complaining, at George IV's illness and at Victoria's death in 1901, that stock bought in advance would not sell. The argument can therefore claim that declared mourning redistributed demand between trades. To claim that one national event produced both the gain and the loss, it needs evidence of both effects from that same occasion.

The new text adds no year that the captions do not give.

### 2. Chapter 07: an elided Macaulay phrase shown as continuous

Location: `chapters/07-education-empire-and-toru-dutts-sonnet.md:61`.

Original: "Calling Dutt “English in intellect” because she writes an English sonnet…"

The evidence is `sources/primary/macaulay-minute.txt:308`, which reads "English in tastes, in opinions, in morals and in intellect." The words "English in intellect" do not occur together in the Minute.

Applied replacement: "Calling Dutt “English … in intellect,” in the Minute's phrase, because she writes an English sonnet…"

### 3. Chapter 10: Aurora's age at her mother's death

Location: `chapters/10-aurora-leigh-and-the-making-of-a-poet.md:100`.

Original: "Her mother's death is placed when Aurora was nearly four."

The evidence is `sources/primary/aurora-leigh.txt:86`, "When scarcely I was four years old", and line 152, "Unmothered little child of four years old". The poem makes her four, not younger than four.

Applied replacement: "Her mother's death is placed when Aurora was four: “When scarcely I was four years old.”"

The replacement quotes the line, so that the reader can judge "scarcely" directly. It adds no inference about a birthday.

The ledger had the same error at `sources/lectures33-37-map.md:28`: "Mother dies when Aurora nearly four;". It now reads "Mother dies when Aurora is four (“When scarcely I was four years old”);".

### 4. Chapter 16: citation sentence without a verb

Location: `chapters/16-the-city-respectability-and-the-criminal-case.md:25`.

Original: "[Parliament's sexual-regulation history](…) and the [1886 repeal statute](…)." The sentence has no verb.

Applied replacement: "See [Parliament's sexual-regulation history](…) and the [1886 repeal statute](…)." The links are unchanged.

### 5. Chapter 18: wrong title for Hannigan's essay

Location: `chapters/18-the-press-celebrity-and-the-conditions-of-writing.md:59`.

Original: "The lecture also cites a hostile response associated with D. F. Hannigan's “The Tyranny of the Novel.”"

The evidence is the L55 caption at 1097.6–1102.3 s: "Writing in the Westminster Review on The Tyranny of the Modern Novel, D.F. Hannigan…". The chapter gave a different title from the lecture that it reports.

Applied replacement: "…D. F. Hannigan's “The Tyranny of the Modern Novel” in the *Westminster Review*."

The ledger had the same wrong title at `sources/lectures55-64-map.md:24`. It now reads "Hannigan's hostile Tyranny of the Modern Novel (Westminster Review; caption 1097–1102);".

### 6. Chapter 20: article error

Location: `chapters/20-dracula-borders-secrets-and-the-archive-of-victory.md:63`.

Original: "reduced to an timeless racial contest". Applied replacement: "reduced to a timeless racial contest".

### 7. Chapter 01: a caption claim condensed into one continuous quotation

Location: `chapters/01-historical-overview.md:95`.

Original: "It is misleading to treat “the rotary steam press in the 1820s” as one precisely dated invention…"

The evidence is the L1 caption:

- At 1632.1–1638.9 s it reads "Now, in the 1820s, a key change happened…".
- At 1639.8–1642.3 s it reads "machine-made paper and the rotary steam press."

The quoted words do not occur together. The chapter's correction is sound: steam printing at *The Times* in 1814 came before the 1820s.

Applied replacement: "It is misleading to treat the recording's “rotary steam press,” placed in “the 1820s,” as one precisely dated invention…"

## Checked and not repaired

The helpers themselves marked these three items as not defects. This reviewer agrees with each.

- **Chapter 11, Exercise 6 ("declined the petition").**
  - Bell's extract (`bell-rossetti-biography.txt:7070–7105`) does not mention a petition.
  - L39 at 934–959 s says that Rossetti "declined to sign a petition" from Augusta Webster, so the lecture supports the petition detail.
  - The exercise also states that Bell prints extracts and that the full letters were not checked.
- **Chapter 02, Exercise 5 (Mill's recovery).** The exercise names "Wordsworth's poetry and other relationships" and omits Marmontel. The text is incomplete, but no statement in it is false.
- **Chapter 21 ("Armstrong's 1902 address").** The chapter does not give the speaker's first name. This is a clarity preference, not a defect.

## The 22 new exercises

This reviewer read all 22 exercises added on 30 November 2026:

- chapters 01–04, Exercises 5–6;
- chapter 05, Exercises 4–6;
- chapters 06, 07, 09 and 11–18, Exercise 6.

For each exercise:

- The prompt can be answered from its chapter and lecture.
- The solution answers its own prompt and states the limit of its claim.
- The quotations match the named primary text.

The matched passages include *Jane Eyre* chapters XII and XXIV, the 1891 Preface, *Hard Times* I.5, Macaulay paragraph 10, the Darwin clover chain in *Origin* chapter III, the three Hyde-deformity passages, James 1890 and *Lausanne*.

One factual defect was found, in chapter 04, Exercise 6 (repair 1).

## Builds and checks after the repairs

The build and both checks ran twice. The first round ran after repairs 1–6. The second round ran after repair 7 and the revised wording of repair 3. Both rounds passed. The final round:

- `python -X utf8 scripts/build.py`: passed. 21 chapters, 64 caption tracks.
- `python -X utf8 scripts/check_inventory.py`: passed. Track and primary hashes, unique coverage of L1–64, local references, timestamp bounds, offline runtime, zero media.
- `python -X utf8 scripts/check_reader.py`: passed (exit 0) at 1440 and 390 px. 21 articles, 201 headings. No overflow, duplicate IDs, missing anchors, math errors or stray dollars. No Playwright timeout occurred.
- Rendered text: `parity-audit.json` now gives 73,711 words (previously 73,650), 201 major sections and 127 exercises.
- The text of each repair is in `index.html`. The new review sentence is in the reader header.

`scripts/build.py` writes `status.json` and the reader header on every build, so this review changed its literal strings:

- `review_type` is now `separate_ai_editorial_review`.
- The limitations now name this review and keep "No full audiovisual review has been completed."
- `status` remains `complete`.

Because the change is in `build.py`, it survives a rebuild.

## Remaining limits

- This is a separate AI editorial review. It is not human specialist certification.
- No audio, video, slides or boards were inspected. The caption checks were spot-checks at the spans listed, not a complete caption audit.
- The review also edited files outside the chapters:
  - `scripts/build.py` (status strings);
  - `README.md` (word total and review sentence);
  - the two ledger lines named in repairs 3 and 5.
- Quotation control covers quoted strings only. Paraphrase and italic phrase-level references were judged by reading, not by script.
- The facts that the retained files do not cover are not independently verified. They are listed in "Scope and evidence".
- `qa/static-checks.json` and `qa/visual-review.json` were not regenerated. Their generator is not in `scripts/`. This review changed no heading or layout. Repair 4 adds the word "See" before two existing links and does not change either link target.
- `qa/review-hashes.json` holds the hashes of the final chapter files, `index.html` and this report.
