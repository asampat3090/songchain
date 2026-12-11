# Token cost of symbolic score formats for LLMs: hands-on measurement (Test 1 of 3)

**Run date:** 2026-10-14. **What this is:** a hands-on experiment, not a literature review. Every number below was measured in this run unless it says otherwise.

**Artifacts.** All paths are under `/private/tmp/claude-501/-Users-anand-code-songchain/cd64b2fc-a7e5-4da0-8511-113ffeae9c58/scratchpad/validation/tokens/`. This is a session scratchpad, so copy it into the repo if you want to keep it.
- Scripts: `scripts/` (`build_corpus.py`, `convert_one.py`, `vrv_one.py`, `compact_format.py`, `run_all.py`, `measure.py`, `scaling.py`, `roundtrip_one.py`, `roundtrip_helpers.py`, `summarize_roundtrip.py`, `debug_diff.py`)
- Raw data: `results/token_counts.csv` (416 rows: score × format, with chars, bytes, o200k and cl100k token counts, parts, measures, notes and rendered pages) and `results/roundtrip.csv` (lossiness: feature counts before and after re-parsing)
- Printed summaries: `results/token_summary.txt`, `results/scaling_summary.txt`, `results/roundtrip_summary.txt`. Package versions are in `results/versions.txt`.
- The corpus as uncompressed MusicXML is in `corpus/`, with its list in `corpus_manifest.csv`. Every converted file is in `out/<score>/`.
- **To reproduce:** create a venv in `tokens/` with music21 10.5.0, converter21 4.0.2, verovio 6.3.0, tiktoken 0.14.0 and mido 1.3.3. Then run these in order: `python -I scripts/build_corpus.py $PWD`, then `python -I scripts/run_all.py $PWD $PWD/scripts/convert_one.py`, then `... roundtrip_one.py 1500`, then `measure.py`, `scaling.py` and `summarize_roundtrip.py`.

**Tokenizer.** `ANTHROPIC_API_KEY` was not set, so **no Claude tokenizer numbers exist here**. The headline numbers use **tiktoken `o200k_base`**, with `cl100k_base` alongside. The two agree within about 2% on every format (see `results/token_summary.txt`). No score data was sent to any external service.

