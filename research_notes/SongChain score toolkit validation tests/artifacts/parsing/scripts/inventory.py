"""Inventory MusicXML files: extract <encoding><software> and classify exporter.

Usage: python -I inventory.py OUT_CSV ROOT [ROOT ...]
Reads files as data only (zip + XML header scan, no entity resolution).
"""

import csv
import re
import sys
import zipfile
from pathlib import Path

EXTS = {".xml", ".musicxml", ".mxl"}
SOFT_RE = re.compile(rb"<software>(.*?)</software>", re.S)
DATE_RE = re.compile(rb"<encoding-date>(.*?)</encoding-date>", re.S)


def to_utf8(raw: bytes) -> bytes:
    # Dolet for Sibelius writes UTF-16 with a BOM
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "replace").encode("utf-8")
    return raw


def head_bytes(path: Path) -> bytes:
    return to_utf8(_head_bytes(path))


def _head_bytes(path: Path) -> bytes:
    if path.suffix.lower() == ".mxl":
        with zipfile.ZipFile(path) as z:
            names = [
                n
                for n in z.namelist()
                if n.lower().endswith((".xml", ".musicxml"))
                and not n.startswith("META-INF")
            ]
            if not names:
                return b""
            with z.open(names[0]) as f:
                return f.read(40000)
    with open(path, "rb") as f:
        return f.read(40000)


def classify(soft: str) -> str:
    s = soft.lower()
    if "sibelius" in s and "dolet" in s and "not from dolet" not in s:
        return "Sibelius (Dolet plug-in)"
    for key, label in [
        ("dorico", "Dorico"),
        ("sibelius", "Sibelius"),
        ("finale", "Finale"),
        ("music21", "music21"),
        ("musescore 4", "MuseScore 4"),
        ("musescore 3", "MuseScore 3"),
        ("musescore 2", "MuseScore 2"),
        ("musescore 1", "MuseScore 1"),
        ("musescore", "MuseScore"),
        ("noteflight", "Noteflight"),
        ("flat", "Flat"),
        ("guitar pro", "Guitar Pro"),
        ("notion", "Notion"),
        ("capella", "capella"),
        ("lilypond", "LilyPond"),
        ("music21", "music21"),
        ("audiveris", "Audiveris"),
        ("smartscore", "SmartScore"),
        ("photoscore", "PhotoScore"),
        ("encore", "Encore"),
        ("frescobaldi", "Frescobaldi"),
    ]:
        if key in s:
            return label
    return "Other" if soft else "Unknown"


def main() -> None:
    out = sys.argv[1]
    rows = []
    for root in sys.argv[2:]:
        for p in sorted(Path(root).rglob("*")):
            if p.suffix.lower() not in EXTS or "/.git/" in str(p):
                continue
            try:
                data = head_bytes(p)
            except Exception as e:  # noqa: BLE001
                rows.append([str(p), "ERR", repr(e), ""])
                continue
            if b"score-partwise" not in data and b"score-timewise" not in data:
                continue
            softs = [
                s.decode("utf-8", "replace").strip() for s in SOFT_RE.findall(data)
            ]
            date = DATE_RE.search(data)
            soft = " | ".join(softs)
            rows.append(
                [
                    str(p),
                    classify(soft),
                    soft,
                    date.group(1).decode() if date else "",
                ]
            )
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["path", "exporter", "software", "encoding_date"])
        w.writerows(rows)
    from collections import Counter

    for k, v in Counter(r[1] for r in rows).most_common():
        print(v, k)


if __name__ == "__main__":
    main()
