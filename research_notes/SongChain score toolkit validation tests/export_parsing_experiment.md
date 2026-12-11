# Test 2: How reliably do open-source Python libraries parse real MusicXML exported by Sibelius, Dorico, Finale, MuseScore and others? (hands-on experiment, 14 Oct 2026)

**Experiment artefacts.** Everything is under `/private/tmp/claude-501/-Users-anand-code-songchain/cd64b2fc-a7e5-4da0-8511-113ffeae9c58/scratchpad/validation/parsing/` (called `$P` below). This is a session scratchpad, so copy it out if it should be kept.
- Harness: `$P/scripts/harness.py`. It runs each (file, library) pair in its own `python -I` subprocess with a 240 s timeout, and it computes a raw-XML "ground truth" with lxml (entity resolution and network access off), including MusicXML 4.1 XSD validation.
- Helper scripts: `$P/scripts/inventory.py` (reads `<encoding><software>`), `select_corpus.py`, `analyze.py`, `overall.py`, `cross_exporter.py`, `mismatches.py`.
- Raw per-file, per-library results (1,720 rows = 430 files x 4 analysers): `$P/results_raw.csv`.
- Derived tables: `$P/summary.md`, `$P/summary_by_exporter_lib.csv`, `$P/overall.txt`, `$P/cross_exporter.md`.
- File inventory (6,195 MusicXML files classified by exporter): `$P/inventory_all.csv`. Sampled corpus, with source repo URL per file: `$P/corpus_selection.csv`.
- Library versions (the latest on PyPI as of 14 Oct 2026): music21 10.5.0 (released 2026-06-17), partitura 1.9.0 (2026-05-25), verovio 6.3.0 (2026-08-19). Python 3.13, macOS. Sources: [PyPI music21](https://pypi.org/project/music21/), [PyPI partitura](https://pypi.org/project/partitura/), [PyPI verovio](https://pypi.org/project/verovio/).

**What "fidelity" means here.** For each file the harness computes reference values straight from the XML:
- part, staff and measure counts;
- non-grace pitched/unpitched note count;
- per-part duration in quarter notes, computed by walking `<duration>`, `<backup>`, `<forward>` and `<chord/>`;
- per-measure fill compared with the time signature;
- feature counts (ties, tuplets, grace notes, `<harmony>`, lyrics, dynamics, transposing parts, multi-measure rests, repeats, endings).

Each library's parsed model is then compared with those values:
- music21: `Score` / `PartStaff` objects;
- partitura: `Score` / `Part` objects;
- verovio: the imported MEI from `getMEI()`, plus `renderToTimemap()` for duration.

"Core-faithful" means parts, measures, notes and total duration all match exactly. The ground truth is my own heuristic, so treat small differences with care. Every mismatch class reported below was checked by hand on at least one file.

## Corpus: which real exports were collected, and from where?

### Takeaway
I collected 430 real MusicXML/.mxl files where the `<software>` tag identifies the exporter, at least 30 per exporter for 11 exporter classes, from 15 public sources. Coverage is strong for Sibelius (native and Dolet), Finale, Dorico, MuseScore 1–4, Noteflight, Flat, Notion and Guitar Pro. The Flat, Notion and Noteflight samples are each dominated by one user's repository.

### Cited Findings
- The sampled corpus is stratified per exporter and round-robins across sources (seed 42). See [corpus_selection.csv]($P/corpus_selection.csv) and [summary.md]($P/summary.md):

  | Exporter class | Files | Main sources | Versions seen |
  |---|---|---|---|
  | Sibelius native ("Direct export, not from Dolet") | 43 | eNote feature tests (13), EMMSAP (7), rock3125 (7), stringsync (7), music21 corpus (6), MuseScore test data (3) | Sibelius 7.0 to 24.10 (2024.10) |
  | Sibelius + Dolet plug-in | 43 | eNote (13), EMMSAP (10), music21 corpus (9), MuseScore test data (9) | Sibelius 5.2 to 2023.11, Dolet 6–8.3 |
  | Dorico | 60 | eNote (30), bacor/editions (10), EMMSAP (9), kthtes/Scores (9), Smashcima issue file (1) | Dorico 4.3.20 to 5.1.60 |
  | Finale | 43 | eNote (13), EMMSAP (7), stringsync (6), music21 corpus (6), MuseScore test data (6), W3C (5) | Finale 2002 to v28 (Windows and Mac, incl. Dolet Light) |
  | MuseScore 1/2 | 30 | EMMSAP, stringsync, music21 corpus | 1.1 to 2.3.2 |
  | MuseScore 3 | 30 | EMMSAP, stringsync, MuseScore test data, partitura tests, Smashcima | 3.4 to 3.6.2 |
  | MuseScore 4 | 61 | eNote (31), MuseScore test data (11), partitura tests (10), bacor (6) | 4.0.1 to 4.5 |
  | Noteflight | 30 | SyntaxBlitz site (22), MuseScore test data (5) | 0.3.1 to 0.4 |
  | Flat | 30 | ikori-meimoto/my-music-repo (30) | "Flat" (no version) |
  | Notion | 30 | rock3125/compositions (30) | Notion 4.0, 5.0, 6.8.2 |
  | Guitar Pro | 30 | sergemoose (14), visvar/rhythm-vis (13), stringsync (3) | GP 5, 7.5.5, 7.6, 8.0.2 |

- The best controlled source is eNote GmbH's "scorewriter-comparison" repo: 14 feature tests (articulations, dynamics, repeats, time signatures, ornaments and so on), each exported from Dorico 4/5, Finale v25, MuseScore 4.0/4.1 and Sibelius 2022.12, with Sibelius exported both natively and through the Dolet 8.3 plug-in — [eNote-GmbH/scorewriter-comparison](https://github.com/eNote-GmbH/scorewriter-comparison) (commit 03896bf, Sep 2023).
- The best real-world multi-exporter source is EMMSAP, Michael Cuthbert's early-music corpus (3,719 files). It mixes MuseScore 3, Sibelius, Sibelius+Dolet, Finale, Dorico and SmartScore OMR exports — [cuthbertLab/emmsap](https://github.com/cuthbertLab/emmsap).
- Other sources:
  - [music21 bundled corpus](https://github.com/cuthbertLab/music21/tree/master/music21/corpus) (Finale, Dolet and Sibelius exports of Bach, Beethoven, Mozart, Monteverdi, trecento pieces);
  - [MuseScore importer test data](https://github.com/musescore/MuseScore/tree/master/src/importexport/musicxml/tests/data), including bug-repro files from Sibelius, Finale and Noteflight such as `testSibOttavas.xml` and `testFinaleInstr.xml`;
  - [partitura test data](https://github.com/CPJKU/partitura/tree/main/tests/data);
  - [W3C musicxml repo](https://github.com/w3c-cg/musicxml) (test files plus the MusicXML 4.1 XSD used for validation);
  - [Smashcima shark_tank](https://github.com/OMR-Research/Smashcima) (a Dorico export attached to a GitHub issue);
  - [bacor/editions](https://github.com/bacor/editions) (Dorico 5 and MuseScore 4 critical editions);
  - [kthtes/Scores](https://github.com/kthtes/Scores) (Dorico 5 orchestral part extracts);
  - [rock3125/compositions](https://github.com/rock3125/compositions) (Notion 4–6 and Sibelius orchestral scores, up to 18,468 notes per file);
  - [stringsync/musicxml](https://github.com/stringsync/musicxml) (mixed exporters);
  - [ikori-meimoto/my-music-repo](https://github.com/ikori-meimoto/my-music-repo) (Flat);
  - [SyntaxBlitz site](https://github.com/SyntaxBlitz/syntaxblitz.github.io) (Noteflight);
  - [visvar/rhythm-vis](https://github.com/visvar/rhythm-vis) and [sergemoose/rnn-music-generation](https://github.com/sergemoose/rnn-music-generation) (Guitar Pro).
- Excluded classes:
  - files tagged "MuseScore 0.7.0" in MuseScore's test directory (hand-written fixtures, 383 files);
  - files re-exported by music21;
  - files with no `<software>` tag (179);
  - SmartScore OMR output (879 in EMMSAP);
  - PDFtoMusic (15).

  See [inventory_all.csv]($P/inventory_all.csv).

### Inferences
- Exporter identification is reliable from `<software>`. Dolet-for-Finale ("Dolet Light") must be treated as Finale, and "Sibelius … Direct export, not from Dolet" as native Sibelius. A naive substring classifier gets this wrong, as my first pass did.
- The eNote files are not one score exported four ways. Each app's version was entered separately, so note and measure counts differ across apps for the "same" test (see [cross_exporter.md]($P/cross_exporter.md)). Same-content comparisons are only valid within an app: Dorico 4 vs 5, MuseScore 4.0 vs 4.1, Sibelius native vs Dolet.

### Gaps
- No Dorico 6, MuseScore 4.6 or Sibelius 2025+ exports were found. The newest seen were Dorico 5.1.60, MuseScore 4.5 and Sibelius 24.10.
- No identifiable Capella, Encore, Overture, StaffPad, LilyPond-exported or Audiveris files beyond one or two each, so these were not measured.
- Flat (one repo), Notion (one composer) and Noteflight (mostly one site) are single-source samples, so they may reflect one user's habits.
- Large orchestral Dorico, Finale and Sibelius scores are under-represented next to choral and early music. IMSLP and forum attachments were not crawled.

## Parse success: does each library load the file, and how cleanly and quickly?

### Takeaway
All three libraries load almost everything: music21 96.0%, partitura 92.1% and verovio 98.4% of 430 files, and every file loads in at least one of them. Failures cluster by exporter: Flat breaks partitura (80% fail) and music21 (23% fail), and Dolet's UTF-16 `.mxl` breaks verovio. Parsing is fast (median 0.01–0.04 s per file), with one music21 pathological case at 70 s.

### Cited Findings
- Parse success and "clean" rate per exporter. Clean means no Python warnings and no stderr log lines; DeprecationWarnings are excluded. Source: [summary.md]($P/summary.md), [results_raw.csv]($P/results_raw.csv).

  | Exporter | n | music21 load / clean % | partitura load / clean % | verovio load / clean % |
  |---|---|---|---|---|
  | Sibelius native | 43 | 100 / 100 | 100 / 49 | 100 / 53 |
  | Sibelius + Dolet | 43 | 100 / 100 | 100 / 42 | **88** / 63 |
  | Dorico | 60 | 97 / 85 | 100 / 63 | 100 / 90 |
  | Finale | 43 | 98 / 98 | 95 / 56 | 100 / 79 |
  | MuseScore 1/2 | 30 | 100 / 100 | 97 / 67 | 100 / 97 |
  | MuseScore 3 | 30 | 100 / 97 | 100 / 67 | 100 / 93 |
  | MuseScore 4 | 61 | 92 / 90 | 98 / 62 | 100 / 85 |
  | Noteflight | 30 | 93 / 93 | 100 / 10 | 100 / 97 |
  | Flat | 30 | **77** / 67 | **20** / 0 | 100 / 93 |
  | Notion | 30 | 100 / 100 | 90 / 0 | 100 / 63 |
  | Guitar Pro | 30 | 100 / 100 | 90 / 33 | 93 / 23 |
  | **All 430** | | **96.0** / 93.3 | **92.1** / 44.7 | **98.4** / 76.7 |

- **music21 failures (17).** Source: [summary.md]($P/summary.md).
  - 7 Flat files: `TypeError: unsupported operand type(s) for +=: 'NoneType' and 'int'` in `xmlTransposeToInterval`. Flat writes `<transpose><chromatic>0</chromatic><octave-change>1</octave-change></transpose>` with no `<diatonic>` for glockenspiel, xylophone and celesta. That is schema-legal, and music21 crashes on it.
  - 2 MuseScore 4: `natural-flat` accidental, a valid MusicXML value, gives AccidentalException.
  - 1 MuseScore 4: accidental `other` (SMuFL).
  - 2 MuseScore 4: HarmonyException on a chord-symbol `6`.
  - 2 Noteflight: notehead `named` gives NotRestException.
  - 2 Dorico: time signature 4/256.
  - 1 Finale: time signature "3.5/8".
- **partitura failures (34).**
  - 29 files raise `AttributeError: 'UnpitchedNote' object has no attribute 'is_grace_chord'`: 24 Flat, 3 Guitar Pro, 2 Finale. It happens on any percussion chord (`<unpitched>` plus `<chord/>`), because the chord branch of the importer reads `prev_note.is_grace_chord`, which UnpitchedNote does not have.
  - 5 files raise KeyError on accidentals `flat-flat`, `sharp-sharp`, `quarter-sharp` and `other` (3 Notion, 1 MuseScore 4, 1 MuseScore 1/2).

  Source: [results_raw.csv]($P/results_raw.csv); partitura 1.9.0 `io/importmusicxml.py` lines ~1370–1390.
- **verovio failures (7).**
  - 5 Dolet-for-Sibelius `.mxl` files (music21-corpus Monteverdi madrigals) fail with `Warning: Cannot yet auto-detect format of UTF-16 data files`. Dolet writes UTF-16LE with a BOM. Verovio loads the 35 uncompressed UTF-16 `.musicxml` Dolet files fine, but not UTF-16 inside a zip.
  - 2 Guitar Pro files crash the process (abort or signal) after repeated `[Error] Adding 'artic' to a 'tabGrp'`.

  Source: [results_raw.csv]($P/results_raw.csv).
- Most partitura "warnings" are noise from its direction-text grammar: `error parsing "D.S. al Coda"`, `"pizz"`, `"molto"`, `ignoring direction type: metronome`, `not adding duplicate or conflicting tempo indication`. The meaningful ones are `Found repeat without start` (33 files) and `part-group N was not ended` (10 files). Source: [summary.md]($P/summary.md).
- Verovio warnings are usually meaningful:
  - `There are N ties left open`: 21 files, 12 of them Sibelius native;
  - `Unsupported direction-type`: 14;
  - `Syllable with underline extender under one single note`: 9, mostly Dolet;
  - `trill extender … could not be ended`: 7 Notion;
  - `Chord starting point has not been found`: 6 Guitar Pro;
  - `There are N hairpins left open`: 2 Dorico.

  Source: [summary.md]($P/summary.md).
- Parse time per file (successful loads; library import time excluded):
  - music21: median 0.022 s, p95 0.66 s, max 70.6 s;
  - partitura: median 0.012 s, p95 0.33 s, max 1.8 s;
  - verovio (load + MEI export): median 0.036 s, p95 0.57 s, max 3.9 s.

  The music21 70.6 s outlier is MuseScore 4.0's TimeSignaturesTest, which has unusual meters and about 2,128 quarter notes of empty bars. The 18,468-note Notion orchestral score took 1.8 s in partitura and 3.9 s in verovio. Source: [results_raw.csv]($P/results_raw.csv).
- 5% of files fail MusicXML 4.1 XSD validation:
  - Flat 20%: invented `<unpitched-set-hash>`, `<staff-tuning>` without `line`, misplaced `<duration>`;
  - Guitar Pro 13%: `<bar-style>` in the wrong place, type `32th`, an empty `<part>`;
  - Noteflight 10%: `<useDrumset>`, notehead `named`;
  - MuseScore 4 8%: `cut2` time symbol, empty `key-accidental`;
  - Dorico 3%: a score with no parts.

  Sibelius, Dolet, Finale, MuseScore 1–3 and Notion were 100% schema-valid. Source: [results_raw.csv]($P/results_raw.csv), `xsd_errors` column.

### Inferences
- "Loads without exception" is close to solved for the big four notation programs. Exceptions come from schema-legal but rarely used values (newer accidentals, `octave-change` without `diatonic`, unusual meters) and from the long-tail exporters (Flat, Guitar Pro, Notion).
- No single library is a safe default for loading. A toolkit that tries verovio, then music21, then partitura, or a pre-normalisation pass, would have loaded 100% of this corpus.
- Speed is not a constraint for agents: everything except one pathological case parses in under 4 s.

### Gaps
- The Guitar Pro verovio crash was not minimised into a reproducer.
- Warnings were counted but not individually triaged for whether they mean data loss.

## Fidelity: do parsed scores match the file's own content?

### Takeaway
Loading is not the same as understanding. On structure and note counts the libraries are good: music21 96.0%, verovio 91.6% and partitura 88.8% of all files match exactly. Once timing is included, only 87.0%, 84.4% and 79.1% are core-faithful, and only 65.6% of files are core-faithful in all three libraries at once (59.1% of real-world files, excluding the eNote tests). Feature-level fidelity varies a lot: partitura drops all lyrics, music21 drops note-attached dynamics and multi-measure rests, and verovio collapses multi-rest bars.

### Cited Findings
- Core fidelity for the main exporters: % of loaded files matching raw XML on parts / measures / notes / duration, and all four together. Verovio duration is compared only for files without repeats. Source: [summary.md]($P/summary.md).

  | Exporter | music21 (all-4 %) | partitura (all-4 %) | verovio (all-4 %) | all 3 libs faithful |
  |---|---|---|---|---|
  | Sibelius native | 91 (duration 91) | 86 (notes 95) | 67 (duration 65) | 60% |
  | Sibelius + Dolet | 100 | 93 | 95 | 77% |
  | Dorico | 83 (duration 83) | 98 | 75 (measures 83) | 73% |
  | Finale | 93 | 90 | 81 (notes 93) | 72% |
  | MuseScore 1/2 | 97 | 100 | 97 | 90% |
  | MuseScore 3 | 100 | 90 | 97 | 87% |
  | MuseScore 4 | 96 | 93 | 87 | 74% |
  | Noteflight | 96 | 87 | 97 | 83% |
  | Flat | 96 | 50 (of 6 loaded) | 90 | 3% |
  | Notion | 90 | 100 | 43 (duration 36) | 40% |
  | Guitar Pro | 63 (duration 63) | 89 | 61 (notes 75) | 40% |

  Overall core-faithful: music21 87.0%, partitura 84.4%, verovio 79.1%. Source: [overall.txt]($P/overall.txt).

- Feature agreement with raw XML: files where the library count equals the raw count, out of files containing the feature. Source: [summary.md]($P/summary.md), feature table.
  - **Lyrics.** partitura matched 0/all files: it does not import `<lyric>` at all. The importer only reads lyricist credits (partitura 1.9.0 `importmusicxml.py`). music21 matched 93/102, with small shortfalls in 6 of 19 Dorico files. Verovio matched 77/100: Dorico 7/19, Dolet 12/15, and it over-counts on elisions (MuseScore `testElision.xml`: 24 vs 8).
  - **Dynamics.** music21 matched 0/29 Notion files: Notion puts `<dynamics>` inside `<note><notations>`, which is legal MusicXML, and music21 ignores that placement. Verovio got all 96 in the file I checked by hand. music21 matched 4/28 Guitar Pro files, because GP repeats a `<direction><dynamics>` before every chord note. partitura matched between 0% and 40% per exporter.
  - **Multi-measure rests** (`<measure-style><multiple-rest>`). music21 0/9 and partitura 0/11 expose them; verovio 11/11 does.
  - **Chord symbols** (`<harmony>`). All libraries matched in almost all of the 15 files that have them.
  - **Ties.** music21 and verovio are near 100%. partitura only matched 11/23 Sibelius native files, 10/16 Dolet and 2/21 Notion. It pairs tie-start and tie-stop by pitch and exact time position, so dangling tie starts, and positions skewed by irregular bars, are dropped silently.
  - **Tuplets** and **grace notes** are near 100% for all three. Exception: verovio matched 3/8 Guitar Pro files on tuplets.
  - **Transposing instruments.** Mostly agree. Exception: music21 and verovio both report 0/11 Guitar Pro guitar parts as transposing even though the files carry `<transpose>`.
  - **Repeats.** music21 matched 0/15 Flat files (it reports more repeat barlines than the file has). Verovio, counting measure `@left`/`@right` repeat attributes, agreed in only 26/72 files overall.

- Concrete fidelity bugs confirmed by hand. Source: [results_raw.csv]($P/results_raw.csv).
  1. **Dorico "forward-only" empty bars break music21 timing.** In multi-rest spans Dorico writes bars with no `<note>` and only `<forward>` (with `<sound tempo>` offsets for gradual tempo changes). This affects 17% of the Dorico files (all the kthtes part extracts). music21 gives such a bar the length of the last `<sound>` offset (2.75 or 2.5 quarters in 3/4) instead of 3. Every later note in the part drifts: total 277.25 vs 282 quarters for one part, a different drift for another part of the same score, so parts no longer line up. partitura and verovio get 282.
  2. **Guitar Pro puts `<direction>` between `<chord/>` notes** (27% of GP files). music21 then stacks the chord notes in sequence instead of simultaneously, so a 4-bar exercise of half-note chords comes out as 92 quarters instead of 20. partitura is correct. Verovio logs `Chord starting point has not been found`.
  3. **Verovio collapses multi-measure rests into one MEI measure.** The Dorico part extracts gave 44 vs 94 measures and 99 vs 222, so measure indexing and anything attached to collapsed bars (such as "molto rit." text) diverge. music21 and partitura keep 94.
  4. **Verovio timemap ≠ notated duration in underfull bars.** 22 of the 57 verovio duration mismatches were in files with irregular bars. This is consistent with open verovio issue #3146 (full-measure rest duration ignored in partial measures, below).
  5. **Notion garbage durations.** One Notion file has a `<duration>` that makes a 4/4 bar about 29.8 million quarters long. partitura takes it literally; music21 gives a plausible 148.
  6. **Sibelius tuplet rounding.** In Sibelius's `Lindenbaum.xml` (music21 corpus), bars sum to 3.16797/3 quarters (divisions rounding).

- Within-app same-content comparisons, from the eNote corpus. Source: [cross_exporter.md]($P/cross_exporter.md).
  - Sibelius native and Sibelius+Dolet exports of the same DynamicsTest have identical notes and measures but different dynamics counts: 103 vs 109 `<dynamics>` elements.
  - Native Sibelius writes empty part names; Dolet writes `[Unnamed (treble staff)]`.
  - Dolet writes non-integer measure numbers (18 in RepeatsTest) and UTF-16.
  - Dorico 4.3 and 5.0, and MuseScore 4.0 and 4.1, produced identical counts. Exception: MuseScore 4.1 adds a measure in TimeSignaturesTest (23 vs 22).

### Inferences
- Roughly one file in three trips at least one of the three libraries on basic timing or structure. The causes are mostly predictable exporter idioms (forward-only bars, directions inside chords, notation-level dynamics, UTF-16, multi-rests), not random corruption.
- Each library has blind spots, and they don't overlap:
  - partitura: no lyrics, fragile ties, percussion chords crash;
  - music21: notation-level dynamics, forward-only bars, octave-only transposes, directions inside chords;
  - verovio: multi-rests collapse measures, timemap in partial bars, UTF-16 `.mxl`, GP tab crashes.

  A toolkit can't pick one library and assume fidelity. It needs either a canonicalising pre-pass or a cross-checked import.

### Gaps
- Pitch-level fidelity was not measured: written vs concert pitch per note, spelled accidentals, octave shifts. Only counts and durations were compared.
- Voice assignment correctness was not scored beyond the max-voices-per-staff metric.
- Repeat and volta semantics (playback order) were not verified, only barline counts.
- For verovio, the timemap is a playback-derived duration, so some of its "duration mismatches" may be playback conventions rather than import errors.

## Which quirks are exporter-specific?

### Takeaway
Yes, the quirks are strongly exporter-specific, and most can be found mechanically from the XML. Measured frequencies (% of files per exporter, library-independent) give a concrete normalisation checklist.

### Cited Findings
- Raw-XML quirk frequency (% of files). Source: [summary.md]($P/summary.md), "Raw export quirks"; detector code in [harness.py]($P/scripts/harness.py) `raw_analyze`.

  | Quirk | Sib | Sib+Dolet | Dorico | Finale | MS1/2 | MS3 | MS4 | Noteflight | Flat | Notion | GP | all |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Bars not matching time signature (excl. first/last, implicit, senza misura) | **21** | 5 | 7 | 12 | 7 | 3 | 5 | 0 | 0 | **63** | 10 | 11 |
  | `<dynamics>` inside `<notations>` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **97** | **50** | 10 |
  | UTF-16 encoding (BOM) | 0 | **93** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
  | Hidden (`print-object="no"`) notes/rests | 5 | 5 | 0 | 5 | 13 | 3 | 8 | 0 | 0 | **77** | 0 | 9 |
  | Empty `<part-name>` | **37** | 5 | 18 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 7 |
  | Tie start without matching stop | **26** | 14 | 0 | 7 | 3 | 0 | 0 | 0 | 0 | 7 | 0 | 5 |
  | Default part name "MusicXML Part" | 0 | 0 | 0 | **40** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
  | Bars containing no `<note>` (forward-only) | 0 | 0 | **17** | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 3 |
  | No DOCTYPE | 0 | 0 | 0 | 16 | 0 | 0 | 2 | 3 | 0 | 0 | 0 | 2 |
  | `<direction>` between `<chord/>` notes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **27** | 2 |
  | Dynamics written as `<words>` ("mf" text) | 5 | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 |
  | `<backup>` past measure start | 7 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
  | Non-integer measure numbers | 0 | 5 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
  | XSD-invalid (MusicXML 4.1) | 0 | 0 | 3 | 0 | 0 | 0 | 8 | 10 | **20** | 0 | 13 | 5 |

- Per-exporter signature quirks seen in the data. Source: [results_raw.csv]($P/results_raw.csv).
  - **Sibelius native:**
    - empty part names (37%);
    - dangling tie starts (26%), which verovio reports as "ties left open" in 12 Sibelius files;
    - irregular bar lengths (21%), including tuplet/divisions rounding;
    - `<backup>` underflow (7%);
    - `other-direction` elements that partitura ignores (7 files).
  - **Sibelius + Dolet:**
    - UTF-16 output (93%), which breaks verovio when zipped;
    - `[Unnamed (treble staff)]` part names;
    - non-integer measure numbers;
    - lyric extenders on single notes (verovio warns in 6 files);
    - empty `<harmony>` tags (partitura warns in 4 files).
  - **Dorico:**
    - forward-only multi-rest bars carrying many `<sound tempo>` + `<offset>` elements for gradual tempo changes (17%);
    - empty part names (18%);
    - `<multiple-rest>` (all part extracts);
    - wedges music21 cannot import (`Could not import wedge: Unknown type`, 7 files);
    - figured bass (partitura ignores it);
    - extreme meters such as 4/256 in tests;
    - a parts-less score from the metadata test (XSD-invalid);
    - Dorico writes `<chord/>` after a `<rest/>` for guitar rhythm slashes, which crashed verovio — [verovio #4459](https://github.com/rism-digital/verovio/issues/4459).
  - **Finale:**
    - "MusicXML Part" default part names (40%);
    - no DOCTYPE (16%);
    - fractional meter "3.5/8";
    - Dolet Light legacy tags in older versions.
  - **MuseScore 4:**
    - newer MusicXML values that music21 and partitura reject (`natural-flat`, `other` accidentals; `cut2` time symbol);
    - empty `key-accidental` (XSD-invalid).

    MuseScore 1–3 exports were the cleanest class overall (87–90% all-three-faithful).
  - **Notion:**
    - dynamics as note notations (97%);
    - underfull bars (63%, voices that stop early);
    - hidden rests (77%);
    - unclosed trill extenders;
    - corrupt huge durations;
    - double-flat/sharp accidental names that crash partitura.
  - **Guitar Pro:**
    - directions interleaved inside chords (27%);
    - notation-level dynamics (50%);
    - tab-staff articulations that crash verovio;
    - misplaced `<bar-style>`, `32th`, empty parts (XSD-invalid);
    - forward repeats at the end of a measure with `times="8"`.
  - **Flat:**
    - unpitched percussion chords (crash partitura);
    - octave-only `<transpose>` (crashes music21);
    - proprietary `<unpitched-set-hash>` (XSD-invalid).

### Inferences
- About 12 detectable quirk patterns cover most of the fidelity failures:
  - 81% of music21's duration mismatches (29 of 36) occurred in files flagged with irregular bars, forward-only bars, or directions inside chords;
  - the remaining crashes map to specific value or encoding quirks.

  A rule-based normaliser keyed on `<software>` plus structural detection is feasible and testable.
- Some "quirks" are legitimate notation (irregular bars in early music, cadenzas). A normaliser should report them and make them explicit, for example by annotating implicit or irregular measures, rather than "fixing" them.

### Gaps
- Exporter-specific layout and part-naming issues beyond names were not catalogued: system breaks, credits vs `<work-title>`, instrument-change handling.
- Transposing-instrument correctness per note (concert vs written) was not checked.
- Where a quirk is an exporter bug and where it is a user's authoring choice (e.g. Notion users leaving voices incomplete) cannot be told apart from the files alone.

## What do the libraries' issue trackers say about Sibelius/Dorico/Finale/MuseScore imports?

### Takeaway
The trackers confirm the measured failure classes. They show a steady flow of exporter-driven import bugs, many fixed only recently (verovio fixed several in September 2026), and several open music21 and verovio import bugs that match what I measured.

### Cited Findings
- Open music21 issues:
  - "Musicxml import wrong for voices that don't span whole bar" (open since 2023, music21 8.3) matches the Notion underfull-bar and Dorico forward-only problems — [music21 #1633](https://github.com/cuthbertLab/music21/issues/1633).
  - "Musicxml import parses only first `<score-instrument>` for a part" (open since 2024) — [music21 #1696](https://github.com/cuthbertLab/music21/issues/1696).
  - "Add Dorico as a potential Music XML Reader" (open since 2021) — [music21 #1184](https://github.com/cuthbertLab/music21/issues/1184).
- Closed music21 issues about exporter-specific import:
  - "Problem with 'start' and 'stop' in nested tuplet with Dolet 8" — [music21 #1263](https://github.com/cuthbertLab/music21/issues/1263);
  - "Sibelius Trills w/o wavy lines get corrupted on import" — [music21 #145](https://github.com/cuthbertLab/music21/issues/145);
  - "Incorrectly calculated note offsets (due to wrong duration of full-measure rests?)" — [music21 #214](https://github.com/cuthbertLab/music21/issues/214);
  - "MusicXML files sometimes have only one `<beam>` element on 16th, 32nd, etc, notes" — [music21 #1809](https://github.com/cuthbertLab/music21/issues/1809);
  - "GuitarPro file cannot be parsed in 6.7.0" — [music21 #954](https://github.com/cuthbertLab/music21/issues/954).
- Open verovio issues:
  - "`<octave-shift>` is applied in document order, so notes of other voices (after `<backup>`) get the wrong written octave" (verovio 6.2.0 and 6.3.0, opened 2026-10-06) — [verovio #4483](https://github.com/rism-digital/verovio/issues/4483).
  - "MusicXML to MIDI: Full measure rest duration is ignored in partial measures" (open since 2022) — [verovio #3146](https://github.com/rism-digital/verovio/issues/3146).
- Verovio crash fixes closed on 2026-09-30, after the 6.3.0 release (2026-08-19), so 6.3.0 is probably still affected:
  - crash on a `<chord/>` note following a rest, "Dorico writes this for rhythm slashes in guitar parts" — [verovio #4459](https://github.com/rism-digital/verovio/issues/4459);
  - crash when a grace note precedes the first `<attributes>` — [verovio #4458](https://github.com/rism-digital/verovio/issues/4458);
  - unpitched notes exported to MIDI as note 0 — [verovio #4461](https://github.com/rism-digital/verovio/issues/4461);
  - also "bare `<sound tempo>` as a direct child of `<measure>` is ignored" (closed 2026-09) — [verovio #4442](https://github.com/rism-digital/verovio/issues/4442). That is exactly the pattern Dorico uses in forward-only bars.
- partitura issues:
  - partitura deliberately takes measure length from note/rest/forward/backup content, not from the time signature — [partitura #425](https://github.com/CPJKU/partitura/issues/425);
  - "removing invisible notes may shift note onsets" (closed 2026-02) — [partitura #483](https://github.com/CPJKU/partitura/issues/483);
  - "Issue with MuseScore import with chord at tuplet start" — [partitura #406](https://github.com/CPJKU/partitura/issues/406).
- Searching the partitura tracker for "Sibelius", "Dorico" and "Finale" returned no issues. Searching "MuseScore" returned 23, all closed — [partitura issues](https://github.com/CPJKU/partitura/issues).

### Inferences
- The percussion-chord AttributeError (partitura), the octave-only-transpose TypeError (music21), the UTF-16 `.mxl` failure and multi-rest collapse (verovio), and the Dorico forward-only timing drift (music21) did not show up in my keyword searches. They appear to be unreported. Each is a candidate upstream bug report, and a possible goodwill contribution from SongChain.
- Even well-maintained parsers are still fixing exporter-specific crashes in late 2026. The quirk surface keeps changing as exporters release new versions.

### Gaps
- I searched by exporter name only (4 keywords x 3 repos, up to 30 results each). I didn't search by symptom (e.g. "UTF-16", "unpitched chord"), so "appears unreported" is not confirmed.

## Conclusion: how much normalisation work would a headless score toolkit need?

### Takeaway
**Go, with a meaningful but bounded normalisation layer.** The existing libraries load 92–98% of real exports, so a toolkit can build on them. But only about 66% of files (59% of real-world ones) come out faithful in all three, each library loses different information, and the losses track identifiable exporter idioms. A normalisation and validation layer is real work, roughly a dozen rules plus a cross-check harness. It is also defensible as a differentiator, especially for an agent that has to trust bar/beat positions.

### Cited Findings
- Load rates: music21 96.0%, partitura 92.1%, verovio 98.4%; 0 files unloadable by all three — [overall.txt]($P/overall.txt).
- Core-faithful in all three libraries: 65.6% of all files, 59.1% of real-world files. Per exporter this ranges from MuseScore 1/2 90% down to Sibelius native 60%, Notion 40%, Guitar Pro 40% and Flat 3% — [overall.txt]($P/overall.txt).
- Structure and note counts alone (no timing) are much better: music21 96.0%, verovio 91.6%, partitura 88.8%. Most damage is to timing, positions and attached markings, not to whether notes exist — [results_raw.csv]($P/results_raw.csv).
- Quirk catalogue with frequencies: see the table in the previous section — [summary.md]($P/summary.md).

### Inferences
- Concrete normalisation backlog implied by the data, roughly in priority order:
  1. Decode UTF-16 to UTF-8, unzip `.mxl`, add DOCTYPE/version (fixes verovio on Dolet).
  2. Fill forward-only and empty bars with explicit (hidden) measure rests, and turn multi-rests into per-bar rests plus annotation (fixes music21 Dorico drift and verovio measure collapse).
  3. Move `<direction>` elements out of `<chord/>` runs (fixes music21 on Guitar Pro).
  4. Hoist `<notations><dynamics>` into `<direction>` dynamics (fixes music21 on Notion and GP).
  5. Repair dangling tie starts, and backup underflow (Sibelius).
  6. Complete `<transpose>` (add `<diatonic>` from `<chromatic>`/`<octave-change>`; Flat).
  7. Map rare accidental and notehead values to supported ones, keeping the original as metadata.
  8. Detect and flag underfull or overfull bars without silently "fixing" them (Notion, Sibelius, early music).
  9. Make part names canonical ("MusicXML Part", empty names, `[Unnamed …]`).
  10. Clamp absurd durations.

  On top of that: a per-file cross-library consistency report (parts, measures, notes, duration, features) as a first-class "import confidence" output for agents.
- Effort estimate (my judgement, not measured): the 10 rules above are an estimated 2–4 engineer-weeks to implement with fixtures taken from this corpus. The long-tail upkeep as exporters change (Dorico 6, MuseScore 4.6+, Sibelius 2025+, which this corpus does not cover) is the ongoing cost, and also the moat.
- Library choice:
  - verovio is the most robust loader, and the best on dynamics, multi-rests and ties;
  - music21 has the best structural and lyric fidelity and the richest model, but timing is fragile on Dorico and GP idioms;
  - partitura is the best on timing for Dorico and GP, but drops lyrics and crashes on percussion chords.

  A toolkit built on music21's object model, with a quirk-normalising MusicXML pre-pass and verovio as a cross-check and renderer, would cover the measured failure modes.
- Upstreaming fixes (partitura UnpitchedNote, music21 octave-only transpose and notation dynamics, verovio UTF-16 `.mxl`) would shrink the gap over time but won't remove the need for a normaliser. New exporter idioms keep appearing (see the verovio fixes from September 2026).

### Gaps
- The test didn't measure round-trip (export back to MusicXML and re-import in Sibelius, Dorico or MuseScore), which matters for agent write-back.
- Rendered output (notation correctness as seen by a human) was not evaluated.
- No proprietary-app re-import test was possible, so "opens differently in different apps" (the forum claim) was measured only indirectly, through library disagreement.
- The effort estimate is judgement, not measurement.
