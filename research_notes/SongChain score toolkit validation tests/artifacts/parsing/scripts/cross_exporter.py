"""Same-content comparison on eNote scorewriter-comparison: raw counts per exporter.

Usage: python -I cross_exporter.py RESULTS_CSV
"""
import csv
import re
import sys
from collections import defaultdict

rows = [r for r in csv.DictReader(open(sys.argv[1]))
        if r["lib"] == "raw" and r["source"] == "scorewriter-comparison"]
tests = defaultdict(list)
for r in rows:
    fname = r["path"].split("/")[-1]
    test = re.sub(r"(Arpegii)", "Arpeggii", r["path"].split("/")[-2])
    test = test.replace("KeySignatureTest", "KeySignaturesTest")
    if "DynamicsTest" in test:
        test += " above" if "above" in fname else " below"
    if "TextStylesTest2" in fname:
        test += "2"
    variant = re.sub(r"\.(musicxml|xml)$", "", fname)
    tests[test].append((r["exporter"], variant, r))
print("| test | variant | exporter | parts | staves | measures | notes | dur_q | "
      "dynamics | ties | irregular bars | xsd | quirks |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for t in sorted(tests):
    for exp, var, r in sorted(tests[t], key=lambda x: x[1]):
        print(f"| {t} | {var.replace(t.split()[0], '').strip()} | {exp} | {r['parts']} | "
              f"{r['staves']} | {r['measures']} | {r['notes']} | {r['dur_q']} | "
              f"{r['dynamics']} | {r['ties']} | {r['irregular_bars']} | {r['xsd_valid']} | "
              f"{r['quirks']} |")
