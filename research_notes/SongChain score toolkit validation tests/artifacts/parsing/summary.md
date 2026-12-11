## Corpus

| Exporter | files | of which eNote feature tests | sources | software versions |
|---|---|---|---|---|
| Sibelius | 43 | 13 | scorewriter-comparison (13), gh_cuthbertLab_emmsap (7), gh_rock3125_compositions (7), gh_stringsync_musicxml (7), m21corpus (6), ms (3) | Sibelius 22.12.0 (13), Sibelius 7.1.0 (5), Sibelius 24.10.0 (4), Sibelius 19.5.0 (4) |
| Sibelius (Dolet plug-in) | 43 | 13 | scorewriter-comparison (13), gh_cuthbertLab_emmsap (10), m21corpus (9), ms (9), gh_stringsync_musicxml (2) | Sibelius 2022.12 (13), Sibelius 6.2 (12), Sibelius 5.2 (5), Sibelius 2023.11 (4) |
| Dorico | 60 | 30 | scorewriter-comparison (30), gh_bacor_editions (10), gh_cuthbertLab_emmsap (9), gh_kthtes_Scores (9), gh_stringsync_musicxml (1), smashcima (1) | Dorico 5.1.60.2187 (12), Dorico 4.3.30.1132 (9), Dorico 5.0.10.2029 (7), Dorico 4.3.20.1130 (6) |
| Finale | 43 | 13 | scorewriter-comparison (13), gh_cuthbertLab_emmsap (7), gh_stringsync_musicxml (6), m21corpus (6), ms (6), w3c (5) | Finale v25 for Mac (13), Finale 2010 for Windows (6), Finale v27.4 for Windows (4), Finale v28.0 for Mac (4) |
| MuseScore 1/2 | 30 | 0 | gh_cuthbertLab_emmsap (10), gh_stringsync_musicxml (9), m21corpus (9), gh_rock3125_compositions (1), partitura (1) | MuseScore 1.1 (12), MuseScore 2.3.2 (5), MuseScore 1.2 (5), MuseScore 2.3.1 (3) |
| MuseScore 3 | 30 | 0 | gh_cuthbertLab_emmsap (7), gh_stringsync_musicxml (7), ms (7), partitura (7), smashcima (2) | MuseScore 3.6.2 (12), MuseScore 3.4.2 (8), MuseScore 3.4.0 (3), MuseScore 3.6.0 (2) |
| MuseScore 4 | 61 | 31 | scorewriter-comparison (31), ms (11), partitura (10), gh_bacor_editions (6), gh_rock3125_compositions (2), w3c (1) | MuseScore 4.1.1 (16), MuseScore 4.0.1 (10), MuseScore 4.4.0 (9), MuseScore 4.0.2 (5) |
| Noteflight | 30 | 0 | gh_SyntaxBlitz_syntaxblitz.github.io (22), ms (5), gh_stringsync_musicxml (2), m21corpus (1) | Noteflight version 0.3.2 (24), Noteflight version 0.4 (5), Noteflight version 0.3.1 (1) |
| Flat | 30 | 0 | gh_ikori-meimoto_my-music-repo (30) | Flat (30) |
| Notion | 30 | 0 | gh_rock3125_compositions (30) | Notion 6.8.2 (15), Notion 4.0 (12), Notion 5.0 (3) |
| Guitar Pro | 30 | 0 | gh_sergemoose_rnn-music-generation (14), gh_visvar_rhythm-vis (13), gh_stringsync_musicxml (3) | Guitar Pro 5 (14), Guitar Pro 7.6.0 (7), Guitar Pro 8.0.2 (7), Guitar Pro 7.5.5 (2) |

## Parse success / clean / speed

