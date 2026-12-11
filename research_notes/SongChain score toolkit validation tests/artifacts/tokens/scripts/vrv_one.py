"""Verovio conversions in an isolated process (verovio can abort() on some inputs).

Usage: python -I vrv_one.py <score.musicxml> <outdir> <mode: pages|mei|kern>
Prints the page count (pages) or writes mei_vrv.mei / kern_vrv.krn.
"""
import contextlib
import os
import sys
from pathlib import Path

import verovio

src, out, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
raw = src.read_text(encoding="utf-8")
tk = verovio.toolkit()
if mode == "kern":
    tk.setOptions({"inputFrom": "musicxml-hum"})
with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
    ok = tk.loadData(raw)
if not ok:
    sys.exit("verovio loadData failed")
if mode == "pages":
    print(tk.getPageCount())
elif mode == "mei":
    (out / "mei_vrv.mei").write_text(tk.getMEI({"removeIds": True}), encoding="utf-8")
else:
    (out / "kern_vrv.krn").write_text(tk.getHumdrumBuffer(), encoding="utf-8")
