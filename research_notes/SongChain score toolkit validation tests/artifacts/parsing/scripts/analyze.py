"""Summarise results_raw.csv into per-exporter x library tables (markdown to stdout).

Usage: python -I analyze.py RESULTS_CSV [SUMMARY_CSV]
"""

import csv
import json
import re
import statistics
import sys
from collections import Counter, defaultdict

LIBS = ["music21", "partitura", "verovio"]
FEATURES = ["ties", "tuplets", "grace", "harmony", "lyrics", "dynamics",
            "transposing_parts", "multirests", "repeats", "endings", "repeat_ends"]
ORDER = ["Sibelius", "Sibelius (Dolet plug-in)", "Dorico", "Finale", "MuseScore 1/2",
         "MuseScore 3", "MuseScore 4", "Noteflight", "Flat", "Notion", "Guitar Pro"]


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def norm_err(e):
    e = re.sub(r"'[^']*'", "'…'", e or "")
    e = re.sub(r"\d+", "N", e)
    return e[:110]


def main():
    rows = list(csv.DictReader(open(sys.argv[1])))
    raw = {r["path"]: r for r in rows if r["lib"] == "raw"}
    by = defaultdict(dict)
    for r in rows:
        by[r["path"]][r["lib"]] = r
    exporters = [e for e in ORDER if any(r["exporter"] == e for r in raw.values())]

    def files(exp, real_only=None):
        out = []
        for p, rr in raw.items():
            if rr["exporter"] != exp:
                continue
            is_sw = rr["source"] == "scorewriter-comparison"
            if real_only is True and is_sw:
                continue
            if real_only is False and not is_sw:
                continue
            out.append(p)
        return out

    summary = []
    print("## Corpus\n")
    print("| Exporter | files | of which eNote feature tests | sources | software versions |")
    print("|---|---|---|---|---|")
    for e in exporters:
        ps = files(e)
        srcs = Counter(raw[p]["source"] for p in ps)
        vers = Counter(re.sub(r" \|.*", "", raw[p].get("software") or "?")[:30] for p in ps)
        print(f"| {e} | {len(ps)} | {len(files(e, False))} | "
              f"{', '.join(f'{k} ({v})' for k, v in srcs.most_common())} | "
              f"{', '.join(f'{k} ({v})' for k, v in vers.most_common(4))} |")

    print("\n## Parse success / clean / speed\n")
    print("| Exporter | n | " + " | ".join(
        f"{lib} ok% | {lib} clean% | {lib} med s" for lib in LIBS) + " |")
    print("|---|---|" + "---|" * (3 * len(LIBS)))
    for e in exporters:
        ps = files(e)
        cells = []
        for lib in LIBS:
            rs = [by[p][lib] for p in ps]
            ok = [r for r in rs if r["ok"] == "1"]
            clean = [r for r in ok if (f(r.get("n_warnings")) or 0) == 0
                     and (f(r.get("stderr_lines")) or 0) == 0]
            secs = [f(r["secs"]) for r in ok if f(r.get("secs")) is not None]
            cells += [f"{100*len(ok)/len(rs):.0f}", f"{100*len(clean)/len(rs):.0f}",
                      f"{statistics.median(secs):.2f}" if secs else "-"]
            summary.append(dict(exporter=e, lib=lib, n=len(rs), ok=len(ok),
                                clean=len(clean),
                                median_secs=statistics.median(secs) if secs else ""))
        print(f"| {e} | {len(ps)} | " + " | ".join(cells) + " |")

    # fidelity vs raw XML ground truth
    print("\n## Fidelity vs raw-XML ground truth (% of successfully parsed files that match exactly)\n")
    print("parts: music21/verovio compared with raw staves (they split multi-staff "
          "parts), partitura with raw <score-part>s. verovio duration compared only "
          "for files without repeats (its timemap unfolds repeats).\n")
    print("| Exporter | lib | n ok | parts | measures | notes | duration | all 4 |")
    print("|---|---|---|---|---|---|---|---|")
    fid = defaultdict(lambda: defaultdict(list))
    for e in exporters:
        for lib in LIBS:
            stats = Counter()
            n = 0
            for p in files(e):
                rr, lr = raw[p], by[p][lib]
                if lr["ok"] != "1" or rr["ok"] != "1":
                    continue
                n += 1
                exp_parts = rr["parts"] if lib == "partitura" else rr["staves"]
                m_parts = f(lr["parts"]) == f(exp_parts)
                m_meas = f(lr["measures"]) == f(rr["measures"])
                m_notes = f(lr["notes"]) == f(rr["notes"])
                if lib == "verovio" and (f(rr["repeats"]) or 0) > 0:
                    m_dur = None
                else:
                    a, b = f(lr["dur_q"]), f(rr["dur_q"])
                    m_dur = a is not None and b is not None and abs(a - b) < 1e-3
                stats["parts"] += m_parts
                stats["measures"] += m_meas
                stats["notes"] += m_notes
                stats["dur_n"] += m_dur is not None
                stats["dur"] += bool(m_dur)
                stats["all"] += m_parts and m_meas and m_notes and (m_dur is not False)
                for k, v in [("parts", m_parts), ("measures", m_meas),
                             ("notes", m_notes), ("duration", m_dur)]:
                    if v is False:
                        fid[lib][k].append((e, p))
            if not n:
                continue

            def pc(k, d=None):
                return f"{100*stats[k]/(d or n):.0f}" if (d or n) else "-"
            print(f"| {e} | {lib} | {n} | {pc('parts')} | {pc('measures')} | "
                  f"{pc('notes')} | {pc('dur', stats['dur_n'])} (n={stats['dur_n']}) | "
                  f"{pc('all')} |")
            summary[-0 or 0]  # noqa: B018
    print("\n### Feature-count agreement with raw XML (files where raw count > 0; "
          "% where library count == raw count)\n")
    print("| feature | lib | " + " | ".join(exporters) + " |")
    print("|---|---|" + "---|" * len(exporters))
    for feat in FEATURES:
        for lib in LIBS:
            if (feat == "repeats") == (lib == "partitura") and feat in (
                    "repeats", "repeat_ends"):
                continue  # partitura models repeat pairs; others model barlines
            cells = []
            for e in exporters:
                tot = hit = 0
                for p in files(e):
                    rr, lr = raw[p], by[p][lib]
                    if lr["ok"] != "1" or rr["ok"] != "1" or not f(rr.get(feat)):
                        continue
                    tot += 1
                    hit += f(lr.get(feat)) == f(rr.get(feat))
                cells.append(f"{hit}/{tot}" if tot else "-")
            print(f"| {feat} | {lib} | " + " | ".join(cells) + " |")

    print("\n## Raw export quirks (from XML itself, library-independent): % of files\n")
    qnames = Counter()
    for rr in raw.values():
        if rr.get("quirks"):
            qnames.update(json.loads(rr["quirks"]).keys())
    qlist = [q for q, _ in qnames.most_common()]
    print("| quirk | " + " | ".join(exporters) + " | all |")
    print("|---|" + "---|" * (len(exporters) + 1))
    for q in qlist + ["xsd_invalid"]:
        cells = []
        tot_hit = tot_n = 0
        for e in exporters:
            ps = files(e)
            if q == "xsd_invalid":
                hit = sum(1 for p in ps if raw[p].get("xsd_valid") == "0")
            else:
                hit = sum(1 for p in ps if raw[p].get("quirks")
                          and q in json.loads(raw[p]["quirks"]))
            cells.append(f"{100*hit/len(ps):.0f}")
            tot_hit += hit
            tot_n += len(ps)
        print(f"| {q} | " + " | ".join(cells) + f" | {100*tot_hit/tot_n:.0f} |")

    print("\n## Error catalogue (normalised)\n")
    for lib in LIBS + ["raw"]:
        c = Counter()
        ex = defaultdict(Counter)
        for r in rows:
            if r["lib"] == lib and r["ok"] != "1":
                k = norm_err(r.get("error"))
                c[k] += 1
                ex[k][r["exporter"]] += 1
        print(f"\n### {lib}: {sum(c.values())} failures")
        for k, v in c.most_common(15):
            print(f"- {v}x `{k}` — {dict(ex[k])}")

    print("\n## Warning catalogue (normalised, count of files)\n")
    for lib in LIBS:
        c = Counter()
        ex = defaultdict(Counter)
        for r in rows:
            if r["lib"] != lib or r["ok"] != "1":
                continue
            msgs = set()
            for fld in ("warnings", "stderr"):
                for m in (r.get(fld) or "").split(" || "):
                    if m.strip():
                        msgs.add(norm_err(m.strip()))
            for m in msgs:
                c[m] += 1
                ex[m][r["exporter"]] += 1
        print(f"\n### {lib}")
        for k, v in c.most_common(18):
            print(f"- {v} files: `{k}` — {dict(ex[k].most_common(4))}")

    print("\n## Fidelity mismatch examples\n")
    for lib in LIBS:
        for k, lst in fid[lib].items():
            ce = Counter(e for e, _ in lst)
            print(f"- {lib} {k}: {len(lst)} mismatches {dict(ce)}")

    if len(sys.argv) > 2:
        with open(sys.argv[2], "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(summary[0].keys()))
            w.writeheader()
            w.writerows(summary)


if __name__ == "__main__":
    main()
