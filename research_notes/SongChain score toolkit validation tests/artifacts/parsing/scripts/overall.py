"""Overall per-library totals and per-exporter 'all libs agree' rates.

Usage: python -I overall.py RESULTS_CSV
"""
import csv
import sys
from collections import defaultdict

rows = list(csv.DictReader(open(sys.argv[1])))
by = defaultdict(dict)
for r in rows:
    by[r["path"]][r["lib"]] = r


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def core_ok(rr, lr, lib):
    if lr["ok"] != "1":
        return False
    exp_parts = rr["parts"] if lib == "partitura" else rr["staves"]
    ok = (f(lr["parts"]) == f(exp_parts) and f(lr["measures"]) == f(rr["measures"])
          and f(lr["notes"]) == f(rr["notes"]))
    if not (lib == "verovio" and (f(rr["repeats"]) or 0) > 0):
        ok = ok and abs((f(lr["dur_q"]) or -9) - (f(rr["dur_q"]) or 0)) < 1e-3
    return ok


libs = ["music21", "partitura", "verovio"]
n = len(by)
real = [p for p, d in by.items() if d["raw"]["source"] != "scorewriter-comparison"]
for subset, name in [(list(by), "all"), (real, "real-world only (excl. eNote tests)")]:
    print(f"\n{name}: n={len(subset)}")
    for lib in libs:
        ok = sum(by[p][lib]["ok"] == "1" for p in subset)
        clean = sum(by[p][lib]["ok"] == "1" and (f(by[p][lib].get("n_warnings")) or 0) == 0
                    and (f(by[p][lib].get("stderr_lines")) or 0) == 0 for p in subset)
        core = sum(core_ok(by[p]["raw"], by[p][lib], lib) for p in subset)
        print(f"  {lib}: loads {ok}/{len(subset)} ({100*ok/len(subset):.1f}%), "
              f"clean {100*clean/len(subset):.1f}%, core-faithful {core} ({100*core/len(subset):.1f}%)")
    allthree = sum(all(core_ok(by[p]["raw"], by[p][l], l) for l in libs) for p in subset)
    anyfail = sum(not any(by[p][l]["ok"] == "1" for l in libs) for p in subset)
    print(f"  all three core-faithful: {allthree} ({100*allthree/len(subset):.1f}%); "
          f"no lib loads: {anyfail}")
print("\nper exporter: % files where all three libs are core-faithful")
exps = defaultdict(list)
for p, d in by.items():
    exps[d["raw"]["exporter"]].append(p)
for e, ps in sorted(exps.items()):
    a = sum(all(core_ok(by[p]["raw"], by[p][l], l) for l in libs) for p in ps)
    print(f"  {e}: {a}/{len(ps)} ({100*a/len(ps):.0f}%)")
