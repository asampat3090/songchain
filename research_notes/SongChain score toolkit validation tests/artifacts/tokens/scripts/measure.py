"""Count chars / bytes / tokens for every converted file; write results/token_counts.csv
and print a summary table.

Usage: python -I measure.py <tokens_dir>
Tokenizers: tiktoken o200k_base (headline) and cl100k_base. (No ANTHROPIC_API_KEY was set.)
"""

import csv
import json
import statistics as st
import sys
from pathlib import Path

import tiktoken

T = Path(sys.argv[1])
FORMATS = [
    ("musicxml_raw", "musicxml"), ("musicxml_stripped", "musicxml"), ("musicxml_min", "musicxml"),
    ("mei_vrv", "mei"), ("mei_c21", "mei"), ("lilypond_m21", "ly"),
    ("kern_c21", "krn"), ("kern_vrv", "krn"), ("abc_xml2abc", "abc"), ("abc_c21", "abc"),
    ("miditext", "txt"), ("events_json_verbose", "json"), ("sc_compact", "json"),
]
ENC = {name: tiktoken.get_encoding(name) for name in ("o200k_base", "cl100k_base")}
manifest = {r["id"]: r for r in csv.DictReader(open(T / "corpus_manifest.csv"))}

rows = []
for d in sorted((T / "out").iterdir()):
    meta = json.loads((d / "status.json").read_text())
    for fmt, ext in FORMATS:
        fp = d / f"{fmt}.{ext}"
        row = {"id": d.name, "category": manifest[d.name]["category"],
               "source": manifest[d.name]["source"], **meta["meta"], "format": fmt,
               "status": meta["status"].get(fmt, "missing")}
        if fp.exists():
            text = fp.read_text(encoding="utf-8")
            row.update(chars=len(text), bytes=len(text.encode("utf-8")),
                       o200k=len(ENC["o200k_base"].encode(text, disallowed_special=())),
                       cl100k=len(ENC["cl100k_base"].encode(text, disallowed_special=())))
        rows.append(row)

(T / "results").mkdir(exist_ok=True)
fields = ["id", "category", "source", "parts", "measures", "notes", "vrv_pages", "format",
          "status", "chars", "bytes", "o200k", "cl100k"]
with open(T / "results/token_counts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)

by = {(r["id"], r["format"]): r for r in rows}
ids = sorted({r["id"] for r in rows})


def summary(tok):
    print(f"\n== {tok} ==  (ratio = format / musicxml_raw, per score; only scores where format ok)")
    print(f"{'format':22}{'ok':>4}{'median tok':>12}{'tok/note':>9}{'med ratio':>10}"
          f"{'min':>7}{'max':>7}{'chars/tok':>10}{'ratio vs stripped':>18}")
    for fmt, _ in FORMATS:
        ok = [i for i in ids if tok in by[(i, fmt)]]
        if not ok:
            print(f"{fmt:22}{0:>4}")
            continue
        toks = [by[(i, fmt)][tok] for i in ok]
        ratios = [by[(i, fmt)][tok] / by[(i, "musicxml_raw")][tok] for i in ok]
        rs = [by[(i, fmt)][tok] / by[(i, "musicxml_stripped")][tok] for i in ok]
        tpn = [by[(i, fmt)][tok] / by[(i, fmt)]["notes"] for i in ok if by[(i, fmt)]["notes"]]
        cpt = [by[(i, fmt)]["chars"] / by[(i, fmt)][tok] for i in ok]
        print(f"{fmt:22}{len(ok):>4}{st.median(toks):>12,.0f}{st.median(tpn):>9.1f}"
              f"{st.median(ratios):>10.3f}{min(ratios):>7.3f}{max(ratios):>7.3f}"
              f"{st.median(cpt):>10.2f}{st.median(rs):>18.3f}")


for tok in ("o200k", "cl100k"):
    summary(tok)