**Converters used.**
- ABC: Wim Vree's **xml2abc.py v177**, downloaded from [wim.vree.org](https://wim.vree.org/svgParse/xml2abc.html). I reviewed it before running: it imports only the standard library and does only file I/O. It ran with default options. I also tested converter21's ABC writer.
- \*\*kern and MEI: [converter21](https://github.com/gregchapman-dev/converter21) (a music21 plugin) and [verovio](https://www.verovio.org) 6.3.0. Verovio's MusicXML-to-Humdrum route uses `inputFrom=musicxml-hum`.
- LilyPond: the `lilypond` binary and `musicxml2ly` are **not installed** and I did not install them. As a stand-in I used **music21's own `.ly` writer**, with its binary version check stubbed out. Treat it as "a LilyPond rendering", not `musicxml2ly` output.
- MIDI-as-text: music21 → .mid → mido, written as one line per note: `pitch start dur vel`, with times in beats rounded to 3 decimals and a `# track n` header per track. Before exporting, I removed chord symbols (music21 would otherwise play them as chords) and unrolled-repeat markup, so the notes stay in notated order.
- `events_json_verbose`: a naive JSON array with one object per note (`part, measure, onset, pitch, duration`). This is what an agent writes when it has no schema.
- **`sc_compact`**: a candidate toolkit format I wrote for this test (`scripts/compact_format.py`). It is a JSON skeleton of parts → measures, with one space-separated event string per measure-voice:
  - notes look like `C#4/1` (pitch/duration), chords like `C4,E4,G4/2`
  - suffixes mark ties (`~`), articulations (`. > ^ _`), fermata (`@`) and lyrics (`'syl`)
  - `!f` is a dynamic and `$Cmaj7` is a chord symbol
  - each measure carries `ts`, `key` and `clef` only when they change

  It has its own decoder back to music21, so its round trip is real, not assumed.

## Q1: Token counts per format for 20+ varied real scores

### Takeaway
Across 32 real scores, raw MusicXML costs a median **~134 o200k tokens per note**. Converted from the same files:

| Format | Tokens per note | Share of the MusicXML count |
|---|---|---|
| ABC (xml2abc) | ~4.4 | ~3.3% |
| The compact JSON candidate | ~8 | ~6.7% |
| MIDI-as-text | ~10 | 7.7% |
| \*\*kern | ~10–14 | 7.5–11% |
| LilyPond (music21 writer) | ~30 | ~21% |
| MEI | ~55–62 | 42–47% |
| MusicXML, whitespace stripped | ~99 | 75% |

### Cited Findings
- **The corpus has 32 scores** ([manifest](corpus_manifest.csv); sources: [music21 built-in corpus](https://github.com/cuthbertLab/music21/tree/master/music21/corpus), the [W3C/MakeMusic MusicXML example set](https://www.musicxml.com/music-in-musicxml/example-set/), and one [MuseScore test fixture](https://github.com/musescore/MuseScore/tree/main/src/importexport/musicxml/tests/data)):
  - 5 solo piano: Joplin *Maple Leaf Rag*, Mozart K545 exposition, Schoenberg Op.19/2, Clara Schumann Polonaise Op.1/1, W3C Mozart sonata excerpt
  - 3 lead sheets with chord symbols and lyrics: Berlin, Foster, W3C "Brooke West"
  - 9 songs or arias with lyrics: Schubert *Ave Maria*, Dichterliebe 1, Fauré, Beethoven, Debussy, Verdi, Handel, *Aloha ʻOe*, *Lift Every Voice*
  - 3 choral: Bach BWV 66.6, Webern Op.16/2, Binchois
  - 5 chamber or string quartet: Mozart K80/1, Haydn Op.74/1-i, Beethoven Op.18/1-i (313 bars), W3C Mozart trio, W3C Telemann
  - 3 orchestral: W3C *Actor Prelude* (23 parts), W3C Mahler song, Weber Clarinet Concertino (241 bars)
  - 3 other: Saltarello, Chant, *Echigo-Jishi*
  - 1 guitar/TAB: a MuseScore notation+TAB test file with guitar, banjo, ukulele and lute staves. It is a test fixture, not a real piece.
  - Sizes range from 19 to 4,793 notes, 1 to 23 parts, 1 to 313 measures, and 15 KB to 2.0 MB of MusicXML.
- **Median o200k tokens per score, and ratio to raw MusicXML** (per-score ratios: median, min and max; `ok` is how many of the 32 converted):

| Format | ok | Median tokens | Tokens/note | Median ratio | Min | Max | Chars/token |
|---|---|---|---|---|---|---|---|
| MusicXML raw | 32 | 39,828 | 133.8 | 1.000 | – | – | 3.51 |
| MusicXML whitespace-stripped | 32 | 29,079 | 99.3 | 0.747 | 0.614 | 0.782 | 3.18 |
| MusicXML "semantic minified" (layout, credits, playback removed) | 32 | 23,688 | 77.0 | 0.607 | 0.465 | 0.703 | 3.04 |
| MEI (verovio, ids removed) | 32 | 14,407 | 54.8 | 0.421 | 0.300 | 0.655 | 4.54 |
| MEI (converter21) | 32 | 17,582 | 62.4 | 0.473 | 0.399 | 0.603 | 4.03 |
| LilyPond (music21 writer) | 28 | 7,256 | 29.8 | 0.208 | 0.117 | 0.306 | 4.00 |
| \*\*kern (converter21) | 32 | 3,865 | 13.6 | 0.106 | 0.055 | 0.314 | 1.33 |
| \*\*kern (verovio) | 30 | 2,486 | 10.2 | 0.075 | 0.040 | 0.275 | 1.33 |
| **ABC (xml2abc)** | 32 | **1,186** | **4.4** | **0.033** | 0.019 | 0.057 | 1.72 |
| ABC (converter21) | 31 | 1,281 | 4.9 | 0.036 | 0.022 | 0.064 | 1.78 |
| MIDI-as-text | 32 | 3,050 | 10.2 | 0.077 | 0.027 | 0.103 | 1.34 |
| Naive JSON, one object per note | 32 | 7,746 | 26.3 | 0.198 | 0.078 | 0.303 | 2.48 |
| **sc_compact (candidate JSON)** | 32 | **2,079** | **8.1** | **0.067** | 0.041 | 0.102 | 1.48 |

  Source: `results/token_summary.txt`. With cl100k_base every ratio moves by 0.01 or less; for example, MusicXML raw is 131.9 tokens/note and ABC is 4.5.
- **Example scores in o200k tokens** (MusicXML raw / stripped / MEI-verovio / kern-c21 / ABC / MIDI-text / sc_compact; `results/scaling_summary.txt`):
  - Bach chorale BWV 66.6, 165 notes: 14,476 / 10,279 / 7,555 / 1,251 / 499 / 1,494 / 1,332
  - Foster lead sheet, 95 notes plus 40 chord symbols and 172 lyric syllables: 17,487 / 13,155 / 11,456 / 1,779 / 716 / 789 / 1,167
  - Joplin *Maple Leaf Rag*, 1,581 notes: 183,535 / 138,321 / 61,909 / 10,032 / 3,762 / 16,684 / 9,301
  - Beethoven Op.18/1-i, 4,181 notes: 520,953 / 319,764 / 235,221 / 62,886 / 13,306 / 42,044 / 37,030
  - *Actor Prelude*, 23 parts and 1,951 notes: 339,849 / 254,108 / 132,672 / 106,877 / 12,240 / 23,369 / 26,373
- **Conversion failures: 7 of 352 attempts** (32 scores × 11 converted formats), all from `results/token_counts.csv`:
  - music21's LilyPond writer failed on 4 scores. Three were "zero duration" errors on lead sheets with chord symbols: Berlin, Foster and Brooke West. The fourth was an "inexpressible duration" in *Actor Prelude*.
  - verovio's MusicXML→Humdrum route crashed the process (C++ `std::length_error` / `std::out_of_range` abort) on Joplin and Weber. I isolated verovio in its own subprocess so these crashes did not take down the other conversions.
  - converter21's ABC writer failed on *Actor Prelude* (inexpressible timpani durations).
  - xml2abc converted all 32.

### Inferences
- About 25% of MusicXML's token cost is indentation whitespace.
- About another 15–20% is layout, credits and playback data, so a "semantic minified" MusicXML still costs about 60% of the original.
- The rest is XML tag overhead: a single quarter note in MusicXML is about 100 tokens of `<note><pitch><step>…`. **No amount of XML minifying gets MusicXML within an order of magnitude of the text formats.**
- Dense text formats (ABC, kern, MIDI-text) tokenize at only about 1.3–1.8 characters per token, versus 3–4.5 for XML. They win because they have far fewer characters, not because they tokenize efficiently.
- A purpose-built compact JSON (sc_compact) costs about 1.75× ABC's tokens. It is still about 15× cheaper than MusicXML, and is trivially parseable or validatable as JSON.

### Gaps
- **The Claude tokenizer was not measured**, because no API key was available. Absolute counts for Claude will differ, and ratios between formats are probably similar but unverified. Rerun `measure.py` with `count_tokens` before quoting Claude-specific numbers.
- LilyPond was measured with music21's writer, not `musicxml2ly`. musicxml2ly output is typically more verbose (explicit `\new Staff` blocks and layout), so its true cost is unmeasured.
- The OpenScore Lieder and String Quartets corpora were not used: their GitHub repos store MuseScore `.mscx` files, not MusicXML. W3C songs and the music21 quartets cover those categories instead.
- There is only one guitar file, a MuseScore test fixture rather than a real guitar piece. No band or wind-ensemble score is included; the orchestral category is the 23-part *Actor Prelude*.

## Q2: Ratios vs MusicXML, and how they scale with score length and number of parts

### Takeaway
- Token cost grows roughly linearly with note count for every format (log-log slopes of 0.8–1.05).
- The ratio to MusicXML holds steady with length.
- **Part count changes the picture only for \*\*kern.** Its grid layout writes a "." null token for every part at every time slice, so tokens per note roughly triple for 6+ parts. ABC, MIDI-text and sc_compact stay flat.

### Cited Findings
- **Log-log slope of tokens against notes** (r in brackets): MusicXML raw 0.91 (0.98), stripped 0.89, MEI-verovio 0.85, kern-c21 0.95 (0.92), kern-verovio 1.04, ABC 0.81 (0.94), MIDI-text 1.04 (1.00), sc_compact 0.91 (0.96) (`results/scaling_summary.txt`).
- **Median tokens per note by number of parts** (1–2 parts, n=14 / 3–5 parts, n=16 / 6+ parts, n=2):

| Format | 1–2 parts | 3–5 parts | 6+ parts |
|---|---|---|---|
| MusicXML raw | 133.8 | 126.9 | 158.9 |
| MEI-verovio | 55.1 | 51.7 | 67.0 |
| kern-c21 | 12.6 | 13.9 | **41.2** |
| kern-verovio | 9.3 | 10.9 | **33.4** |
| ABC | 4.7 | 4.0 | 5.5 |
| MIDI-text | 10.4 | 10.1 | 11.1 |
| sc_compact | 7.8 | 8.1 | 12.0 |

  Source: `results/scaling_summary.txt`.
- **Median ratio to raw MusicXML by number of parts** (1–2 / 3–5 / 6+): kern-c21 0.089 / 0.109 / 0.253; ABC 0.033 / 0.032 / 0.034; sc_compact 0.056 / 0.069 / 0.076; MIDI-text 0.080 / 0.079 / 0.070. Same source.
- **Worst case for kern:** on the 23-part *Actor Prelude*, kern-c21 is 106,877 tokens, 8.7× the ABC count (12,240) and 0.31 of MusicXML.

### Inferences
- For large ensembles, kern loses most of its advantage. ABC and event-list formats scale with note count, not with notes × parts.
- Raw MusicXML exceeds a 200k window at roughly 1,500 notes. Joplin (1,581 notes) is already at 184k.

### Gaps
- Only 2 scores have 6 or more parts, so the 6+ column is indicative only.
- No score is longer than about 4,800 notes. A full symphony was not tested; extrapolate linearly.

## Q3: Which conversions lose information (round trip through music21)

### Takeaway
- **Whitespace-stripped MusicXML is lossless.** "Semantic minified" MusicXML loses only layout and playback data.
- **MEI and \*\*kern via converter21 keep notes for 29–30 of 32 scores.** They partly lose articulations, tempo marks and hairpins.
- **ABC from xml2abc keeps notes for 29 of 32 scores, plus lyrics and chord symbols, but only if it is re-read with converter21's ABC parser.** music21's built-in ABC reader mangles multi-voice ABC: local note recall drops to a median of 0.42 and lyrics and dynamics drop to 0.
- **MIDI-text discards all notation** (pitch spelling, measures, voices, lyrics, chord symbols, articulations). Even its timing is exact for only 20 of 32 scores.
- **sc_compact keeps notes for 30 of 32 scores, plus lyrics, chord symbols and dynamics,** but by design it drops slurs, hairpins, tempo and text directions.

### Cited Findings
**Method** (`scripts/roundtrip_one.py`): for each format, re-parse the converted file into music21 and compare it against music21's parse of the original MusicXML.
- **Note recall** is measured on sounding notes (ties merged, all parts pooled), keyed by (measure index, onset within the bar, MIDI pitch, duration).
- I used the bar-local key because a strict absolute-onset key turned out to be brittle. Converters disagree on how long an underfull bar is, which shifts every later onset by a constant. For example, in Binchois converter21's MEI reader pads short bar 1 ("assuming this was a missing `<space>`"), so every later note moves by 1 beat even though no note is lost.
- **Feature retention** = sum of feature counts after the round trip ÷ sum in the original, over the scores that parsed.
- **Corpus totals in the originals:** 23,568 notes, 2,609 lyric syllables, 68 chord symbols, 899 dynamics, 552 hairpins, 3,157 articulations, 396 ties, 609 tuplet notes, 155 grace notes, 38 fermatas, 2,026 slurs, 75 tempo marks and 247 text directions.

**Round-trip results** (`results/roundtrip_summary.txt`; `results/roundtrip.csv` has per-score detail):

| Format | Parsed | Scores with ≥99% bar-local note recall | Lyrics | Chord symbols | Dynamics | Hairpins | Artic. | Tuplets | Slurs | Tempo | Text expr. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MusicXML stripped | 32/32 | 32 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| MusicXML minified | 32/32 | 32 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | **0.39** | 1.00 |
| MEI (converter21) | 32/32 | 30 | 1.00 | 1.00 | 1.00 | 1.00 | 0.82 | 1.00 | 1.00 | 0.99 | 1.00 |
| MEI (verovio) | 31/32 | 25 | 1.00 | 0.93 | 1.04 | 1.00 | 0.82 | 1.00 | 1.00 | 0.67 | 0.75 |
| kern (converter21) | 32/32 | 29 | 0.99 | 1.00 | 0.99 | **0.59** | 0.82 | 1.14* | 0.98 | **0.21** | 1.23* |
| kern (verovio) | 29/32 | 23 | 1.00 | 1.00 | 0.96 | 0.78 | 0.98 | 1.01 | 0.99 | **0.03** | 1.19* |
| ABC xml2abc, music21 reader | 31/32 | **6** | **0.00** | 1.00 | **0.00** | 0.00 | 0.72 | 0.97 | 0.89 | – | 0.00 |
| **ABC xml2abc, converter21 reader** | 32/32 | **29** | **1.00** | **1.00** | 0.74 | 0.99 | 1.00 | 1.00 | 0.89 | 0.72 | 0.98 |
| ABC converter21, converter21 reader | 31/31 | 28 | 0.99 | 1.00 | 1.00 | 0.99 | 0.91 | 1.00 | 0.95 | 0.75 | 1.00 |
| MIDI-text | 32/32 | n/a (20/32 exact on onset+pitch+duration) | – | – | – | – | – | – | – | – | – |
| **sc_compact** | 32/32 | **30** | **1.00** | **1.00** | **1.00** | 0 | 0.81 | 0.71** | 0 | 0 | 0 |

\*Values above 1.0 come from readers that split or duplicate objects; read them as "present", not as a gain. \*\*sc_compact keeps tuplet durations exactly as fractions such as `1/3`, but the music21 decoder does not always rebuild the tuplet bracket.

**Per-format notes on what is lost:**
- **MusicXML "semantic minified":** drops `<defaults>`, `<credit>` (title and composer text printed on the page), `<print>` (page and system breaks), `<identification>`, `<sound>` and MIDI-instrument data, plus layout attributes (`default-x/y`, `relative-*`, fonts, colors, placement). Tempo retention falls to 0.39 because many tempos live only in `<sound tempo>`.
- **MEI (verovio):**
  - On the two TAB-staff files, verovio's MusicXML import kept only 6 of 19 and 41 of 299 notes.
  - converter21 could not read verovio's `meiversion="6.0-dev"` tag; I patched it to 5.1 to re-parse.
  - *Actor Prelude* failed to re-parse ("inexpressible" duration).
- **kern:**
  - Hairpins and tempo marks are lost (0.59 and 0.21 for converter21; 0.78 and 0.03 for verovio).
  - verovio crashed on 2 scores, and 1 output could not be read back ("Could not find clef TAB5").
  - On Weber, kern-c21's pitch recall was 0.93: the clarinet in B♭ shows transposition handling differences.
- **ABC (xml2abc):**
  - Keeps lyrics (`w:` lines), chord symbols, dynamics (`!pp!`), slurs, tempo (`Q:`), text (`"^dolce"`), voices (`V:`) and TAB string numbers (`!3!`).
  - Drops page layout (only line breaks survive) and fret numbers. TAB is shown as string number plus pitch.
  - On the guitar file it dropped one of the 5 TAB staves (Cavaquinho), giving `%%score 1 2 3 4`.
  - music21's native ABC parser threw `PitchException: Cannot make a step out of '^'` on Dichterliebe and Brooke West.
- **MIDI-text:**
  - Pitch recall is about 1.0, but pitch + duration recall is ≥0.99 for only 20 of 32 scores.
  - The lost durations come from tuplets rounded to decimals, grace notes and ornaments realized as notes (for example *Actor Prelude* went from 1,868 to 2,095 notes).
  - It also loses enharmonic spelling, key and time signatures, bar lines, voices, lyrics and chord symbols.
  - Velocity is mostly music21's default of 90, so dynamics are effectively lost too.
- **LilyPond (music21 writer):** no LilyPond parser was available, so it has no round trip. It failed outright on 4 of 32 scores.
- **sc_compact (my candidate):**
  - Drops slurs, hairpins, tempo and text directions, ornaments, layout, beaming and stems, and unpitched percussion. Only 4 articulation types are encoded.
  - The two scores below 99% are *Actor Prelude* (0.964, bar-length drift) and Dichterliebe (0.970: 365 notes became 384, from grace-note handling).
  - I found and fixed one bug in my own encoder during the run: a lyric containing a non-space whitespace character broke tokenization on *Aloha ʻOe*.

### Inferences
- **For agents, ABC is cheapest and keeps the most musically relevant content** (notes, voices, lyrics, chord symbols, most dynamics and slurs). Its weak point is tooling: reading ABC back reliably needs converter21's reader, not music21's.
- \*\*kern is the most faithful compact format for notes, but it is weaker on performance directions and grows with part count.
- MIDI-text is a poor representation for a score toolkit. It costs about 2.5× ABC's tokens and throws away exactly the notation that distinguishes a score from a performance.
- **A small structured format like sc_compact is a credible "agent-native" option.** It costs about 6–7% of MusicXML and is lossless for notes, lyrics, chords and dynamics. It is deterministic to validate, so a toolkit could reject malformed edits instead of guessing. Adding slurs, hairpins and tempo would cost a few more tokens.

### Gaps
- Round-trip fidelity was measured with music21-based readers. Some losses are reader limitations (music21's ABC reader most obviously), not limitations of the format itself.
- Layout fidelity (page breaks, positions) was not quantified beyond "dropped".
- Whether a model *understands or edits* ABC, kern or sc_compact more accurately than MusicXML is untested. Token cost is necessary but not sufficient, and this is the subject of the other go/no-go tests.

## Q4: What a typical 3–5 page score costs relative to a 200k-token context window

### Takeaway
- A 3–5 page score in raw MusicXML costs roughly **60k–340k o200k tokens**: about 23k per verovio-rendered page, 30–60% of a 200k window for small ensembles, and **over 100% for orchestral pages**.
- The same scores cost about **2k–12k tokens in ABC** (1–6% of the window) and **5k–26k in sc_compact**.

### Cited Findings
- **Median tokens per verovio-rendered page** (verovio defaults, roughly A4; `results/scaling_summary.txt`), with how many such pages fit in 200k:

| Format | Tokens per page | Pages in 200k |
|---|---|---|
| MusicXML raw | 23,129 | 8.6 |
| MusicXML stripped | 16,720 | 12.0 |
| MusicXML minified | 14,440 | 13.9 |
| MEI-verovio | 11,702 | 17.1 |
| LilyPond-m21 | 5,951 | 33.6 |
| kern-c21 | 2,958 | 67.6 |
| kern-verovio | 2,146 | 93.2 |
| MIDI-text | 1,849 | 108 |
| sc_compact | 1,604 | 125 |
| **ABC** | **722** | **277** |

- **Concrete 2–4 page scores** (o200k tokens; MusicXML raw / ABC / sc_compact):
  - W3C *Actor Prelude*: **4 pages in the published PDF** (verovio lays it out as 18 A4 pages), 23 parts. 339,849 (**170% of 200k**) / 12,240 (6.1%) / 26,373 (13.2%). Even stripped MusicXML is 254k and minified is 202k, so both still overflow.
  - Joplin *Maple Leaf Rag*, 3 verovio pages: 183,535 (92%) / 3,762 (1.9%) / 9,301 (4.7%).
  - *Lift Every Voice*, 3 pages, 4 parts: 89,455 (45%) / 3,104 / 6,214.
  - Handel *Lascia ch'io pianga*, 3 pages: 71,866 (36%) / 3,238 / 5,412.
  - W3C Dichterliebe No.1, **2 PDF pages**: 60,735 (30%) / 1,956 / 4,139.
  - W3C Brooke West lead sheet, 3 pages: 41,489 (21%) / 1,811 / 2,083.

  Page counts come from verovio's `getPageCount()`; for W3C files the PDF page counts are from the PDFs shipped with the [example set](https://www.musicxml.com/music-in-musicxml/example-set/).
- **Longer works:** the 19-page Beethoven Op.18/1-i is 521k MusicXML tokens (2.6× a 200k window). In ABC it is 13.3k (6.7%) and in sc_compact 37.0k.

### Inferences
- In raw MusicXML, an agent can hold one small chamber score and little else. A single orchestral excerpt does not fit at all, and comparing a score with an edited version (two copies) blows the budget.
- In ABC or a compact JSON, 3–5 pages use only a few percent of the window. That leaves room for multiple versions, analysis output and tool traces.
- **Conclusion for the toolkit:**
  1. Expose a compact text representation to models. **ABC (via xml2abc) is the cheapest and keeps lyrics and chords. A schema'd compact event format like sc_compact costs about 2× ABC but is machine-validatable and trivially diffable per measure.**
  2. Keep MusicXML (or music21/MEI) as the canonical internal store and the import/export format.
  3. Never place raw MusicXML in context, and offer measure-range slicing for long scores.
- \*\*kern is a good analysis format for solo or small-ensemble music but not for large ensembles. MIDI-text should be offered only as a "performance" view.
- **Go/no-go signal for Test 1: GO.** Moving off MusicXML gives a 15–30× token reduction (median 30× for ABC, 15× for sc_compact), and note content is preserved for 29–30 of 32 scores. That is a large enough, reproducible win to justify a headless score toolkit whose main job is converting between MusicXML and agent-friendly compact formats.

### Gaps
- "Page" depends on engraving. Verovio's default A4 layout gives far more pages than the published orchestral PDF (18 vs 4 for *Actor Prelude*), so tokens per page for orchestral scores is understated per printed page.
- Claude-tokenizer percentages of a 200k window are unmeasured (tiktoken proxy only).
