"""Convert one MusicXML score into every candidate text format.

Usage: python -I convert_one.py <score.musicxml> <outdir> <xml2abc.py>
Writes <outdir>/<format>.<ext> and <outdir>/status.json ({format: "ok" | "ERR: ..."}).
"""

import copy
import json
import re
import subprocess
import sys
import tempfile
import time
import traceback
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import converter21  # noqa: E402
import mido  # noqa: E402
from music21 import repeat, bar, converter, note, chord, spanner, stream, harmony, expressions  # noqa: E402

import compact_format  # noqa: E402

converter21.register(converter21.ConverterName.HUMDRUM, converter21.ConverterName.MEI)

SRC, OUT, XML2ABC = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
status, timing = {}, {}
raw = SRC.read_text(encoding="utf-8")

LAYOUT_TAGS = {"defaults", "credit", "print", "identification", "sound", "midi-instrument",
               "midi-device", "virtual-instrument", "work", "movement-number"}
LAYOUT_ATTRS = re.compile(
    r"^(default-[xy]|relative-[xy]|width|color|font-.*|halign|valign|justify|bezier-.*|"
    r"placement|print-object|stem-length|id|system-distance|.*-distance)$"
)


def step(name, ext):
    def deco(fn):
        t0 = time.time()
        try:
            text = fn()
            if not text or not text.strip():
                raise RuntimeError("empty output")
            (OUT / f"{name}.{ext}").write_text(text, encoding="utf-8")
            status[name] = "ok"
        except Exception as e:  # record, keep going
            status[name] = f"ERR: {type(e).__name__}: {str(e)[:200]}"
            (OUT / f"{name}.err.txt").write_text(traceback.format_exc())
        timing[name] = round(time.time() - t0, 2)
        return fn

    return deco


@step("musicxml_raw", "musicxml")
def _():
    return raw


@step("musicxml_stripped", "musicxml")
def _():
    return re.sub(r">\s+<", "><", raw).strip()


@step("musicxml_min", "musicxml")
def _():
    """Semantic MusicXML: drop layout/credits/encoding/playback elements and layout attrs."""
    root = ET.fromstring(raw.encode("utf-8"))
    for parent in root.iter():
        for child in list(parent):
            if child.tag in LAYOUT_TAGS:
                parent.remove(child)
    for el in root.iter():
        for a in list(el.attrib):
            if LAYOUT_ATTRS.match(a):
                del el.attrib[a]
        if el.text and not el.text.strip():
            el.text = None
        if el.tail and not el.tail.strip():
            el.tail = None
    return ET.tostring(root, encoding="unicode")


@step("abc_xml2abc", "abc")
def _():
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(
            [sys.executable, "-I", str(XML2ABC), "-o", td, str(SRC)],
            capture_output=True, text=True, timeout=300,
        )
        outs = list(Path(td).glob("*.abc"))
        if not outs:
            raise RuntimeError(f"xml2abc produced nothing: {r.stderr[-300:]}")
        return outs[0].read_text(encoding="utf-8", errors="replace")


t0 = time.time()
score = converter.parse(str(SRC), format="musicxml")
timing["m21_parse"] = round(time.time() - t0, 2)


def m21_write(fmt, ext):
    with tempfile.TemporaryDirectory() as td:
        fp = Path(td) / f"x.{ext}"
        res = score.write(fmt, fp=str(fp))
        return Path(res).read_text(encoding="utf-8", errors="replace")


@step("abc_c21", "abc")
def _():
    converter21.register(converter21.ConverterName.ABC)
    try:
        return m21_write("abc", "abc")
    finally:
        converter21.unregister(converter21.ConverterName.ABC) if hasattr(
            converter21, "unregister") else None


@step("kern_c21", "krn")
def _():
    return m21_write("humdrum", "krn")


@step("mei_c21", "mei")
def _():
    return m21_write("mei", "mei")


def vrv(mode):
    r = subprocess.run([sys.executable, "-I", str(Path(__file__).parent / "vrv_one.py"),
                        str(SRC), str(OUT), mode], capture_output=True, text=True, timeout=600)
    if r.returncode:
        err = (r.stderr.strip().splitlines() or [f"exit {r.returncode}"])[-1]
        raise RuntimeError(f"verovio exit {r.returncode}: {err[:200]}")
    return r.stdout.strip()


try:
    pages = int(vrv("pages"))
except Exception as e:
    pages = None
    status["vrv_pages"] = f"ERR: {e}"


