"""Build a local, offline literary reader and source coverage inventory."""
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import markdown
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
# QA and review records are Markdown/JSON; GitHub renders them, Pages serves them as plain text.
BLOB = "https://github.com/az9713/nptel-victorian-literature-notes/blob/main/"
NAV = ('<nav><a href="source-map.html">Lecture and timestamp map</a> · '
       f'<a href="{BLOB}QA.md">QA record</a> · '
       f'<a href="{BLOB}qa/review-editorial-2026-11-30.md">Editorial review</a> · '
       f'<a href="{BLOB}source-manifest.json">Source manifest</a></nav>')


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")


def main():
    # Private acquisition inputs (raw captions, metadata) are not published.
    # Without them, the committed source-manifest.json supplies the rows.
    if (SOURCES / "playlist.json").exists():
        entries = read_json(SOURCES / "playlist.json")["entries"][1:]
        rows = []
        for number, entry in enumerate(entries, 1):
            video_id = entry["id"]
            info = read_json(SOURCES / f"{video_id}.info.json")
            tracks = sorted(SOURCES.glob(f"{video_id}.en-*.json3"))
            preferred = tracks[0] if tracks else SOURCES / f"{video_id}.en.json3"
            raw = read_json(preferred)
            segments = []
            for event in raw.get("events", []):
                text = "".join(x.get("utf8", "") for x in event.get("segs", []))
                if text.strip():
                    segments.append({
                        "start": event.get("tStartMs", 0) / 1000,
                        "end": (event.get("tStartMs", 0)
                                + event.get("dDurationMs", 0)) / 1000,
                        "text": text.strip(),
                    })
            normalized = SOURCES / f"lecture{number:02d}_segments.json"
            dump(normalized, segments)
            duration = info.get("duration")
            endpoint = max(x["end"] for x in segments)
            name = info["title"]
            rows.append({
                "lecture": number,
                "title": name,
                "video_id": video_id,
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "uploader": info.get("uploader"),
                "upload_date": info.get("upload_date"),
                "duration_seconds": duration,
                "preferred_track": preferred.relative_to(ROOT).as_posix(),
                "track_class": "uploader_supplied" if tracks else "automatic",
                "authorship_note": "Uploader-supplied does not prove human authorship.",
                "track_sha256": hashlib.sha256(preferred.read_bytes()).hexdigest(),
                "segments": len(segments),
                "caption_end_seconds": endpoint,
                "endpoint_fraction": round(endpoint / duration, 5),
                "coverage_note": "Endpoint is not an audit of internal omissions.",
                "normalized_segments": normalized.relative_to(ROOT).as_posix(),
            })
        dump(ROOT / "source-manifest.json", {
            "title": "Victorian Literature: An Interdisciplinary Introduction",
            "course_url": "https://nptel.ac.in/courses/109107601",
            "playlist_url": "https://www.youtube.com/playlist?list=PLLy_2iUCG87BCESMxkudtoFv9FKQZid6T",
            "lecturers": ["Aruni Mahapatra", "Smita Jha"],
            "course_intro_excluded": "R9mS10KI4VQ",
            "lecture_count": len(rows),
            "lectures": rows,
        })
    else:
        rows = read_json(ROOT / "source-manifest.json")["lectures"]
    modules = read_json(ROOT / "modules.json")
    chapters = [ROOT / "chapters" / x["file"] for x in modules]
    drafted = sorted({n for module in modules for n in module["lectures"]})
    reviewed = sorted({n for module in modules if module["self_reviewed"] for n in module["lectures"]})
    complete = drafted == reviewed == list(range(1, len(rows) + 1))
    dump(ROOT / "status.json", {
        "title": "Victorian Literature: An Interdisciplinary Introduction",
        "lecture_count": len(rows),
        "acquired_count": len(rows),
        "drafted_lectures": drafted,
        "reviewed_lectures": reviewed,
        "review_type": "separate_ai_editorial_review",
        "reader": "index.html",
        "status": "complete" if complete else "in_progress",
        "limitations": [
            ("All lectures are covered in cohesive chapters; lecture 59's Dorian conclusion is cross-mapped to chapter 19."
             if complete else "Only listed drafted chapters have been authored; other lectures have source records only."),
            "Assistant self-review was followed by a separate AI editorial review on 2026-11-30 (qa/review-editorial-2026-11-30.md); this is not human specialist certification.",
            "No full audiovisual review has been completed.",
            "Caption endpoint coverage does not establish complete or correct transcription.",
        ],
    })
    # Base style of the rigorous-explainer template, bundled in the repository.
    style = (ROOT / "scripts" / "reader-base.css").read_text(encoding="utf-8")
    style += """
      :root{color-scheme:dark;--fg:#e6e0d7;--muted:#b5ada1;--accent:#dbb87b;
        --rule:#4e4942;--box:#242321}body{background:#141617;max-width:62rem}
      a{color:#9fd3e5}a:focus-visible,button:focus-visible{outline:3px solid #d6ad62}
      .proof{color:var(--fg)}code,pre,.toc{background:#242321}
      td,th{overflow-wrap:anywhere}.tablewrap{overflow-x:auto}
      nav{padding:1rem 0}article{padding-top:1rem;border-top:1px solid var(--rule)}
      .status{padding:1rem;background:#29241a;border-left:4px solid #d6ad62}
      h2 a,h3 a{font-size:.85em}h1{margin-top:1.5rem}
      @media(max-width:550px){body{padding:0 1rem 4rem;margin:1rem auto}
        h1{font-size:1.65rem}table{font-size:.82rem}}
    """
    parts = [NAV,
             '<header><p>Independent study notes · IIT Roorkee / NPTEL</p>'
             '<h1>Victorian Literature</h1><p>An interdisciplinary introduction</p>'
             '<p class="status">' + ('Complete local study set. ' if complete else 'Work in progress. ') +
             f'{len(drafted)} of {len(rows)} lectures covered in {len(modules)} drafted modules. '
             'All 64 source caption tracks were read; captions are not redistributed. ' +
             ('Review is assistant self-review followed by a separate AI editorial review, with selected primary verification; no full audiovisual review or human specialist certification is claimed.</p></header>'
              if complete else 'Source acquisition is not completed lecture coverage.</p></header>'),
             '<nav aria-label="Modules"><h2 id="course-index">Read the notes</h2><ul>']
    for i, (module, path) in enumerate(zip(modules, chapters), 1):
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        span = ', '.join(str(x) for x in module["lectures"])
        parts.append(f'<li><a href="#module-{i:02d}">{html.escape(title)}</a> '
                     f'<small>Lectures {span}</small></li>')
    parts.append('</ul></nav><details id="coverage"><summary>All 64 lectures: source and writing coverage</summary>'
                 '<div class="tablewrap"><table><thead><tr><th>Lecture</th>'
                 '<th>Source recording</th><th>Notes</th></tr></thead><tbody>')
    for row in rows:
        number = row["lecture"]
        name = html.escape(row["title"])
        module_index = next((i for i, m in enumerate(modules, 1) if number in m["lectures"]), None)
        link = f'<a href="#module-{module_index:02d}">Read module {module_index}</a>' if module_index else 'Source acquired; notes pending'
        parts.append(f'<tr><td>{number}</td><td><a href="{row["url"]}">{name}</a></td><td>{link}</td></tr>')
    parts.append('</tbody></table></div></details>')
    audit = []
    for module, path in zip(modules, chapters):
        number = int(path.name[:2])
        text = path.read_text(encoding="utf-8")
        fragment = markdown.markdown(text, extensions=["tables", "fenced_code", "toc"])
        soup = BeautifulSoup(fragment, "html.parser")
        for element in soup.find_all(id=True):
            element["id"] = f'm{number:02d}-' + element["id"]
        for anchor in soup.find_all("a", href=True):
            if anchor["href"].startswith("#"):
                anchor["href"] = f'#m{number:02d}-' + anchor["href"][1:]
            else:
                reference = urlsplit(anchor["href"])
                if reference.path and not reference.scheme and not reference.netloc:
                    target = (path.parent / reference.path).resolve()
                    relative = target.relative_to(ROOT).as_posix()
                    if relative.startswith("sources/") and relative.endswith("-map.md"):
                        # Source ledgers are rendered into source-map.html.
                        anchor["href"] = f"source-map.html#map-{target.stem}"
                    else:
                        anchor["href"] = urlunsplit(("", "", relative, reference.query, reference.fragment))
        fragment = str(soup)
        words = len(re.findall(r"\b[\w’'-]+\b", soup.get_text()))
        links = [a["href"] for a in soup.find_all("a", href=True)]
        audit.append({
            "module": number, "lectures": module["lectures"], "words": words,
            "major_sections": len(soup.find_all("h2")),
            "timestamp_links": sum("&t=" in x for x in links),
            "external_links": sum(x.startswith("https://") for x in links),
            "worked_exercises": len(soup.find_all("h3")),
        })
        parts.append(f'<article id="module-{number:02d}">{fragment}'
                     f'<p><a href="{path.relative_to(ROOT).as_posix()}">Markdown source</a>'
                     ' · <a href="#course-index">Course index</a></p></article>')
    doc = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
    doc += '<meta name="viewport" content="width=device-width,initial-scale=1">'
    doc += '<title>Victorian Literature — lecture notes</title>'
    doc += f'<style>{style}</style></head><body><main>{"".join(parts)}</main></body></html>'
    (ROOT / "index.html").write_text(doc, encoding="utf-8", newline="\n")
    dump(ROOT / "parity-audit.json", audit)
    build_source_map(style, rows, modules)
    print(f"Built {len(chapters)} chapters; {len(rows)} caption tracks indexed.")