| Exporter | n | music21 ok% | music21 clean% | music21 med s | partitura ok% | partitura clean% | partitura med s | verovio ok% | verovio clean% | verovio med s |
|---|---|---|---|---|---|---|---|---|---|---|
| Sibelius | 43 | 100 | 100 | 0.03 | 100 | 49 | 0.01 | 100 | 53 | 0.05 |
| Sibelius (Dolet plug-in) | 43 | 100 | 100 | 0.02 | 100 | 42 | 0.02 | 88 | 63 | 0.03 |
| Dorico | 60 | 97 | 85 | 0.03 | 100 | 63 | 0.01 | 100 | 90 | 0.04 |
| Finale | 43 | 98 | 98 | 0.01 | 95 | 56 | 0.01 | 100 | 79 | 0.02 |
| MuseScore 1/2 | 30 | 100 | 100 | 0.07 | 97 | 67 | 0.06 | 100 | 97 | 0.09 |
| MuseScore 3 | 30 | 100 | 97 | 0.01 | 100 | 67 | 0.00 | 100 | 93 | 0.02 |
| MuseScore 4 | 61 | 92 | 90 | 0.01 | 98 | 62 | 0.00 | 100 | 85 | 0.02 |
| Noteflight | 30 | 93 | 93 | 0.01 | 100 | 10 | 0.00 | 100 | 97 | 0.02 |
| Flat | 30 | 77 | 67 | 0.12 | 20 | 0 | 0.08 | 100 | 93 | 0.17 |
| Notion | 30 | 100 | 100 | 0.60 | 90 | 0 | 0.25 | 100 | 63 | 0.58 |
| Guitar Pro | 30 | 100 | 100 | 0.04 | 90 | 33 | 0.06 | 93 | 23 | 0.04 |

## Fidelity vs raw-XML ground truth (% of successfully parsed files that match exactly)

parts: music21/verovio compared with raw staves (they split multi-staff parts), partitura with raw <score-part>s. verovio duration compared only for files without repeats (its timemap unfolds repeats).

| Exporter | lib | n ok | parts | measures | notes | duration | all 4 |
|---|---|---|---|---|---|---|---|
| Sibelius | music21 | 43 | 100 | 100 | 100 | 91 (n=43) | 91 |
| Sibelius | partitura | 43 | 98 | 100 | 95 | 91 (n=43) | 86 |
| Sibelius | verovio | 43 | 100 | 100 | 100 | 65 (n=40) | 67 |
| Sibelius (Dolet plug-in) | music21 | 43 | 100 | 100 | 100 | 100 (n=43) | 100 |
| Sibelius (Dolet plug-in) | partitura | 43 | 100 | 100 | 95 | 98 (n=43) | 93 |
| Sibelius (Dolet plug-in) | verovio | 38 | 100 | 100 | 100 | 94 (n=33) | 95 |
| Dorico | music21 | 58 | 100 | 100 | 100 | 83 (n=58) | 83 |
| Dorico | partitura | 60 | 100 | 100 | 100 | 98 (n=60) | 98 |
| Dorico | verovio | 60 | 97 | 83 | 100 | 93 (n=57) | 75 |
| Finale | music21 | 42 | 100 | 100 | 100 | 93 (n=42) | 93 |
| Finale | partitura | 41 | 100 | 100 | 98 | 93 (n=41) | 90 |
| Finale | verovio | 43 | 100 | 100 | 93 | 83 (n=35) | 81 |
| MuseScore 1/2 | music21 | 30 | 100 | 100 | 100 | 97 (n=30) | 97 |
| MuseScore 1/2 | partitura | 29 | 100 | 100 | 100 | 100 (n=29) | 100 |
| MuseScore 1/2 | verovio | 30 | 100 | 100 | 97 | 96 (n=24) | 97 |
| MuseScore 3 | music21 | 30 | 100 | 100 | 100 | 100 (n=30) | 100 |
| MuseScore 3 | partitura | 30 | 100 | 100 | 97 | 93 (n=30) | 90 |
| MuseScore 3 | verovio | 30 | 100 | 100 | 97 | 100 (n=26) | 97 |
| MuseScore 4 | music21 | 56 | 100 | 100 | 100 | 96 (n=56) | 96 |
| MuseScore 4 | partitura | 60 | 100 | 100 | 95 | 98 (n=60) | 93 |
| MuseScore 4 | verovio | 61 | 100 | 97 | 97 | 93 (n=57) | 87 |
| Noteflight | music21 | 28 | 100 | 100 | 100 | 96 (n=28) | 96 |
| Noteflight | partitura | 30 | 100 | 100 | 93 | 93 (n=30) | 87 |
| Noteflight | verovio | 30 | 100 | 100 | 100 | 97 (n=29) | 97 |
| Flat | music21 | 23 | 100 | 100 | 100 | 96 (n=23) | 96 |
| Flat | partitura | 6 | 100 | 100 | 50 | 100 (n=6) | 50 |
| Flat | verovio | 30 | 100 | 100 | 100 | 70 (n=10) | 90 |
| Notion | music21 | 30 | 100 | 100 | 100 | 90 (n=30) | 90 |
| Notion | partitura | 27 | 100 | 100 | 100 | 100 (n=27) | 100 |
| Notion | verovio | 30 | 100 | 100 | 97 | 36 (n=25) | 43 |
| Guitar Pro | music21 | 30 | 100 | 100 | 100 | 63 (n=30) | 63 |
| Guitar Pro | partitura | 27 | 100 | 100 | 100 | 89 (n=27) | 89 |
| Guitar Pro | verovio | 28 | 100 | 100 | 75 | 60 (n=15) | 61 |