@step("mei_vrv", "mei")
def _():
    vrv("mei")
    return (OUT / "mei_vrv.mei").read_text(encoding="utf-8")


@step("kern_vrv", "krn")
def _():
    vrv("kern")
    return (OUT / "kern_vrv.krn").read_text(encoding="utf-8")


@step("lilypond_m21", "ly")
def _():
    """music21's own .ly writer; the lilypond binary is absent, so skip its version probe."""
    from music21.lily import translate as lt
    from music21.lily import lilyObjects as lyo

    def fake_setup(self):
        self.majorVersion, self.minorVersion = "2", "24"
        self.versionString = (self.topLevelObject.backslash + "version "
                              + self.topLevelObject.quoteString("2.24"))
        self.versionScheme = lyo.LyEmbeddedScm(self.versionString)
        self.headerScheme = lyo.LyEmbeddedScm(self.bookHeader)
        self.backendString = "-dbackend="

    lt.LilypondConverter.setupTools = fake_setup
    return m21_write("lily", "ly")


@step("miditext", "txt")
def _():
    """MIDI-as-text: music21 -> .mid -> mido; one 'pitch start dur vel' line per note (beats)."""
    with tempfile.TemporaryDirectory() as td:
        fp = Path(td) / "x.mid"
        # chord symbols are not notes; music21 would otherwise realize them as MIDI chords
        sc2 = copy.deepcopy(score)
        for el in list(sc2.recurse().getElementsByClass(harmony.ChordSymbol)):
            el.activeSite.remove(el)
        # keep notated order (music21's MIDI writer would otherwise unroll repeats)
        for el in list(sc2.recurse().getElementsByClass(
                (spanner.RepeatBracket, repeat.RepeatExpression))):
            el.activeSite.remove(el)
        for m in sc2.recurse().getElementsByClass(stream.Measure):
            for side in ("leftBarline", "rightBarline"):
                if isinstance(getattr(m, side), bar.Repeat):
                    setattr(m, side, bar.Barline("regular"))
        sc2.write("midi", fp=str(fp))
        mf = mido.MidiFile(str(fp))
        tpq = mf.ticks_per_beat
        lines = []
        for ti, tr in enumerate(mf.tracks):
            t, on, notes = 0, {}, []
            for msg in tr:
                t += msg.time
                if msg.type == "note_on" and msg.velocity > 0:
                    on.setdefault((msg.channel, msg.note), []).append((t, msg.velocity))
                elif msg.type in ("note_off", "note_on"):
                    lst = on.get((msg.channel, msg.note))
                    if lst:
                        st, v = lst.pop(0)
                        notes.append((st, msg.note, t - st, v))
            if notes:
                lines.append(f"# track {ti}")
                for st, p, d, v in sorted(notes):
                    lines.append(f"{p} {round(st / tpq, 3):g} {round(d / tpq, 3):g} {v}")
        return "\n".join(lines) + "\n"


@step("events_json_verbose", "json")
def _():
    """Naive JSON: one object per note (what an agent might emit without a schema)."""
    out = []
    for pi, p in enumerate(score.parts):
        for n in p.recurse().notes:
            if isinstance(n, (harmony.ChordSymbol, note.Unpitched)):
                continue
            m = n.getContextByClass(stream.Measure)
            ps = [x.nameWithOctave for x in (n.pitches if isinstance(n, chord.Chord) else [n.pitch])]
            for pn in ps:
                out.append({
                    "part": pi, "measure": m.number if m else None,
                    "onset": round(float(n.getOffsetInHierarchy(p)), 4),
                    "pitch": pn, "duration": round(float(n.quarterLength), 4),
                })
    return json.dumps(out, separators=(",", ":"))


@step("sc_compact", "json")
def _():
    return compact_format.encode(score)


meta = {
    "parts": len(score.parts),
    "measures": max((len(p.getElementsByClass(stream.Measure)) for p in score.parts), default=0),
    "notes": sum(len(c.pitches) if isinstance(c, chord.Chord) else 1
                 for c in score.recurse().notes
                 if not isinstance(c, (note.Unpitched, harmony.ChordSymbol))),
    "vrv_pages": pages,
}
(OUT / "status.json").write_text(json.dumps({"status": status, "timing": timing, "meta": meta},
                                            indent=1))
print(SRC.stem, {k: v for k, v in status.items() if v != "ok"} or "all ok", meta)
