"""List per-file mismatches between a library and raw for one field.

Usage: python -I mismatches.py RESULTS_CSV LIB FIELD [EXPORTER] [RAWFIELD]
"""

import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1])))
lib, field = sys.argv[2], sys.argv[3]
exp = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
rawfield = sys.argv[5] if len(sys.argv) > 5 else field
by = {}
for r in rows:
    by.setdefault(r["path"], {})[r["lib"]] = r
for p, d in by.items():
    rr, lr = d["raw"], d[lib]
    if exp and rr["exporter"] != exp:
        continue
    if lr["ok"] != "1":
        continue
    a, b = lr.get(field), rr.get(rawfield)
    try:
        same = abs(float(a) - float(b)) < 1e-3
    except (TypeError, ValueError):
        same = a == b
    if not same:
        print(f"{rr['exporter'][:12]:12} lib={a} raw={b} rep={rr.get('repeats')} "
              f"m21={d['music21'].get(field)} pt={d['partitura'].get(field)} "
              f"vrv={d['verovio'].get(field)} :: {p.split('downloads/')[-1][-90:]}")
