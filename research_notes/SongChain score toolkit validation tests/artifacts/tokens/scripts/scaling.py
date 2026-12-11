"""Scaling of tokens vs notes / parts; tokens per page; 200k-context budget.
Usage: python -I scaling.py <tokens_dir>"""
import csv, math, statistics as st, sys
from pathlib import Path
T = Path(sys.argv[1])
rows = [r for r in csv.DictReader(open(T / "results/token_counts.csv")) if r["o200k"]]
by = {}
for r in rows:
    by.setdefault(r["format"], {})[r["id"]] = r
fmts = ["musicxml_raw", "musicxml_stripped", "musicxml_min", "mei_vrv", "lilypond_m21", "kern_c21",
        "kern_vrv", "abc_xml2abc", "miditext", "events_json_verbose", "sc_compact"]


def fit(xs, ys):  # log-log slope
    lx, ly = [math.log(x) for x in xs], [math.log(y) for y in ys]
    mx, my = st.mean(lx), st.mean(ly)
    b = sum((a - mx) * (c - my) for a, c in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
    r = sum((a - mx) * (c - my) for a, c in zip(lx, ly)) / math.sqrt(
        sum((a - mx) ** 2 for a in lx) * sum((c - my) ** 2 for c in ly))
    return b, r


print(f"{'format':22}{'slope tok~notes':>16}{'r':>6}{'tok/note 1-2pt':>15}{'3-5pt':>7}{'6+pt':>7}"
      f"{'tok/vrvpage':>12}{'pages in 200k':>14}")
for f in fmts:
    d = by[f]
    ids = [i for i in d if int(d[i]["notes"]) > 0]
    xs = [int(d[i]["notes"]) for i in ids]
    ys = [int(d[i]["o200k"]) for i in ids]
    b, r = fit(xs, ys)
    grp = lambda lo, hi: [int(d[i]["o200k"]) / int(d[i]["notes"]) for i in ids
                          if lo <= int(d[i]["parts"]) <= hi]
    tpp = [int(d[i]["o200k"]) / int(d[i]["vrv_pages"]) for i in ids if d[i]["vrv_pages"]]
    print(f"{f:22}{b:>16.2f}{r:>6.2f}{st.median(grp(1,2)):>15.1f}{st.median(grp(3,5)):>7.1f}"
          f"{st.median(grp(6,99)):>7.1f}{st.median(tpp):>12,.0f}{200000/st.median(tpp):>14.1f}")

print("\nratio to musicxml_raw by part-count group (median):")
for f in fmts[1:]:
    out = []
    for lo, hi in ((1, 2), (3, 5), (6, 99)):
        rs = [int(by[f][i]["o200k"]) / int(by["musicxml_raw"][i]["o200k"]) for i in by[f]
              if lo <= int(by[f][i]["parts"]) <= hi]
        out.append(f"{st.median(rs):.3f} (n={len(rs)})")
    print(f"  {f:22}", "  ".join(out))

print("\nper-score o200k (MusicXML raw / stripped / min / MEI-vrv / kern-c21 / ABC / MIDI-text / SC-compact):")
for i in sorted(by["musicxml_raw"], key=lambda i: int(by["musicxml_raw"][i]["o200k"])):
    r = by["musicxml_raw"][i]
    g = lambda f: by[f][i]["o200k"] if i in by[f] else "FAIL"
    print(f"  {i:26}{r['category']:11}p={r['parts']:>2} m={r['measures']:>3} n={r['notes']:>5} pg={r['vrv_pages']:>2} "
          + " / ".join(str(g(f)) for f in ["musicxml_raw", "musicxml_stripped", "musicxml_min", "mei_vrv",
                                           "kern_c21", "abc_xml2abc", "miditext", "sc_compact"]))
