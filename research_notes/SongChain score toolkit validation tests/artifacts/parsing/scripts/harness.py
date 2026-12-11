"""MusicXML export parsing harness: raw XML ground truth vs music21 / partitura / verovio.

Usage:
  python -I harness.py run SELECTION_CSV OUT_CSV [JOBS]
  python -I harness.py worker LIB PATH          (internal; prints one JSON line)

LIB in {raw, music21, partitura, verovio}. Each (file, lib) runs in its own
subprocess with a timeout so crashes/hangs are recorded rather than fatal.
Downloaded files are treated as data only: XML is parsed with entity resolution
and network access disabled.
"""

import csv
import io
import json
import os
import subprocess
import sys
import time
import warnings
import zipfile
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "schema", "musicxml.xsd")
TIMEOUT = 240
FEATURES = [
    "ties",
    "tuplets",
    "grace",
    "harmony",
    "lyrics",
    "dynamics",
    "transposing_parts",
    "multirests",
    "repeats",
    "endings",
    "repeat_ends",
]


# ---------------------------------------------------------------- raw XML ---
def read_xml_bytes(path):
    if path.lower().endswith(".mxl"):
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            root = None
            if "META-INF/container.xml" in names:
                from lxml import etree

                c = etree.fromstring(z.read("META-INF/container.xml"), safe_parser())
                rf = c.find(".//{*}rootfile")
                if rf is None:
                    rf = c.find(".//rootfile")
                if rf is not None:
                    root = rf.get("full-path")
            if root is None:
                root = [
                    n
                    for n in names
                    if n.lower().endswith((".xml", ".musicxml"))
                    and not n.startswith("META-INF")
                ][0]
            return z.read(root)
    with open(path, "rb") as f:
        return f.read()


def safe_parser():
    from lxml import etree

    return etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        load_dtd=False,
        huge_tree=True,
        remove_comments=True,
    )


def ln(el):
    t = el.tag
    return t.split("}")[-1] if isinstance(t, str) else ""