### Feature-count agreement with raw XML (files where raw count > 0; % where library count == raw count)

| feature | lib | Sibelius | Sibelius (Dolet plug-in) | Dorico | Finale | MuseScore 1/2 | MuseScore 3 | MuseScore 4 | Noteflight | Flat | Notion | Guitar Pro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ties | music21 | 23/23 | 16/16 | 26/26 | 15/15 | 19/19 | 4/4 | 11/12 | - | 21/21 | 24/24 | 9/9 |
| ties | partitura | 11/23 | 10/16 | 24/26 | 12/15 | 17/19 | 4/4 | 10/12 | - | 6/6 | 2/21 | 8/9 |
| ties | verovio | 23/23 | 11/11 | 26/26 | 15/15 | 19/19 | 4/4 | 13/13 | - | 28/28 | 24/24 | 7/7 |
| tuplets | music21 | 5/5 | 6/6 | 8/8 | 5/5 | 9/9 | 4/4 | 4/4 | - | 8/8 | 17/17 | 8/8 |
| tuplets | partitura | 4/5 | 6/6 | 8/8 | 4/5 | 9/9 | 4/4 | 4/4 | - | 1/1 | 14/14 | 7/7 |
| tuplets | verovio | 5/5 | 6/6 | 8/8 | 5/5 | 9/9 | 4/4 | 4/4 | - | 10/10 | 16/17 | 3/8 |
| grace | music21 | 1/1 | - | - | 4/4 | 3/4 | 4/5 | 3/5 | - | 6/6 | 1/1 | 1/1 |
| grace | partitura | 1/1 | - | - | 4/4 | 4/4 | 5/5 | 4/5 | - | 1/1 | 1/1 | 1/1 |
| grace | verovio | 1/1 | - | - | 4/4 | 3/4 | 4/5 | 3/5 | - | 7/7 | 1/1 | 1/1 |
| harmony | music21 | - | 7/7 | - | 2/2 | 1/1 | - | 1/1 | 1/1 | - | - | 0/1 |
| harmony | partitura | - | 7/7 | - | 2/2 | 1/1 | - | 3/3 | 1/1 | - | - | 1/1 |
| harmony | verovio | - | 2/2 | - | 2/2 | 1/1 | - | 3/3 | 1/1 | - | - | 1/1 |
| lyrics | music21 | 9/9 | 19/20 | 13/19 | 11/12 | 26/26 | 6/6 | 7/8 | 1/1 | - | - | 1/1 |
| lyrics | partitura | 0/9 | 0/20 | 0/19 | 0/12 | 0/25 | 0/6 | 0/10 | 0/1 | - | - | 0/1 |
| lyrics | verovio | 9/9 | 12/15 | 7/19 | 10/12 | 26/26 | 5/6 | 7/11 | 1/1 | - | - | 0/1 |
| dynamics | music21 | 10/10 | 5/5 | 11/17 | 9/9 | 3/3 | 1/1 | 12/12 | - | 7/7 | 0/29 | 4/28 |
| dynamics | partitura | 3/10 | 0/5 | 2/17 | 4/9 | 0/3 | 0/1 | 3/14 | - | 1/3 | 1/26 | 10/25 |
| dynamics | verovio | 8/10 | 2/5 | 14/17 | 7/9 | 2/3 | 0/1 | 9/14 | - | 8/8 | 12/29 | 26/26 |
| transposing_parts | music21 | 9/10 | - | 2/2 | 3/3 | - | - | 3/3 | - | 12/12 | 23/23 | 0/11 |
| transposing_parts | partitura | 10/10 | - | 2/2 | 3/3 | - | - | 3/3 | 1/1 | 5/5 | 20/20 | 11/11 |
| transposing_parts | verovio | 9/10 | - | 2/2 | 3/3 | - | - | 3/3 | 1/1 | 18/19 | 23/23 | 0/11 |
| multirests | music21 | - | - | 0/9 | - | - | - | - | - | - | - | - |
| multirests | partitura | - | - | 0/9 | - | - | - | 0/2 | - | - | - | - |
| multirests | verovio | - | - | 9/9 | - | - | - | 2/2 | - | - | - | - |
| repeats | music21 | 3/3 | 5/5 | 3/3 | 7/8 | 6/6 | 2/4 | 2/4 | 1/1 | 0/15 | 0/5 | 1/13 |
| repeats | verovio | 1/3 | 2/5 | 2/3 | 3/8 | 0/6 | 3/4 | 4/4 | 0/1 | 0/20 | 1/5 | 10/13 |
| endings | music21 | 0/1 | 3/3 | 2/2 | 2/3 | 3/3 | 0/1 | 2/3 | - | - | - | 0/1 |
| endings | partitura | 1/1 | 3/3 | 2/2 | 3/3 | 3/3 | 1/1 | 5/5 | - | - | - | 1/1 |
| endings | verovio | 0/1 | 2/3 | 2/2 | 2/3 | 0/3 | 0/1 | 5/5 | - | - | - | 1/1 |
| repeat_ends | partitura | 3/3 | 5/5 | 3/3 | 7/8 | 6/6 | 4/4 | 4/4 | 1/1 | 3/3 | 5/5 | 12/12 |

