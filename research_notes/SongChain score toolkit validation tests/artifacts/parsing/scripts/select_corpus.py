"""Stratified sample of the inventory: per exporter, round-robin across sources.

Usage: python -I select_corpus.py INVENTORY_CSV OUT_CSV [CAP]
All eNote scorewriter-comparison files are always included (same content, 4 apps).
"""

import csv
import random
import sys
from collections import defaultdict

SOURCE_URLS = {
    "scorewriter-comparison": "https://github.com/eNote-GmbH/scorewriter-comparison",
    "ms": "https://github.com/musescore/MuseScore/tree/master/src/importexport/musicxml/tests/data",
    "partitura": "https://github.com/CPJKU/partitura/tree/main/tests/data",
    "w3c": "https://github.com/w3c-cg/musicxml",
    "smashcima": "https://github.com/OMR-Research/Smashcima/tree/main/shark_tank",
    "m21corpus": "https://github.com/cuthbertLab/music21/tree/master/music21/corpus",
}
SKIP_EXPORTERS = {"music21", "Unknown", "Other", "SmartScore", "Audiveris", "MuseScore"}


def source_of(path):
    if "music21/corpus" in path:
        return "m21corpus"
    return path.split("downloads/")[1].split("/")[0]


def url_of(src):
    if src.startswith("gh_"):
        owner, repo = src[3:].split("_", 1)
        return f"https://github.com/{owner}/{repo}"
    return SOURCE_URLS.get(src, "")


def main():
    inv, out = sys.argv[1], sys.argv[2]
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    rows = list(csv.DictReader(open(inv)))
    rng = random.Random(42)
    by_exp = defaultdict(lambda: defaultdict(list))
    chosen = []
    for r in rows:
        exp = r["exporter"]
        if exp in ("MuseScore 1", "MuseScore 2"):
            exp = r["exporter"] = "MuseScore 1/2"
        if exp in SKIP_EXPORTERS:
            continue
        src = source_of(r["path"])
        r["source"] = src
        r["source_url"] = url_of(src)
        if src == "scorewriter-comparison":
            chosen.append(r)
        else:
            by_exp[exp][src].append(r)
    for exp, srcs in by_exp.items():
        pools = {k: rng.sample(v, len(v)) for k, v in sorted(srcs.items())}
        picked = []
        while len(picked) < cap and any(pools.values()):
            for k in list(pools):
                if pools[k] and len(picked) < cap:
                    picked.append(pools[k].pop())
        chosen.extend(picked)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(chosen[0].keys()))
        w.writeheader()
        w.writerows(chosen)
    from collections import Counter

    for k, v in sorted(Counter(r["exporter"] for r in chosen).items()):
        print(v, k)
    print(len(chosen), "total")


if __name__ == "__main__":
    main()