def raw_analyze(path):
    from lxml import etree

    data = read_xml_bytes(path)
    quirks = {}
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        quirks["utf16"] = 1
    if data[:3] == b"\xef\xbb\xbf":
        quirks["utf8_bom"] = 1
    root = etree.fromstring(data, safe_parser())
    out = {"root": ln(root), "version": root.get("version") or ""}
    if b"<!DOCTYPE" not in data[:2000] and b"<\x00!\x00D\x00O\x00C" not in data[:4000]:
        quirks["no_doctype"] = 1
    # schema validation (MusicXML 4.1 XSD; backward compatible for valid 3.x)
    try:
        schema = etree.XMLSchema(etree.parse(SCHEMA))
        ok = schema.validate(root)
        out["xsd_valid"] = int(ok)
        if not ok:
            errs = [e.message for e in schema.error_log][:3]
            out["xsd_errors"] = " || ".join(errs)[:400]
            out["xsd_error_count"] = len(schema.error_log)
    except Exception as e:  # noqa: BLE001
        out["xsd_valid"] = -1
        out["xsd_errors"] = repr(e)[:200]
    if out["root"] != "score-partwise":
        quirks["timewise"] = 1
        out["quirks"] = quirks
        return out

    soft = [s.text or "" for s in root.iter("software")]
    out["software"] = " | ".join(soft)
    sp = list(root.iter("score-part"))
    names = [(p.findtext("part-name") or "").strip() for p in sp]
    out["parts"] = len(sp)
    out["part_names"] = "; ".join(names)[:200]
    if any(n == "" for n in names):
        quirks["empty_part_name"] = 1
    if any(n.lower().startswith("musicxml part") for n in names):
        quirks["default_part_name_musicxml_part"] = 1
    parts = root.findall("part")
    measures, staves, durs, notes = [], 0, [], 0
    feat = dict.fromkeys(FEATURES, 0)
    counts = dict(
        cue=0, chordnotes=0, rests=0, hidden_notes=0, forward=0, backup=0
    )
    irregular, overfull, underfull, neg_backup, measure_numbers_nonint = 0, 0, 0, 0, 0
    voices_per_staff_max = 0
    dyn_words = 0
    tie_stops = 0
    dir_in_chord = 0
    irr_examples = []
    measure_rests_missing = 0
    for part in parts:
        divisions = 1
        beats, beat_type = 4, 4
        senza = False
        pstaves = 1
        mlist = part.findall("measure")
        measures.append(len(mlist))
        pos_total = Fraction(0)
        has_transpose = False
        for mi, m in enumerate(mlist):
            num = m.get("number", "")
            if not num.isdigit():
                measure_numbers_nonint += 1
            pos = Fraction(0)
            mx = Fraction(0)
            last_dur = Fraction(0)
            voices = set()
            had_note = False
            children = list(m)
            for ci, el in enumerate(children):
                tag = ln(el)
                if tag == "attributes":
                    d = el.findtext("divisions")
                    if d:
                        divisions = Fraction(d.strip())
                    st = el.findtext("staves")
                    if st:
                        pstaves = int(st)
                    t = el.find("time")
                    if t is not None:
                        if t.find("senza-misura") is not None:
                            senza = True
                        else:
                            try:
                                bs = t.findall("beats")
                                bt = t.findall("beat-type")
                                beats = sum(
                                    sum(Fraction(x) for x in b.text.split("+"))
                                    / Fraction(tt.text)
                                    for b, tt in zip(bs, bt)
                                )
                                beat_type = 1
                                senza = False
                            except Exception:  # noqa: BLE001
                                pass
                    if el.find("transpose") is not None:
                        has_transpose = True
                    ms = el.find("measure-style")
                    if ms is not None and ms.find("multiple-rest") is not None:
                        feat["multirests"] += 1
                elif tag == "note":
                    had_note = True
                    dur_el = el.findtext("duration")
                    dur = Fraction(dur_el.strip()) / divisions if dur_el else 0
                    is_grace = el.find("grace") is not None
                    is_chord = el.find("chord") is not None
                    is_rest = el.find("rest") is not None
                    if el.get("print-object") == "no":
                        counts["hidden_notes"] += 1
                    v = el.findtext("voice")
                    stf = el.findtext("staff") or "1"
                    voices.add((stf, (v or "1").strip()))
                    if is_grace:
                        feat["grace"] += 1
                    elif is_rest:
                        counts["rests"] += 1
                    else:
                        notes += 1
                        if el.find("cue") is not None:
                            counts["cue"] += 1
                        if is_chord:
                            counts["chordnotes"] += 1
                    if not is_rest:
                        if any(t.get("type") == "start" for t in el.findall("tie")):
                            feat["ties"] += 1
                        if any(t.get("type") == "stop" for t in el.findall("tie")):
                            tie_stops += 1
                        if el.find("time-modification") is not None and not is_grace:
                            feat["tuplets"] += 1
                    feat["lyrics"] += len(el.findall("lyric"))
                    if is_chord:
                        pos = pos - last_dur + dur if not is_grace else pos
                    elif not is_grace:
                        pos += dur
                        last_dur = dur
                    mx = max(mx, pos)
                elif tag == "backup":
                    counts["backup"] += 1
                    pos -= Fraction(el.findtext("duration").strip()) / divisions
                    if pos < 0:
                        neg_backup += 1
                        pos = Fraction(0)
                elif tag == "forward":
                    counts["forward"] += 1
                    pos += Fraction(el.findtext("duration").strip()) / divisions
                    mx = max(mx, pos)
                elif tag == "harmony":
                    feat["harmony"] += 1
                elif tag == "direction":
                    nxt = children[ci + 1] if ci + 1 < len(children) else None
                    if (nxt is not None and ln(nxt) == "note"
                            and nxt.find("chord") is not None):
                        dir_in_chord += 1
                    feat["dynamics"] += len(el.findall(".//dynamics"))
                    for w in el.findall(".//words"):
                        txt = (w.text or "").strip().lower()
                        if txt in {"p", "pp", "ppp", "mp", "mf", "f", "ff", "fff", "sf",
                                   "sfz", "fp"}:
                            dyn_words += 1
                elif tag == "barline":
                    rp = el.find("repeat")
                    if rp is not None:
                        feat["repeats"] += 1
                        if rp.get("direction") == "backward":
                            feat["repeat_ends"] += 1
                    e = el.find("ending")
                    if e is not None and e.get("type") == "start":
                        feat["endings"] += 1
            # note-level dynamics inside <notations>
            feat["dynamics"] += len(m.findall("note/notations/dynamics"))
            voices_per_staff_max = max(
                voices_per_staff_max,
                max(
                    [sum(1 for s, _ in voices if s == st) for st, _ in voices] or [0]
                ),
            )
            if not had_note:
                measure_rests_missing += 1
            expected = Fraction(beats) * 4 / beat_type
            pos_total += mx
            if senza or m.get("implicit") == "yes":
                continue
            if mi in (0, len(mlist) - 1):
                continue  # pickup / final bar may legitimately be short
            if mx != expected:
                irregular += 1
                if len(irr_examples) < 4:
                    irr_examples.append(
                        f"{part.get('id')}:m{m.get('number')}:{float(mx):g}/{float(expected):g}"
                    )
                if mx > expected:
                    overfull += 1
                else:
                    underfull += 1
        if has_transpose:
            feat["transposing_parts"] += 1
        staves += pstaves
        durs.append(float(pos_total))
    out.update(
        measures=measures[0] if measures else 0,
        measures_by_part=",".join(map(str, measures)),
        measures_mismatch_across_parts=int(len(set(measures)) > 1),
        staves=staves,
        notes=notes,
        dur_q=max(durs) if durs else 0,
        durs_by_part=",".join(f"{d:g}" for d in durs),
        irregular_bars=irregular,
        overfull_bars=overfull,
        underfull_bars=underfull,
        neg_backup=neg_backup,
        nonint_measure_numbers=measure_numbers_nonint,
        max_voices_per_staff=voices_per_staff_max,
        dynamics_as_words=dyn_words,
        empty_measures=measure_rests_missing,
        tie_stops=tie_stops,
        irregular_examples=" ".join(irr_examples),
        notations_dynamics=sum(1 for _ in root.iterfind(".//note/notations/dynamics")),
        **counts,
        **feat,
    )
    if feat["ties"] > tie_stops:
        quirks["tie_start_without_stop"] = feat["ties"] - tie_stops
    if dir_in_chord:
        quirks["direction_between_chord_notes"] = dir_in_chord
    nd = sum(1 for _ in root.iterfind(".//note/notations/dynamics"))
    if nd:
        quirks["dynamics_inside_notations"] = nd
    if neg_backup:
        quirks["backup_before_measure_start"] = neg_backup
    if dyn_words:
        quirks["dynamics_as_words"] = dyn_words
    if measure_rests_missing:
        quirks["measures_without_notes"] = measure_rests_missing
    if irregular:
        quirks["irregular_bar_lengths"] = irregular
    if out["measures_mismatch_across_parts"]:
        quirks["measure_count_differs_between_parts"] = 1
    if counts["hidden_notes"]:
        quirks["hidden_notes_or_rests"] = counts["hidden_notes"]
    if measure_numbers_nonint:
        quirks["non_integer_measure_numbers"] = measure_numbers_nonint
    out["quirks"] = quirks
    return out