## Raw export quirks (from XML itself, library-independent): % of files

| quirk | Sibelius | Sibelius (Dolet plug-in) | Dorico | Finale | MuseScore 1/2 | MuseScore 3 | MuseScore 4 | Noteflight | Flat | Notion | Guitar Pro | all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irregular_bar_lengths | 21 | 5 | 7 | 12 | 7 | 3 | 5 | 0 | 0 | 63 | 10 | 11 |
| dynamics_inside_notations | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 97 | 50 | 10 |
| utf16 | 0 | 93 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| hidden_notes_or_rests | 5 | 5 | 0 | 5 | 13 | 3 | 8 | 0 | 0 | 77 | 0 | 9 |
| empty_part_name | 37 | 5 | 18 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 7 |
| tie_start_without_stop | 26 | 14 | 0 | 7 | 3 | 0 | 0 | 0 | 0 | 7 | 0 | 5 |
| default_part_name_musicxml_part | 0 | 0 | 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| measures_without_notes | 0 | 0 | 17 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 3 |
| no_doctype | 0 | 0 | 0 | 16 | 0 | 0 | 2 | 3 | 0 | 0 | 0 | 2 |
| direction_between_chord_notes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 27 | 2 |
| dynamics_as_words | 5 | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 |
| backup_before_measure_start | 7 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| non_integer_measure_numbers | 0 | 5 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| measure_count_differs_between_parts | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| xsd_invalid | 0 | 0 | 3 | 0 | 0 | 0 | 8 | 10 | 20 | 0 | 13 | 5 |

## Error catalogue (normalised)


### music21: 17 failures
- 7x `TypeError: unsupported operand type(s) for +=: '…' and '…'` — {'Flat': 7}
- 2x `MusicXMLImportException: In part (Voice), measure (N): Cannot process time signature N/N` — {'Dorico': 2}
- 2x `AccidentalException: natural-flat is not a supported accidental type` — {'MuseScore 4': 2}
- 2x `HarmonyException: not a valid pitch specification: N` — {'MuseScore 4': 2}
- 2x `NotRestException: not a valid notehead type name: '…'` — {'Noteflight': 2}
- 1x `MusicXMLImportException: In part (MusicXML Part), measure (N): Cannot process time signature N.N/N` — {'Finale': 1}
- 1x `AccidentalException: other is not a supported accidental type` — {'MuseScore 4': 1}

### partitura: 34 failures
- 29x `AttributeError: '…' object has no attribute '…'` — {'Finale': 2, 'Flat': 24, 'Guitar Pro': 3}
- 5x `KeyError: '…'` — {'MuseScore 4': 1, 'MuseScore 1/2': 1, 'Notion': 3}

