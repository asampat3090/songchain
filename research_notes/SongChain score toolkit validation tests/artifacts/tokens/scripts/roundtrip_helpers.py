"""Note-set extraction shared by roundtrip_one.py and debug_diff.py."""
from collections import Counter
from fractions import Fraction

from music21 import chord, harmony, note, stream


def q(x):
    return Fraction(x).limit_denominator(480)


def note_sets(sc):
    """Sounding notes (ties merged), all parts pooled, as three multisets:
    abs:   (absolute onset, midi, dur)         strict; one slipped bar shifts everything after
    local: (measure ordinal, onset-in-bar, midi, dur)   robust to bar-length drift
    pd:    (midi, dur)                          ignores timing entirely
    """
    try:
        st = sc.stripTies(matchByPitch=True)
    except Exception:
        st = sc
    absn, local, pd = Counter(), Counter(), Counter()
    for p in (list(st.parts) or [st]):
        measures = list(p.getElementsByClass(stream.Measure))
        units = [(i, m) for i, m in enumerate(measures)] or [(0, p)]
        for mi, m in units:
            for n in m.recurse().notes:
                if isinstance(n, (harmony.ChordSymbol, note.Unpitched)):
                    continue
                off = q(n.getOffsetInHierarchy(p))
                loc = q(n.getOffsetInHierarchy(m))
                dur = q(n.quarterLength)
                for pt in (n.pitches if isinstance(n, chord.Chord) else [n.pitch]):
                    mid = round(pt.ps)
                    absn[(off, mid, dur)] += 1
                    local[(mi, loc, mid, dur)] += 1
                    pd[(mid, dur)] += 1
    return {"abs": absn, "local": local, "pd": pd}


def triples(sc):
    return note_sets(sc)["abs"]