def build_source_map(style, rows, modules):
    """Render the lecture table and the authored source ledgers as one HTML page."""
    ledgers = sorted(SOURCES.glob("*-map.md"))
    parts = [NAV.replace('<a href="source-map.html">Lecture and timestamp map</a>',
                         '<a href="index.html">Read the notes</a>'),
             '<header><p>Independent study notes · IIT Roorkee / NPTEL</p>'
             '<h1>Victorian Literature: lecture and timestamp map</h1>'
             '<p class="status">Each lecture is assigned to one chapter. The ledgers below map caption spans, '
             'in seconds, to chapter sections and record caption defects, corrections and access limits. '
             'A caption location is not audiovisual confirmation. Captions and primary-text copies are not '
             'redistributed.</p></header>',
             '<nav aria-label="Ledgers"><h2 id="ledgers">Source ledgers</h2><ul>']
    for path in ledgers:
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        parts.append(f'<li><a href="#map-{path.stem}">{html.escape(title)}</a></li>')
    parts.append('</ul></nav><h2 id="lectures">All 64 lectures</h2><div class="tablewrap"><table>'
                 '<thead><tr><th>Lecture</th><th>Recording</th><th>Chapter</th></tr></thead><tbody>')
    for row in rows:
        number = row["lecture"]
        module_index = next(i for i, m in enumerate(modules, 1) if number in m["lectures"])
        parts.append(f'<tr><td>{number}</td><td><a href="{row["url"]}">{html.escape(row["title"])}</a></td>'
                     f'<td><a href="index.html#module-{module_index:02d}">Chapter {module_index}</a></td></tr>')
    parts.append('</tbody></table></div>')
    for path in ledgers:
        soup = BeautifulSoup(markdown.markdown(path.read_text(encoding="utf-8"),
                                               extensions=["tables", "fenced_code", "toc"]), "html.parser")
        for element in soup.find_all(id=True):
            element["id"] = f'{path.stem}-' + element["id"]
        for anchor in soup.find_all("a", href=True):
            reference = urlsplit(anchor["href"])
            if anchor["href"].startswith("#"):
                anchor["href"] = f'#{path.stem}-' + anchor["href"][1:]
            elif reference.path and not reference.scheme and not reference.netloc:
                target = (path.parent / reference.path).resolve().relative_to(ROOT).as_posix()
                anchor["href"] = BLOB + target
        for table in soup.find_all("table"):
            table.wrap(soup.new_tag("div", attrs={"class": "tablewrap"}))
        parts.append(f'<article id="map-{path.stem}">{soup}'
                     f'<p><a href="{BLOB}{path.relative_to(ROOT).as_posix()}">Markdown source</a>'
                     ' · <a href="#ledgers">Ledger index</a></p></article>')
    doc = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
    doc += '<meta name="viewport" content="width=device-width,initial-scale=1">'
    doc += '<title>Victorian Literature — lecture and timestamp map</title>'
    # Ledger lines contain long unspaced tokens (timestamps, references); let them wrap.
    style += 'main{overflow-wrap:anywhere}'
    doc += f'<style>{style}</style></head><body><main>{"".join(parts)}</main></body></html>'
    (ROOT / "source-map.html").write_text(doc, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