### verovio: 7 failures
- 5x `RuntimeError: verovio loadFile returned False` — {'Sibelius (Dolet plug-in)': 5}
- 2x `CRASH rc=-N: rp'…'artic'…'tabGrp'…'artic'…'tabGrp'…'artic'…'tabGrp'…'artic'…'tabGrp'…'artic'…'tabGrp'…'artic'…` — {'Guitar Pro': 2}

### raw: 0 failures

## Warning catalogue (normalised, count of files)


### music21
- 7 files: `MusicXMLWarning: Could not import wedge: Unknown type, continue.` — {'Dorico': 7}
- 5 files: `MusicXMLWarning: N does not map to a valid instrument!` — {'Flat': 3, 'MuseScore 4': 1, 'MuseScore 3': 1}

### partitura
- 41 files: `UserWarning: ignoring direction type: metronome {}` — {'Noteflight': 26, 'Dorico': 7, 'Flat': 6, 'Guitar Pro': 2}
- 35 files: `UserWarning: not adding duplicate or conflicting tempo indication` — {'Noteflight': 26, 'Dorico': 7, 'Finale': 1, 'Guitar Pro': 1}
- 33 files: `UserWarning: Found repeat without start
Starting point N is assumed` — {'Finale': 5, 'MuseScore 1/2': 5, 'Notion': 4, 'Dorico': 3}
- 28 files: `UserWarning: ignoring direction type: metronome {'…': '…'}` — {'Notion': 27, 'MuseScore 1/2': 1}
- 12 files: `UserWarning: ignoring direction type: metronome {'…': '…', '…': '…'}` — {'Guitar Pro': 11, 'MuseScore 4': 1}
- 11 files: `UserWarning: ignoring tag figured-bass` — {'Dorico': 6, 'MuseScore 4': 5}
- 10 files: `UserWarning: part-group N was not ended` — {'MuseScore 3': 6, 'Sibelius': 2, 'Sibelius (Dolet plug-in)': 1, 'MuseScore 1/2': 1}
- 9 files: `UserWarning: error parsing "D.S. al Coda" (UnexpectedCharacters)` — {'Dorico': 2, 'MuseScore 4': 2, 'Noteflight': 2, 'Finale': 1}
- 9 files: `UserWarning: ignoring empty <harmony> tag` — {'Sibelius (Dolet plug-in)': 4, 'Noteflight': 1, 'MuseScore 4': 1, 'Finale': 1}
- 8 files: `UserWarning: error parsing "D.C. al Fine" (UnexpectedCharacters)` — {'Dorico': 2, 'MuseScore 4': 2, 'Sibelius (Dolet plug-in)': 2, 'Finale': 1}
- 8 files: `UserWarning: error parsing "molto" (UnexpectedEOF)` — {'MuseScore 4': 4, 'Sibelius (Dolet plug-in)': 2, 'Sibelius': 2}
- 8 files: `UserWarning: ignoring direction type: rehearsal {'…': '…'}` — {'Dorico': 8}
- 7 files: `UserWarning: error parsing "D.C. al Coda" (UnexpectedCharacters)` — {'Dorico': 2, 'MuseScore 4': 2, 'Finale': 1, 'Sibelius (Dolet plug-in)': 1}
- 7 files: `UserWarning: ignoring direction type: other-direction {'…': '…', '…': '…'}` — {'Sibelius': 7}
- 7 files: `UserWarning: error parsing "N" (UnexpectedCharacters)` — {'Sibelius': 5, 'Sibelius (Dolet plug-in)': 1, 'Guitar Pro': 1}
- 6 files: `UserWarning: error parsing "poco" (UnexpectedEOF)` — {'MuseScore 4': 4, 'Sibelius (Dolet plug-in)': 2}
- 6 files: `UserWarning: error parsing "pizz" (UnexpectedCharacters)` — {'MuseScore 4': 2, 'Notion': 2, 'Dorico': 1, 'Sibelius': 1}
- 4 files: `UserWarning: error parsing "D.S. al Fine" (UnexpectedCharacters)` — {'Dorico': 2, 'Finale': 1, 'Sibelius (Dolet plug-in)': 1}

