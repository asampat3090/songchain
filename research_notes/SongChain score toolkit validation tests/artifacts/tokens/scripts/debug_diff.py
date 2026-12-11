"""Show the first triple mismatches between the original and one re-parsed format.
Usage: python -I debug_diff.py <score.musicxml> <converted file> <m21 format> [c21]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import converter21
from music21 import converter
converter21.register(converter21.ConverterName.HUMDRUM, converter21.ConverterName.MEI)
if len(sys.argv) > 4:
    converter21.register(converter21.ConverterName.ABC)
from roundtrip_helpers import triples  # noqa
o = triples(converter.parse(sys.argv[1], format="musicxml"))
r = triples(converter.parse(sys.argv[2], format=sys.argv[3], forceSource=True))
a, b = sorted((o - r).elements()), sorted((r - o).elements())
print(len(a), "missing;", len(b), "extra")
print("missing:", [(float(x), p, float(d)) for x, p, d in a[:12]])
print("extra:  ", [(float(x), p, float(d)) for x, p, d in b[:12]])
