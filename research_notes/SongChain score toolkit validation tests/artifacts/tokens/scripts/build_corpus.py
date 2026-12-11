"""Copy the selected scores into corpus/<id>.musicxml as uncompressed MusicXML text.

Original bytes are kept (no re-export): .mxl archives are unzipped, .xml/.musicxml copied.
Usage: python -I build_corpus.py <tokens_dir>
"""

import csv
import shutil
import sys
import zipfile
from pathlib import Path

from music21 import corpus

TOKENS = Path(sys.argv[1])
W3C = TOKENS / "downloads/w3c"
MS = TOKENS / "downloads/musescore"

# (id, source, path-or-corpus-name, category)
SELECTION = [
    # solo piano
    ("joplin_maple_leaf", "music21", "joplin/maple_leaf_rag.mxl", "piano"),
    ("mozart_k545_expo", "music21", "mozart/k545/movement1_exposition.mxl", "piano"),
    ("schoenberg_op19_2", "music21", "schoenberg/opus19/movement2.mxl", "piano"),
    ("clara_polonaise1", "music21", "schumann_clara/polonaise_op1n1.mxl", "piano"),
    ("w3c_mozart_sonata", "w3c", "MozartPianoSonata.musicxml", "piano"),
    # lead sheets / songs with lyrics
    ("leadsheet_berlin", "music21", "leadSheet/berlinAlexandersRagtime.mxl", "leadsheet"),
    ("leadsheet_foster", "music21", "leadSheet/fosterBrownHair.mxl", "leadsheet"),
    ("w3c_brooke_west", "w3c", "BrookeWestSample.musicxml", "leadsheet"),
    ("aloha_oe", "music21", "liliuokalani/aloha_oe.mxl", "song"),
    ("lift_every_voice", "music21", "johnson_j_r/lift_every_voice.mxl", "song"),
    ("verdi_donna_mobile", "music21", "verdi/laDonnaEMobile.mxl", "song"),
    ("handel_lascia", "music21", "handel/rinaldo/Lascia_chio_pianga.mxl", "song"),
    ("w3c_schubert_ave", "w3c", "SchbAvMaSample.musicxml", "song"),
    ("w3c_dichterliebe01", "w3c", "Dichterliebe01.musicxml", "song"),
    ("w3c_faure_reve", "w3c", "FaurReveSample.musicxml", "song"),
    ("w3c_beethoven_angeliebte", "w3c", "BeetAnGeSample.musicxml", "song"),
    ("w3c_debussy_mandoline", "w3c", "DebuMandSample.musicxml", "song"),
    # choral
    ("bach_bwv66_6", "music21", "bach/bwv66.6.mxl", "choral"),
    ("webern_dormi_jesu", "music21", "webern/webern_dormi_jesu_op_16_no_2.mxl", "choral"),
    ("w3c_binchois", "w3c", "Binchois.musicxml", "choral"),
    # chamber / string quartet
    ("mozart_k80_1", "music21", "mozart/k80/movement1.mxl", "quartet"),
    ("haydn_op74n1_1", "music21", "haydn/opus74no1/movement1.mxl", "quartet"),
    ("beethoven_op18n1_1", "music21", "beethoven/opus18no1/movement1.mxl", "quartet"),
    ("w3c_mozart_trio", "w3c", "MozartTrio.musicxml", "chamber"),
    ("w3c_telemann", "w3c", "Telemann.musicxml", "chamber"),
    # orchestral / large ensemble
    ("w3c_actor_prelude", "w3c", "ActorPreludeSample.musicxml", "orchestral"),
    ("w3c_mahler_fage4", "w3c", "MahlFaGe4Sample.musicxml", "orchestral"),
    ("weber_concertino", "music21", "weber/concertino_clarinet.mxl", "orchestral"),
    # monophonic / other
    ("w3c_saltarello", "w3c", "Saltarello.musicxml", "monophonic"),
    ("w3c_chant", "w3c", "Chant.musicxml", "monophonic"),
    ("w3c_echigo_jishi", "w3c", "Echigo-Jishi.musicxml", "chamber"),
    # guitar (MuseScore import/export test fixture, notation + TAB staff)
    ("musescore_guitar_tabs", "musescore", "testTabs_ref.xml", "guitar"),
]


def read_xml_bytes(path: Path) -> bytes:
    if path.suffix == ".mxl":
        with zipfile.ZipFile(path) as z:
            names = [
                n
                for n in z.namelist()
                if not n.startswith("META") and n.lower().endswith((".xml", ".musicxml"))
            ]
            return z.read(names[0])
    return path.read_bytes()


def main():
    out = TOKENS / "corpus"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    rows = []
    for sid, src, ref, cat in SELECTION:
        if src == "music21":
            path = Path(str(corpus.getWork(ref)))
        elif src == "w3c":
            path = W3C / ref
        else:
            path = MS / ref
        data = read_xml_bytes(path)
        (out / f"{sid}.musicxml").write_bytes(data)
        rows.append({"id": sid, "source": src, "ref": ref, "category": cat})
    with open(TOKENS / "corpus_manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} scores written to {out}")


if __name__ == "__main__":
    main()