### verovio
- 21 files: `[Warning] MusicXML import: There are N ties left open` — {'Sibelius': 12, 'Finale': 3, 'MuseScore 4': 2, 'Notion': 2}
- 19 files: `[Error] Adding '…' to a '…'` — {'Guitar Pro': 14, 'Finale': 2, 'Flat': 2, 'Notion': 1}
- 14 files: `[Warning] MusicXML import: Unsupported direction-type '…'` — {'Sibelius': 8, 'Sibelius (Dolet plug-in)': 3, 'MuseScore 4': 3}
- 11 files: `[Warning] MusicXML import: Unsupported bar-style '…'` — {'Guitar Pro': 11}
- 9 files: `[Warning] Syllable with underline extender under one single note '…'` — {'Sibelius (Dolet plug-in)': 6, 'Dorico': 2, 'Sibelius': 1}
- 7 files: `[Warning] MusicXML import: trill extender for '…' could not be ended` — {'Notion': 7}
- 6 files: `[Error] MusicXML import: Chord starting point has not been found` — {'Guitar Pro': 6}
- 5 files: `[Warning] Time spanning element '…' with @xml:id '…' could not be set as running.` — {'Sibelius': 3, 'Finale': 2}
- 5 files: `[Warning] MusicXML import: There are N beamspans left without ending` — {'Sibelius': 3, 'MuseScore 3': 1, 'Sibelius (Dolet plug-in)': 1}
- 4 files: `[Warning] Insufficient space to draw mixed beam, starting at '…'. Drawing '…' instead.` — {'Finale': 2, 'Sibelius': 1, 'MuseScore 3': 1}
- 4 files: `[Warning] MusicXML import: slur N from measure N could not be ended` — {'Notion': 2, 'Sibelius': 1, 'Guitar Pro': 1}
- 3 files: `[Warning] MusicXML import: gliss for '…' could not be closed` — {'Guitar Pro': 2, 'Sibelius': 1}
- 2 files: `[Warning] MusicXML import: Segno/Coda label '…' not found` — {'Finale': 1, 'Sibelius': 1}
- 2 files: `[Warning] MusicXML import: Unsupported accidental value '…'` — {'MuseScore 4': 2}
- 2 files: `[Warning] MusicXML import: There are N hairpins left open` — {'Dorico': 2}
- 2 files: `[Warning] MusicXML import: Staff N cannot be found` — {'Notion': 2}
- 1 files: `[Warning] ExpansionMap::Expand: Expansion element yoNebpm has empty @plist. Nothing expanded.` — {'Dorico': 1}
- 1 files: `[Warning] ExpansionMap::Expand: Expansion element ndfwfNy has empty @plist. Nothing expanded.` — {'Dorico': 1}

## Fidelity mismatch examples

- music21 duration: 36 mismatches {'Sibelius': 4, 'Dorico': 10, 'Finale': 3, 'MuseScore 1/2': 1, 'MuseScore 4': 2, 'Noteflight': 1, 'Flat': 1, 'Notion': 3, 'Guitar Pro': 11}
- partitura duration: 17 mismatches {'Sibelius': 4, 'Sibelius (Dolet plug-in)': 1, 'Dorico': 1, 'Finale': 3, 'MuseScore 3': 2, 'MuseScore 4': 1, 'Noteflight': 2, 'Guitar Pro': 3}
- partitura notes: 14 mismatches {'Sibelius': 2, 'Sibelius (Dolet plug-in)': 2, 'Finale': 1, 'MuseScore 3': 1, 'MuseScore 4': 3, 'Noteflight': 2, 'Flat': 3}
- partitura parts: 1 mismatches {'Sibelius': 1}
- verovio duration: 57 mismatches {'Sibelius': 14, 'Sibelius (Dolet plug-in)': 2, 'Dorico': 4, 'Finale': 6, 'MuseScore 1/2': 1, 'MuseScore 4': 4, 'Noteflight': 1, 'Flat': 3, 'Notion': 16, 'Guitar Pro': 6}
- verovio parts: 2 mismatches {'Dorico': 2}
- verovio measures: 12 mismatches {'Dorico': 10, 'MuseScore 4': 2}
- verovio notes: 15 mismatches {'Finale': 3, 'MuseScore 1/2': 1, 'MuseScore 3': 1, 'MuseScore 4': 2, 'Notion': 1, 'Guitar Pro': 7}