# ---------------------------------------------------------------- music21 ---
def m21_analyze(path):
    import music21
    from music21 import bar, chord, harmony, note, spanner, stream

    s = music21.converter.parse(path, forceSource=True)
    if isinstance(s, stream.Opus):
        s = s.scores[0]
    parts = list(s.parts)
    out = {"parts": len(parts)}
    out["measures"] = len(parts[0].getElementsByClass("Measure")) if parts else 0
    notes = grace = 0
    feat = dict.fromkeys(FEATURES, 0)
    for n in s.recurse().notes:
        if isinstance(n, harmony.Harmony):
            feat["harmony"] += 1
            continue
        if n.duration.isGrace:
            grace += 1
            continue
        k = len(n.notes) if isinstance(n, chord.ChordBase) else 1
        notes += k
        starts = ("start", "continue")
        if isinstance(n, chord.ChordBase):
            feat["ties"] += sum(
                1 for x in n.notes if x.tie is not None and x.tie.type in starts
            )
            if n.tie is not None and n.tie.type in starts and not any(
                x.tie for x in n.notes
            ):
                feat["ties"] += k
        elif n.tie is not None and n.tie.type in starts:
            feat["ties"] += 1
        if n.duration.tuplets:
            feat["tuplets"] += k
        feat["lyrics"] += len(n.lyrics) if hasattr(n, "lyrics") else 0
    feat["grace"] = grace
    feat["dynamics"] = len(list(s.recurse().getElementsByClass("Dynamic")))
    feat["repeats"] = len(list(s.recurse().getElementsByClass(bar.Repeat)))
    feat["endings"] = len(list(s.recurse().getElementsByClass(spanner.RepeatBracket)))
    feat["multirests"] = len(list(s.recurse().getElementsByClass(spanner.MultiMeasureRest)))
    tp = 0
    for p in parts:
        inst = p.getInstrument(returnDefault=False)
        if inst is not None and inst.transposition is not None:
            tp += 1
    feat["transposing_parts"] = tp
    durs = [float(p.highestTime) for p in parts]
    # bar-fill check per voice using music21's own model
    irregular = 0
    for p in parts:
        ms = list(p.getElementsByClass("Measure"))
        for i, m in enumerate(ms):
            if i in (0, len(ms) - 1):
                continue
            bd = m.barDuration.quarterLength
            vs = list(m.voices) or [m]
            for v in vs:
                tot = sum(
                    x.duration.quarterLength
                    for x in v.notesAndRests
                    if not x.duration.isGrace and not isinstance(x, harmony.Harmony)
                )
                if tot and abs(tot - bd) > 1e-6:
                    irregular += 1
                    break
    out.update(notes=notes, dur_q=max(durs) if durs else 0,
               durs_by_part=",".join(f"{d:g}" for d in durs),
               irregular_bars=irregular, **feat)
    _ = note
    return out


