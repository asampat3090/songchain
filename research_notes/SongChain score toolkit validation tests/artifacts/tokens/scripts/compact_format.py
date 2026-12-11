"""Candidate compact agent format ("SC-JSON"): JSON skeleton, one string per measure-voice.

Encoding (per measure-voice string, space-separated events):
  C#4/1          note, pitch (music21 spelling, '-' = flat) / quarterLength (fraction ok: 1/3)
  C4,E4,G4/2     chord
  r/1/2          rest           s/1 = invisible spacer (gap in voice)
  C4/g           grace note (no duration)
  suffixes after duration:  ~ tie-start/continue  . staccato  > accent  ^ marcato
                            _ tenuto  @ fermata   'syl   lyric (one ' per verse, '+' = space)
  !f             dynamic at the current position
  $Cmaj7         chord symbol at the current position
Measure object: {"n":1, "ts":"3/4", "key":-2, "clef":"G2", "len":"1", "v":["...", "..."]}
  ts/key/clef only when they change; len only when the bar length differs from ts.
Dropped by design: slurs, hairpins, tempo/text directions, layout, beaming, stems, ornaments.
"""

import json
import re
from fractions import Fraction

from music21 import (
    articulations,
    chord,
    clef,
    duration,
    dynamics,
    expressions,
    harmony,
    key,
    meter,
    note,
    stream,
    tie,
)

ART = {
    articulations.Staccato: ".",
    articulations.Accent: ">",
    articulations.StrongAccent: "^",
    articulations.Tenuto: "_",
}
ART_REV = {v: k for k, v in ART.items()}


def _ql(x) -> str:
    f = Fraction(x).limit_denominator(1000)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _event(n) -> str:
    if isinstance(n, note.Rest):
        body = "r"
    elif isinstance(n, chord.Chord):
        body = ",".join(p.nameWithOctave for p in n.pitches)
    else:
        body = n.pitch.nameWithOctave
    dur = "g" if n.duration.isGrace else _ql(n.quarterLength)
    suf = ""
    if n.tie is not None and n.tie.type in ("start", "continue"):
        suf += "~"
    for a in n.articulations:
        for cls, ch in ART.items():
            if type(a) is cls:
                suf += ch
    if any(isinstance(e, expressions.Fermata) for e in n.expressions):
        suf += "@"
    for ly in n.lyrics:
        if ly.rawText:
            suf += "'" + re.sub(r"\s", "+", ly.rawText).replace("'", "`")
    return f"{body}/{dur}{suf}"


def _voice_string(container, mstart_offsets_only=False) -> str:
    items = []
    cursor = Fraction(0)
    elems = sorted(
        [
            e
            for e in container.getElementsNotOfClass(stream.Voice)
            if isinstance(e, (note.GeneralNote, dynamics.Dynamic, harmony.ChordSymbol))
        ],
        key=lambda e: (Fraction(e.offset), 0 if not isinstance(e, note.GeneralNote) else 1),
    )
    for e in elems:
        off = Fraction(e.offset).limit_denominator(1000)
        if off > cursor:
            items.append(f"s/{_ql(off - cursor)}")
            cursor = off
        if isinstance(e, harmony.ChordSymbol):
            fig = e.figure or ""
            items.append("$" + re.sub(r"\s", "+", fig))
        elif isinstance(e, dynamics.Dynamic):
            items.append("!" + str(e.value))
        else:
            if isinstance(e, note.Unpitched):
                continue
            items.append(_event(e))
            if not e.duration.isGrace:
                cursor = max(cursor, off + Fraction(e.quarterLength).limit_denominator(1000))
    return " ".join(items)


