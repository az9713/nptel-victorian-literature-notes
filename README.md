# Victorian Literature: An Interdisciplinary Introduction

An independent study edition of **Prof. Aruni Mahapatra and Prof. Smita Jha's IIT Roorkee / NPTEL course**, organized into **21 chapters covering all 64 lectures**, with **127 exercises and reasoned solutions** (at least six per chapter), 201 major sections and 73,716 words of rendered text. The notes read the period's literature closely and test each reading against its evidence: the lecture, the primary text and the historical record.

**[Read the notes](https://az9713.github.io/nptel-victorian-literature-notes/)** · **[Lecture and timestamp map](https://az9713.github.io/nptel-victorian-literature-notes/source-map.html)** · [QA record](QA.md) · [Editorial review](qa/review-editorial-2026-11-30.md)

[Source playlist](https://www.youtube.com/playlist?list=PLLy_2iUCG87BCESMxkudtoFv9FKQZid6T) · [NPTEL course page](https://nptel.ac.in/courses/109107601)

[![Preview of the dark-mode lecture reader](assets/preview.png)](https://az9713.github.io/nptel-victorian-literature-notes/)

## What the notes add

The recordings supply the topics and their order. The chapters add defined critical vocabulary, sustained close readings, competing interpretations, and historical checks against primary texts. Each chapter ends with six or seven exercises and reasoned solutions. Exercise types include close reading of a quoted passage, testing an unsupported inference, comparing two readings, checking a historical context, and designing an argument.

Primary checking corrects consequential chronology, plot and attribution instead of inheriting caption errors. Examples recorded in the [QA record](QA.md) include *Aurora Leigh*'s 1856 publication, the complete rescue and storytelling coda of *Goblin Market*, Hardy's "V.R. 1819–1901" dated to January 1901 rather than the 1897 Jubilee, Stoker's 1872 letter to Whitman actually sent in 1876, and the flood mechanism in *The Mill on the Floss*. The reader links 108 caption timestamps; a timestamp points to the related lecture discussion and does not claim that the lecturer presented every added reading.

| Chapter | Topic | Lectures |
|---|---|---|
| 1 | Historical overview: what does "Victorian" explain? | 1 |
| 2 | Authority, self-culture, and empire | 2–5 |
| 3 | *Jane Eyre*: a voice, a livelihood, and things of one's own | 6–10 |
| 4 | Poetry under pressure: grief, deep time, and friendship | 11–14 |
| 5 | Aestheticism: what does a work of art owe its audience? | 15 |
| 6 | *Hard Times* and the measure of a life | 16–21 |
| 7 | Education, empire, and Toru Dutt's sonnet | 22–26 |
| 8 | Mary Seacole and the authority to care | 27–30 |
| 9 | Empire, infrastructure, and access to care | 31–32 |
| 10 | *Aurora Leigh* and the making of a poet | 33–37 |
| 11 | *Goblin Market* and the forms of rescue | 38–41 |
| 12 | Endings, degeneration, and public voices | 42 and 45 |
| 13 | Hardy: work, chance, and the right to refuse | 43–44 |
| 14 | Country, city, labor, and ecological scale | 46–48 |
| 15 | Jekyll, Hyde, and the management of evidence | 49–50 |
| 16 | The city, respectability, and the criminal case | 51–52 |
| 17 | Reading through the senses and the market | 53–54 |
| 18 | The press, celebrity, and the conditions of writing | 55 |
| 19 | *Dorian Gray*: influence, conscience, and the reader's evidence | 56–58 |
| 20 | *Dracula*: borders, secrets, and the archive of a victory | 59–61 |
| 21 | *The Mill on the Floss*: sympathy, extraction, and futures that do not return | 62–64 |

The topical route keeps the recording order visible. Chapter 12 joins two nonconsecutive lectures, 42 and 45. Chapter 19 also reads the Dorian conclusion at the start of Lecture 59 (26–472 seconds); Chapter 20 covers that recording from 472 seconds onward, and the inventory assigns Lecture 59 once, to Chapter 20.

## Source and review limits

The playlist has 65 entries: 64 numbered lectures and one course introduction, which is excluded. An uploader-supplied English caption track was acquired for each of the 64 lectures and read in recording order; no video or audio was downloaded. Uploader supply does not establish human authorship or accuracy. Caption endpoints reach 0.97861–0.99270 of each recording's duration, which does not establish that the captions are internally complete or correct. Slides, board work and audio were not reviewed.

The author agent reviewed its own chapters. A separate AI editorial reviewer, a different agent from the author, then read all 21 chapters and all 127 exercises and made seven located chapter repairs and two source-ledger repairs ([review report](qa/review-editorial-2026-11-30.md)). Its quotation control matched 170 quoted strings: 116 against a retained primary text, 21 against the captions only, and 33 against neither. Of those 33, 31 are the chapters' own constructed claims, questions or labels; 2 are attributions that no retained file holds (a Carlyle quotation and the title of a Schaffer essay) and are not independently verified. The report also lists as unverified the Carlyle location, two rhyme schemes in Chapter 7, and dates outside the retained files. Caption checks were spot-checks at listed spans. Primary checking was selective: the retained-source manifest holds 63 file records (61 distinct source URLs), each with a SHA-256, and records that selected passages were read, not whole works line by line. This is not human specialist certification and not an audiovisual review. The [production workflow](WORKFLOW.md) and the [validation records](validation/README.md) give the details.

This is an independent educational publication, **not affiliated with, endorsed by, or an official publication of NPTEL, IIT Roorkee or the lecturers**. The recordings belong to their creators. Recordings, captions, transcripts, primary texts, criticism and private working material are not redistributed. The chapters link to the sources instead, but only where the rights holder or a recognized open archive (Project Gutenberg, Internet Archive, Wikisource, Standard Ebooks, a library or a publisher) hosts the text; otherwise the citation stands without a link. The file [`sources/primary/retained-manifest.json`](sources/primary/retained-manifest.json) records the URL and SHA-256 of each consulted copy as provenance.

## Read locally

Download the repository ZIP, extract it and open `index.html`. The reader loads no remote scripts, stylesheets, fonts or images, so the text, navigation, coverage table and the lecture and timestamp map (`source-map.html`) work offline. Recordings and external sources need a connection. Each chapter links to its editable Markdown source in `chapters/`.

Rebuild and verify the public edition with Python 3.13:

```text
python -m pip install -r requirements.txt
python scripts/build.py
python tools/check.py
python -m playwright install chromium
python tools/browser_check.py
```

The build uses only public files: without the private captions, `scripts/build.py` reads the lecture list from `source-manifest.json`. `tools/check.py` rebuilds into a temporary copy and compares the output byte for byte. GitHub Pages deploys the checked committed tree through GitHub Actions. Prepared 30 November 2026.
