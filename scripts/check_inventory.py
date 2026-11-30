"""Verify the course's local provenance, module coverage, and offline reader."""
import hashlib
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit, parse_qs

from bs4 import BeautifulSoup
import markdown

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "source-manifest.json").read_text(encoding="utf-8"))
modules = json.loads((ROOT / "modules.json").read_text(encoding="utf-8"))
status = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
# Raw captions, normalized segments and primary copies are private and absent from
# the public repository. Without them, the hash checks are skipped and no record is written.
PRIVATE = (ROOT / "sources" / "playlist.json").exists()
assert len(manifest["lectures"]) == 64
assert [x["lecture"] for x in manifest["lectures"]] == list(range(1, 65))
assert len({x["video_id"] for x in manifest["lectures"]}) == 64
if PRIVATE:
    for lecture in manifest["lectures"]:
        path = ROOT / lecture["preferred_track"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == lecture["track_sha256"]
        segments = json.loads((ROOT / lecture["normalized_segments"]).read_text(encoding="utf-8"))
        assert segments and all(x["end"] >= x["start"] >= 0 for x in segments)
        assert all(b["start"] >= a["start"] for a, b in zip(segments, segments[1:]))
    primary_manifest = json.loads((ROOT / "sources/primary/retained-manifest.json").read_text(encoding="utf-8"))
    for source in primary_manifest["retained"]:
        primary_path = ROOT / "sources/primary" / source["file"]
        assert primary_path.is_file(), source["file"]
        assert hashlib.sha256(primary_path.read_bytes()).hexdigest() == source["sha256"], source["file"]
else:
    primary_manifest = None
covered = [n for module in modules for n in module["lectures"]]
assert len(covered) == len(set(covered))
assert sorted(covered) == status["drafted_lectures"]
assert set(status["reviewed_lectures"]) <= set(covered)
for module in modules:
    chapter = ROOT / "chapters" / module["file"]
    assert chapter.exists()
    fragment = BeautifulSoup(markdown.markdown(chapter.read_text(encoding="utf-8")), "html.parser")
    for anchor in fragment.select("a[href]"):
        reference = urlsplit(anchor["href"])
        if not reference.scheme and not reference.netloc and reference.path:
            assert (chapter.parent / unquote(reference.path)).resolve().exists(), anchor["href"]
soup = BeautifulSoup((ROOT / "index.html").read_text(encoding="utf-8"), "html.parser")
assert len(soup.find_all("article")) == len(modules)
for tag in soup.select("script[src],link[href],img[src]"):
    ref = tag.get("src") or tag.get("href")
    assert not urlsplit(ref).scheme, f"Remote runtime dependency: {ref}"
for anchor in soup.select("a[href]"):
    ref = anchor["href"]
    url = urlsplit(ref)
    if url.netloc == "www.youtube.com" and "t" in parse_qs(url.query):
        params = parse_qs(url.query)
        row = next(x for x in manifest["lectures"] if x["video_id"] == params["v"][0])
        assert 0 <= float(params["t"][0].rstrip("s")) < row["duration_seconds"], ref
    if url.scheme or url.netloc:
        continue
    target = (ROOT / unquote(url.path)).resolve() if url.path else ROOT / "index.html"
    assert target.exists(), f"Missing local reference: {ref}"
    if target == ROOT / "index.html" and url.fragment:
        assert soup.find(id=unquote(url.fragment)), f"Missing fragment: {ref}"
media_suffixes = {".mp4", ".webm", ".mkv", ".mov", ".avi", ".mp3", ".m4a", ".wav"}
assert not [x for x in ROOT.rglob("*") if x.suffix.lower() in media_suffixes]
report = {
    "caption_tracks": 64,
    "sha256_checks": 64,
    "ordered_segment_tracks": 64,
    "retained_primary_sha256_checks": len(primary_manifest["retained"]) if PRIVATE else 0,
    "modules": len(modules),
    "covered_lectures": sorted(covered),
    "local_references": "passed",
    "markdown_relative_references": "passed",
    "timestamp_targets": "known course video and within recording duration",
    "offline_runtime": "no remote script, style, or image dependencies",
    "remaining_media": 0,
}
if PRIVATE:
    (ROOT / "qa" / "inventory.json").write_text(json.dumps(report, indent=2), encoding="utf-8", newline="\n")
else:
    report.update(caption_tracks=0, sha256_checks=0, ordered_segment_tracks=0,
                  private_evidence="absent: caption and primary hash checks skipped; qa/inventory.json not rewritten")
print(json.dumps(report, indent=2))