def encode(score) -> str:
    parts_out = []
    for p in score.parts:
        measures = list(p.getElementsByClass(stream.Measure))
        cur_ts = cur_key = cur_clef = None
        mlist = []
        for i, m in enumerate(measures):
            mo = {"n": m.number}
            ts = m.timeSignature
            if ts is not None and ts.ratioString != cur_ts:
                cur_ts = ts.ratioString
                mo["ts"] = cur_ts
            ks = m.keySignature
            if ks is not None and ks.sharps != cur_key:
                cur_key = ks.sharps
                mo["key"] = cur_key
            c = m.clef
            if c is not None:
                cs = f"{c.sign}{c.line or ''}" + (
                    f"{c.octaveChange:+d}" if c.octaveChange else ""
                )
                if cs != cur_clef:
                    cur_clef = cs
                    mo["clef"] = cs
            if i + 1 < len(measures):
                length = Fraction(measures[i + 1].offset) - Fraction(m.offset)
            else:
                length = Fraction(m.highestTime)
            bar = Fraction(meter.TimeSignature(cur_ts).barDuration.quarterLength) if cur_ts else None
            if bar is None or length.limit_denominator(1000) != bar:
                mo["len"] = _ql(length)
            voices = list(m.voices)
            vs = [_voice_string(v) for v in voices] if voices else []
            top = _voice_string(m)
            if top or not vs:
                vs = [top] + vs
            mo["v"] = vs
            mlist.append(mo)
        parts_out.append({"name": p.partName or p.id, "m": mlist})
    doc = {"title": score.metadata.title if score.metadata else None, "parts": parts_out}
    return json.dumps(doc, ensure_ascii=False, separators=(",", ":"))


def _dur(tok: str):
    return Fraction(tok)


def _parse_event(tok: str):
    """Return a music21 object for one event token."""
    if tok.startswith("!"):
        return dynamics.Dynamic(tok[1:])
    if tok.startswith("$"):
        try:
            return harmony.ChordSymbol(tok[1:].replace("+", " "))
        except Exception:
            return harmony.NoChord()
    body, rest = tok.split("/", 1)
    # duration = leading run of [0-9/] or 'g'; rest is suffix
    i = 0
    if rest.startswith("g"):
        dur_s, i = "g", 1
    else:
        while i < len(rest) and (rest[i].isdigit() or rest[i] == "/"):
            i += 1
        dur_s = rest[:i]
    suf = rest[i:]
    lyrics = []
    if "'" in suf:
        suf, *lyrics = suf.split("'")
    if body in ("r", "s"):
        n = note.Rest()
        if body == "s":
            n.style.hideObjectOnPrint = True
    elif "," in body:
        n = chord.Chord(body.split(","))
    else:
        n = note.Note(body)
    if dur_s == "g":
        n.duration = duration.Duration(1 / 2)
        n = n.getGrace()
    else:
        n.quarterLength = _dur(dur_s)
    for ch in suf:
        if ch == "~":
            n.tie = tie.Tie("start")
        elif ch == "@":
            n.expressions.append(expressions.Fermata())
        elif ch in ART_REV:
            n.articulations.append(ART_REV[ch]())
    for ly in lyrics:
        n.addLyric(ly.replace("+", " ").replace("`", "'"), applyRaw=True)
    return n


def decode(text: str):
    doc = json.loads(text)
    sc = stream.Score()
    for pd in doc["parts"]:
        p = stream.Part()
        p.partName = pd["name"]
        running = Fraction(0)
        cur_ts = None
        for mo in pd["m"]:
            m = stream.Measure(number=mo["n"])
            if "ts" in mo:
                cur_ts = mo["ts"]
                m.timeSignature = meter.TimeSignature(cur_ts)
            if "key" in mo:
                m.keySignature = key.KeySignature(mo["key"])
            if "clef" in mo:
                try:
                    sign, line = mo["clef"][0], mo["clef"][1:2]
                    m.clef = clef.clefFromString(sign + line)
                except Exception:
                    pass
            vstrs = mo["v"]
            containers = []
            if len(vstrs) == 1:
                containers = [m]
            else:
                for _ in vstrs:
                    v = stream.Voice()
                    m.insert(0, v)
                    containers.append(v)
            for cont, vs in zip(containers, vstrs):
                off = Fraction(0)
                for tok in vs.split():
                    obj = _parse_event(tok)
                    cont.insert(off, obj)
                    if isinstance(obj, note.GeneralNote) and not obj.duration.isGrace:
                        off += Fraction(obj.quarterLength).limit_denominator(1000)
            for cont in containers:
                for r in [r for r in cont.getElementsByClass(note.Rest) if r.style.hideObjectOnPrint]:
                    cont.remove(r)
            length = (
                _dur(mo["len"])
                if "len" in mo
                else Fraction(meter.TimeSignature(cur_ts).barDuration.quarterLength)
            )
            p.insert(running, m)
            running += length
        sc.insert(0, p)
    return sc