# -------------------------------------------------------------- partitura ---
def pt_analyze(path):
    import partitura as pt
    import partitura.score as ps

    sc = pt.load_musicxml(path)
    parts = list(sc.parts)
    out = {"parts": len(parts)}
    out["measures"] = len(list(parts[0].measures)) if parts else 0
    notes = grace = 0
    feat = dict.fromkeys(FEATURES, 0)
    durs = []
    for p in parts:
        for n in p.notes:
            if isinstance(n, ps.GraceNote):
                grace += 1
                continue
            notes += 1
            if n.tie_next is not None:
                feat["ties"] += 1
            if getattr(n, "symbolic_duration", None) and n.symbolic_duration.get(
                "actual_notes"
            ):
                feat["tuplets"] += 1
        feat["harmony"] += len(list(p.iter_all(ps.Harmony, include_subclasses=True)))
        feat["lyrics"] += sum(1 for n in p.notes if getattr(n, "lyric", None))
        feat["dynamics"] += len(list(p.iter_all(ps.LoudnessDirection, include_subclasses=True)))
        feat["repeat_ends"] += len(list(p.iter_all(ps.Repeat)))
        feat["endings"] += len(list(p.iter_all(ps.Ending)))
        if list(p.iter_all(ps.Transposition)) or getattr(p, "_transposition", None):
            feat["transposing_parts"] += 1
        try:
            durs.append(float(p.quarter_map(p.last_point.t)))
        except Exception:  # noqa: BLE001
            durs.append(-1.0)
    feat["grace"] = grace
    out.update(notes=notes, dur_q=max(durs) if durs else 0,
               durs_by_part=",".join(f"{d:g}" for d in durs), **feat)
    return out


# ---------------------------------------------------------------- verovio ---
def vrv_analyze(path):
    import verovio
    from lxml import etree

    verovio.enableLog(verovio.LOG_WARNING)
    tk = verovio.toolkit()
    if path.lower().endswith(".mxl"):
        import base64

        with open(path, "rb") as f:
            ok = tk.loadZipDataBase64(base64.b64encode(f.read()).decode("ascii"))
    else:
        ok = tk.loadFile(path)
    out = {"load_ok": int(bool(ok))}
    if not ok:
        raise RuntimeError("verovio loadFile returned False")
    mei = tk.getMEI()
    root = etree.fromstring(mei.encode("utf-8"), safe_parser())

    def cnt(tag, pred=None):
        els = root.iter("{http://www.music-encoding.org/ns/mei}" + tag)
        return sum(1 for e in els if pred is None or pred(e))

    out["parts"] = cnt("staffDef")  # staves, compare to raw staves
    out["measures"] = cnt("measure")
    out["notes"] = cnt("note", lambda e: e.get("grace") is None)
    feat = dict.fromkeys(FEATURES, 0)
    feat["grace"] = cnt("note", lambda e: e.get("grace") is not None)
    feat["ties"] = cnt("tie") + cnt("note", lambda e: e.get("tie") in ("i", "m"))
    feat["tuplets"] = cnt("note", lambda e: e.get("grace") is None and any(
        ln(a) in ("tuplet",) for a in e.iterancestors()))
    feat["harmony"] = cnt("harm")
    feat["lyrics"] = cnt("syl")
    feat["dynamics"] = cnt("dynam")
    feat["transposing_parts"] = cnt("staffDef", lambda e: e.get("trans.semi") not in (None, "0"))
    feat["multirests"] = cnt("multiRest")
    feat["repeats"] = cnt("measure", lambda e: e.get("left") == "rptstart") + cnt(
        "measure", lambda e: e.get("right") in ("rptend", "rptboth")) + cnt(
        "measure", lambda e: e.get("left") == "rptboth")
    feat["endings"] = cnt("ending")
    out.update(feat)
    try:
        tm = tk.renderToTimemap()
        tm = json.loads(tm) if isinstance(tm, str) else tm
        out["dur_q"] = max((e.get("qstamp", 0) for e in tm), default=0)
    except Exception as e:  # noqa: BLE001
        out["dur_q"] = -1
        out["timemap_error"] = repr(e)[:200]
    out["vrv_log"] = (tk.getLog() or "")[:400]
    return out


