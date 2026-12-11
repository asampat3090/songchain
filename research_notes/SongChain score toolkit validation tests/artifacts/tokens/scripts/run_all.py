"""Run convert_one.py (or another per-score script) over the corpus in parallel subprocesses.

Usage: python -I run_all.py <tokens_dir> <script.py> [timeout_s]
"""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

T = Path(sys.argv[1])
SCRIPT = Path(sys.argv[2])
TIMEOUT = int(sys.argv[3]) if len(sys.argv) > 3 else 900
XML2ABC = T / "downloads/xml2abc/xml2abc_177/xml2abc.py"


def run(src: Path):
    out = T / "out" / src.stem
    cmd = [sys.executable, "-I", str(SCRIPT), str(src), str(out), str(XML2ABC)]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
        msg = r.stdout.strip().splitlines()[-1:] or [f"EXIT {r.returncode}: {r.stderr[-400:]}"]
        if r.returncode:
            (out).mkdir(parents=True, exist_ok=True)
            (out / f"{SCRIPT.stem}.crash.txt").write_text(r.stderr)
            msg = [f"{src.stem} CRASH {r.returncode}: {r.stderr.strip().splitlines()[-1:]}"]
        return msg[0]
    except subprocess.TimeoutExpired:
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{SCRIPT.stem}.timeout.txt").write_text(f"timeout {TIMEOUT}s")
        return f"{src.stem} TIMEOUT"


with ThreadPoolExecutor(max_workers=6) as ex:
    for line in ex.map(run, sorted((T / "corpus").glob("*.musicxml"))):
        print(line, flush=True)
