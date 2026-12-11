"""Round-trip lossiness check for one score: re-parse each converted format and compare
to the original MusicXML parse (music21).

Usage: python -I roundtrip_one.py <score.musicxml> <outdir> [ignored]
Writes <outdir>/roundtrip.json
"""

import json
import re
import sys
import time
import traceback
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import converter21  # noqa: E402
from music21 import (  # noqa: E402
    chord, converter, dynamics, harmony, note, spanner, stream, tempo, expressions,
)

import compact_format  # noqa: E402

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])


from roundtrip_helpers import note_sets  # noqa: E402


def note_iter(sc):
    for n in sc.recurse().notes:
        if isinstance(n, (harmony.ChordSymbol, note.Unpitched)):
            continue
        yield n


def features(sc):
    notes = list(note_iter(sc))
    f = {
        "parts": len(sc.parts),
        "notes": sum(len(n.pitches) if isinstance(n, chord.Chord) else 1 for n in notes),
        "lyrics": sum(1 for n in notes for ly in n.lyrics if ly.text),
        "articulations": sum(len(n.articulations) for n in notes),
        "ties": sum(1 for n in notes if n.tie is not None and n.tie.type == "start"),
        "tuplet_notes": sum(1 for n in notes if n.duration.tuplets),
        "grace": sum(1 for n in notes if n.duration.isGrace),
        "fermatas": sum(1 for n in notes for e in n.expressions if isinstance(e, expressions.Fermata)),
        "dynamics": len(sc.recurse().getElementsByClass(dynamics.Dynamic)),
        "hairpins": len(sc.recurse().getElementsByClass(dynamics.DynamicWedge))
        + len([s for s in sc.spannerBundle if isinstance(s, dynamics.DynamicWedge)]),
        "chord_symbols": len([h for h in sc.recurse().getElementsByClass(harmony.ChordSymbol)
                              if not isinstance(h, harmony.NoChord)]),
        "slurs": len([s for s in sc.spannerBundle if isinstance(s, spanner.Slur)])
        or len(sc.recurse().getElementsByClass(spanner.Slur)),
        "tempo_marks": len(sc.recurse().getElementsByClass(tempo.MetronomeMark)),
        "text_expr": len(sc.recurse().getElementsByClass(expressions.TextExpression)),
        "multivoice_measures": sum(1 for m in sc.recurse().getElementsByClass(stream.Measure)
                                   if len(m.voices) > 1),
    }
    return f


def _recall(a, b):
    n = sum(a.values())
    return sum((a & b).values()) / n if n else None


def compare(o, r):
    """o, r: note_sets() dicts (r may lack 'local' for MIDI text)."""
    po, pr = Counter(), Counter()
    for (p, d), c in o["pd"].items():
        po[p] += c
    for (p, d), c in r["pd"].items():
        pr[p] += c
    return {
        "exact_recall": _recall(o["abs"], r["abs"]),
        "exact_precision": _recall(r["abs"], o["abs"]),
        "local_recall": _recall(o["local"], r["local"]) if "local" in r else None,
        "pitchdur_recall": _recall(o["pd"], r["pd"]),
        "pitch_recall": _recall(po, pr),
        "sounding_notes_orig": sum(o["abs"].values()), "sounding_notes_rt": sum(r["abs"].values()),
    }


def parse_miditext(text):
    from fractions import Fraction
    from roundtrip_helpers import q
    out, pd = Counter(), Counter()
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        p, s, d, _v = line.split()
        out[(q(Fraction(s)), int(p), q(Fraction(d)))] += 1
        pd[(int(p), q(Fraction(d)))] += 1
    return {"abs": out, "pd": pd}


orig = converter.parse(str(SRC), format="musicxml")
orig_f, orig_t = features(orig), note_sets(orig)
result = {"orig": orig_f, "formats": {}}

converter21.register(converter21.ConverterName.HUMDRUM, converter21.ConverterName.MEI)

PARSERS = {
    "musicxml_stripped": ("musicxml", "musicxml"),
    "musicxml_min": ("musicxml", "musicxml"),
    "abc_xml2abc": ("abc", "abc"),
    "abc_c21": ("abc", "abc"),
    "kern_c21": ("krn", "humdrum"),
    "kern_vrv": ("krn", "humdrum"),
    "mei_c21": ("mei", "mei"),
    "mei_vrv": ("mei", "mei"),
}

for fmt, (ext, m21fmt) in PARSERS.items():
    fp = OUT / f"{fmt}.{ext}"
    if not fp.exists():
        result["formats"][fmt] = {"parse": "no file (conversion failed)"}
        continue
    t0 = time.time()
    try:
        if fmt == "mei_vrv":  # converter21 reader rejects verovio's "6.0-dev" version tag
            tmp = OUT / "rt_mei_vrv_v5.mei"
            tmp.write_text(re.sub(r'meiversion="[^"]*"', 'meiversion="5.1"', fp.read_text()))
            fp = tmp
        sc = converter.parse(str(fp), format=m21fmt, forceSource=True)
        if isinstance(sc, stream.Opus):
            sc = sc.scores[0] if len(sc.scores) == 1 else stream.Score(sc.scores)
        result["formats"][fmt] = {"parse": "ok", "features": features(sc),
                                  **compare(orig_t, note_sets(sc))}
    except Exception as e:
        result["formats"][fmt] = {"parse": f"ERR: {type(e).__name__}: {str(e)[:200]}"}
        (OUT / f"rt_{fmt}.err.txt").write_text(traceback.format_exc())
    result["formats"][fmt]["secs"] = round(time.time() - t0, 1)

# ABC again with converter21's ABC reader (music21's native reader ignores w: lyrics)
converter21.register(converter21.ConverterName.ABC)
for fmt in ("abc_xml2abc", "abc_c21"):
    fp = OUT / f"{fmt}.abc"
    if not fp.exists():
        continue
    key = f"{fmt}@c21reader"
    try:
        sc = converter.parse(str(fp), format="abc", forceSource=True)
        if isinstance(sc, stream.Opus):
            sc = sc.scores[0]
        result["formats"][key] = {"parse": "ok", "features": features(sc),
                                  **compare(orig_t, note_sets(sc))}
    except Exception as e:
        result["formats"][key] = {"parse": f"ERR: {type(e).__name__}: {str(e)[:200]}"}
        (OUT / f"rt_{key}.err.txt").write_text(traceback.format_exc())

fp = OUT / "miditext.txt"
if fp.exists():
    result["formats"]["miditext"] = {"parse": "ok",
                                     **compare(orig_t, parse_miditext(fp.read_text()))}

fp = OUT / "sc_compact.json"
if fp.exists():
    try:
        sc = compact_format.decode(fp.read_text())
        result["formats"]["sc_compact"] = {"parse": "ok", "features": features(sc),
                                           **compare(orig_t, note_sets(sc))}
    except Exception as e:
        result["formats"]["sc_compact"] = {"parse": f"ERR: {type(e).__name__}: {str(e)[:200]}"}
        (OUT / "rt_sc_compact.err.txt").write_text(traceback.format_exc())

(OUT / "roundtrip.json").write_text(json.dumps(result, indent=1, default=str))
bad = {k: v.get("exact_recall") if v["parse"] == "ok" else v["parse"][:60]
       for k, v in result["formats"].items()}
print(SRC.stem, json.dumps(bad, default=str))
