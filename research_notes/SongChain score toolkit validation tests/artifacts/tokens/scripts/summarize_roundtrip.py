"""Aggregate out/*/roundtrip.json into results/roundtrip.csv and print a lossiness table.

Usage: python -I summarize_roundtrip.py <tokens_dir>
Feature retention = sum(feature in re-parsed) / sum(feature in original) over scores that parsed.
"""

import csv
import json
import statistics as st
import sys
from pathlib import Path

T = Path(sys.argv[1])
FEATS = ["notes", "lyrics", "chord_symbols", "dynamics", "hairpins", "articulations", "ties",
         "tuplet_notes", "grace", "fermatas", "slurs", "tempo_marks", "text_expr",
         "multivoice_measures"]
ORDER = ["musicxml_stripped", "musicxml_min", "mei_vrv", "mei_c21", "kern_c21", "kern_vrv",
         "abc_xml2abc", "abc_xml2abc@c21reader", "abc_c21", "abc_c21@c21reader", "miditext",
         "sc_compact"]

rows, data = [], {}
missing = []
for d in sorted((T / "out").iterdir()):
    fp = d / "roundtrip.json"
    if not fp.exists():
        missing.append(d.name)
        continue
    r = json.loads(fp.read_text())
    data[d.name] = r
    for fmt, v in r["formats"].items():
        row = {"id": d.name, "format": fmt, "parse": v["parse"],
               "exact_recall": v.get("exact_recall"), "exact_precision": v.get("exact_precision"),
               "local_recall": v.get("local_recall"), "pitchdur_recall": v.get("pitchdur_recall"),
               "pitch_recall": v.get("pitch_recall")}
        for f in FEATS:
            row[f"orig_{f}"] = r["orig"][f]
            row[f"rt_{f}"] = v.get("features", {}).get(f)
        rows.append(row)

with open(T / "results/roundtrip.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

print("scores without roundtrip.json (timeout/crash):", missing)
tot = {f: sum(r["orig"][f] for r in data.values()) for f in FEATS}
print("corpus totals (original):", tot)
hdr = f"{'format':24}{'parsed':>7}{'exact':>7}{'local':>7}{'loc>=99':>8}{'p+dur':>7}{'pitch':>7}" + "".join(
    f"{f[:7]:>8}" for f in FEATS[1:])
print(hdr)
for fmt in ORDER:
    ok = [(i, r["formats"][fmt]) for i, r in data.items()
          if fmt in r["formats"] and r["formats"][fmt]["parse"] == "ok"]
    n_try = sum(1 for r in data.values() if fmt in r["formats"])
    if not ok:
        print(f"{fmt:24}{0:>3}/{n_try:<3}")
        continue
    ex = [v["exact_recall"] for _, v in ok if v["exact_recall"] is not None]
    pr = [v["pitch_recall"] for _, v in ok if v["pitch_recall"] is not None]
    lo = [v["local_recall"] for _, v in ok if v.get("local_recall") is not None]
    pdr = [v["pitchdur_recall"] for _, v in ok if v["pitchdur_recall"] is not None]
    line = f"{fmt:24}{len(ok):>3}/{n_try:<3}{st.median(ex):>7.3f}" \
           f"{(st.median(lo) if lo else float('nan')):>7.3f}{sum(e >= .99 for e in lo):>8}" \
           f"{st.median(pdr):>7.3f}{st.median(pr):>7.3f}"
    for f in FEATS[1:]:
        if "features" not in ok[0][1]:
            line += f"{'n/a':>8}"
            continue
        o = sum(data[i]["orig"][f] for i, _ in ok)
        rt = sum(v["features"][f] for _, v in ok)
        line += f"{(rt / o if o else float('nan')):>8.2f}"
    print(line)
print("\nper-score parse failures and local (or p+dur) recall < 0.99:")
for i, r in data.items():
    for fmt in ORDER:
        v = r["formats"].get(fmt)
        if v and v["parse"] != "ok":
            print(f"  {i:28}{fmt:24}{v['parse'][:90]}")
        elif v and (v.get("local_recall") if v.get("local_recall") is not None
                    else v["pitchdur_recall"]) < 0.99:
            print(f"  {i:28}{fmt:24}local={v.get('local_recall') or float('nan'):.3f} "
                  f"p+dur={v['pitchdur_recall']:.3f} pitch={v['pitch_recall']:.3f} "
                  f"n={v['sounding_notes_orig']}->{v['sounding_notes_rt']}")