ANALYZERS = {
    "raw": raw_analyze,
    "music21": m21_analyze,
    "partitura": pt_analyze,
    "verovio": vrv_analyze,
}


PREIMPORT = {
    "raw": ["lxml.etree"],
    "music21": ["music21"],
    "partitura": ["partitura", "partitura.score"],
    "verovio": ["verovio", "lxml.etree"],
}


def worker(lib, path):
    import importlib

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for mod in PREIMPORT[lib]:
            importlib.import_module(mod)  # exclude import cost from parse timing
    res = {"lib": lib, "path": path}
    t0 = time.perf_counter()
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            res.update(ANALYZERS[lib](path))
            res["ok"] = 1
        except Exception as e:  # noqa: BLE001
            res["ok"] = 0
            res["error"] = f"{type(e).__name__}: {e}"[:400]
    res["secs"] = round(time.perf_counter() - t0, 3)
    msgs = [
        f"{x.category.__name__}: {x.message}"
        for x in w
        if not issubclass(x.category, (DeprecationWarning, PendingDeprecationWarning))
    ]
    res["n_warnings"] = len(msgs)
    res["warnings"] = " || ".join(sorted(set(m[:150] for m in msgs)))[:600]
    if isinstance(res.get("quirks"), dict):
        res["quirks"] = json.dumps(res["quirks"], sort_keys=True)
    sys.stdout.write("\n@@RESULT@@" + json.dumps(res, default=str) + "\n")


def run_one(args):
    path, lib = args
    cmd = [sys.executable, "-I", os.path.abspath(__file__), "worker", lib, path]
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=TIMEOUT, text=True,
                           errors="replace", cwd=HERE)
    except subprocess.TimeoutExpired:
        return {"lib": lib, "path": path, "ok": 0, "error": f"TIMEOUT>{TIMEOUT}s"}
    if "@@RESULT@@" not in p.stdout:
        return {"lib": lib, "path": path, "ok": 0,
                "error": f"CRASH rc={p.returncode}: {p.stderr[-300:]}"}
    res = json.loads(p.stdout.split("@@RESULT@@")[-1].strip())
    stderr = p.stderr.strip()
    if stderr:
        lines = [x for x in stderr.splitlines() if x.strip()]
        res["stderr_lines"] = len(lines)
        res["stderr"] = " || ".join(sorted(set(x[:150] for x in lines)))[:600]
    stdout_extra = p.stdout.split("@@RESULT@@")[0].strip()
    if stdout_extra:
        res["stdout_extra"] = stdout_extra[:300]
    return res


def run(sel_csv, out_csv, jobs):
    rows = list(csv.DictReader(open(sel_csv)))
    for r in rows:
        r["path"] = os.path.abspath(r["path"])
    meta = {r["path"]: r for r in rows}
    tasks = [(r["path"], lib) for r in rows for lib in ANALYZERS]
    results = []
    with ThreadPoolExecutor(jobs) as ex:
        for i, res in enumerate(ex.map(run_one, tasks)):
            m = meta[res["path"]]
            res = {"exporter": m["exporter"], "source": m.get("source", ""), **res}
            results.append(res)
            if i % 40 == 0:
                print(i, len(tasks), flush=True)
    keys = []
    for r in results:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(results)


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        worker(sys.argv[2], sys.argv[3])
    else:
        run(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6)
