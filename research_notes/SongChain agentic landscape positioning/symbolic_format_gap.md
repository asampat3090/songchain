# Symbolic and niche music formats: how well AI tools and LLM agents handle them (as of 2026-10-13), and where the gap is

Method note: about 25 web/tool calls on 2026-10-13. GitHub stars and last-push dates come from the GitHub REST API queried that day; PyPI figures from the pypistats.org API (last 30 days). Many search hits were secondary (directories, vendor-adjacent blogs); these are flagged. Anything I know from background but did not verify this session is placed under "Gaps", not "Cited Findings".

Headline verdict on the owner's claim ("no other AI interface works with MIDI and niche musical formats"): **refuted as stated, partly true in a narrower form.** MIDI is widely consumed and emitted by AI products and agent tools. Notation is already reachable by agents through MusicXML and through live-app bridges (several MCP servers, one academic agent with 80+ tools). What remains true: nothing found reads `.sib`, `.dorico` or `.musx` natively; all agent tooling for notation is small, alpha-grade and MuseScore-centric; and LLMs are measurably weak at structural reasoning over scores.

## 1. Formats: openness and programmatic read/write options

### Takeaway
Open text formats (MusicXML, MEI, ABC, LilyPond, kern, MuseScore's own files) are well served; the proprietary notation formats (Sibelius, Dorico, Finale) were found to be reachable only by exporting MusicXML or by driving the running application. Interchange standards are still moving (MNX unfinished, MIDI 2.0 container still in development).

### Cited Findings
- Sibelius `.sib` is described as a proprietary binary format storing notes, layout, dynamics and playback data — [fileinfo.com](https://fileinfo.com/extension/sib) (secondary file-info site).
- A MuseScore forum thread states `.sib` is proprietary and closed, that direct import is unlikely outside Sibelius, and that the recommended path is MusicXML export from Sibelius then import — [musescore.org node 91181](https://musescore.org/en/node/91181) (forum, not an official statement).
- Finale: MakeMusic ended development in August 2024 and partnered with Steinberg to sell Dorico; the original plan to stop authorising new devices was reversed a day later — [Scoring Notes](https://www.scoringnotes.com/news/makemusic-ends-development-and-availability-of-finale/).
- Per search summary of Finale's own page (reported as updated July 2026): authorisation on new devices continues indefinitely; the Dorico crossgrade is now bought directly from Steinberg and no longer bundles Finale v27; Finale v27 exports MusicXML 4.0, which is the recommended migration path — [finalemusic.com "The End of Finale"](https://www.finalemusic.com/blog/end-of-finale-new-journey-dorico-letter-from-president/) (URL reconstructed from a search result; I did not open the page myself).
- Dorico scripting: Steinberg staff said Lua script plug-ins are limited to roughly what a macro recorder can do (triggering UI commands) with little access to the application's internals or the music; users report no way to get feedback/context back from Dorico — [Steinberg forum "Plugins"](https://forums.steinberg.net/t/plugins/662385), [Steinberg forum "Script Lua document"](https://forums.steinberg.net/t/script-lua-document/876830). These posts may be dated.
- Dorico 4 introduced a Remote Control API over a WebSocket; most internal commands can be sent, some (e.g. `File.New`) appear disabled — [Steinberg forum "Remote Control API .NET Library"](https://forums.steinberg.net/t/remote-control-api-net-library/884017).
- An MCP project that targets Dorico describes that API as "Undocumented Remote Control API, command-only, not verified against a running instance" — [tskovlund/mcp-score README](https://github.com/tskovlund/mcp-score).
- MuseScore Studio 4.4.2+ exposes a plugin WebSocket API (earlier versions lack it), and the MuseScore command line can export PDF, PNG, MIDI, audio and MusicXML from a score file — [tskovlund/mcp-score README](https://github.com/tskovlund/mcp-score).
- MuseScore itself is open source: 15,234 GitHub stars, pushed 2026-10-13 — [musescore/MuseScore](https://github.com/musescore/MuseScore).
- MusicXML: the W3C Music Notation Community Group's final-report list still shows MusicXML 4.0 as the latest; Karim Ratib was appointed MusicXML specification editor and co-chair in February 2026 — [W3C Music Notation CG](https://www.w3.org/community/music-notation), [public-music-notation list, Feb 2026](https://lists.w3.org/Archives/Public/public-music-notation/2026Feb/0002.html).
- MNX: still a working specification with no final report. As of the 25 Aug 2026 meeting the spec moved to mnx.formats.music and the group meets biweekly on MNX issues — [W3C MNX meeting notes, 2026-08-25](https://www.w3.org/community/music-notation/2026/08/25/mnx-specification-working-group-meeting-august-25-2026/).
- MEI: schema/guidelines repo is active (241 stars, pushed 2026-10-07) — [music-encoding/music-encoding](https://github.com/music-encoding/music-encoding).
- MIDI 2.0: the MIDI Clip File Specification (M2-116-U v1.0) is a published MIDI Association core spec (updated June 2023), analogous to SMF Type 0 but carrying Universal MIDI Packets — [midi.org](https://midi.org/midi-clip-file-specification-smf-midi-2-0-2).
- A container format ("SMF2" / MIDI Project Container File) that would hold MIDI clip files, notation, audio, video and lyrics was presented at NAMM 2026 and is still in development; a Dorico team member is on the SMF2 team and plans open-source software — [midi.org events, 2026-01-23](https://midi.org/events-calendar/2026-01-23) (page attribution from search summary; verify).
- A November 2025 MIDI Association forum thread asks whether any DAW developers are working on MIDI 2.0 clip support; no confirmed DAW adoption was found — [midi.org forum](https://midi.org/community/midi-specifications/any-progress-by-daw-devs-on-midi-2-0-clip-support).
- DAWproject: open, free format (zip of XML) from Bitwig and PreSonus; supported in Bitwig Studio 5.0.9, Studio One 6.5, Cubase 14, Cubasis 3.7.1, VST Live 2.2, and n-Track Studio 10.2.2. Ableton and Logic are not on the list. Spec repo has 1,039 stars but was last pushed 2025-07-12 — [Bitwig DAWproject FAQ](https://www.bitwig.com/support/technical_support/system-requirements-62/), [bitwig/dawproject](https://github.com/bitwig/dawproject).
- Guitar Pro: PyGuitarPro reads/writes GP3, GP4, GP5 only (370 stars, pushed 2026-06-02); alphaTab is an actively maintained tablature rendering library (1,866 stars, pushed 2026-10-11) — [Perlence/PyGuitarPro](https://github.com/Perlence/PyGuitarPro), [CoderLine/alphaTab](https://github.com/CoderLine/alphaTab).
- MusicXML interchange is lossy in practice: a Steinberg forum thread reports the same MuseScore-exported MusicXML opening differently in Dorico and Sibelius — [Steinberg forum](https://forums.steinberg.net/t/musicxml-compatibility-issue/123134).

### Inferences
- The proprietary trio (Sibelius, Dorico, Finale) forms a clear tier: no file-level access was found, only "export MusicXML" or "drive the live app". Any library promising "Sibelius file support" would in practice be a MusicXML pipeline plus optional app automation.
- Dorico's two automation surfaces are both weak for agents: Lua is write-only macro playback, and the WebSocket API is undocumented and command-oriented. Reading a Dorico score's content programmatically appears to require MusicXML export.
- MuseScore is the only mainstream notation app that is simultaneously open source, CLI-scriptable and plugin-addressable, which explains why nearly all agent tooling targets it.
- MNX is not a safe target yet; MusicXML 4.0 remains the practical interchange format through at least 2026.

### Gaps
- Not verified this session (background knowledge only, treat as unconfirmed): `.mscz` is a zip containing `.mscx` XML; Ableton `.als` is gzipped undocumented XML; Logic projects are an undocumented package format; Guitar Pro 6/7/8 (`.gpx`/`.gp`) are zip/XML containers that PyGuitarPro does not cover but alphaTab does; Sibelius ManuScript can read and write score objects from inside the app; Finale has a Lua plugin layer (RGP Lua); ABC, LilyPond and Humdrum kern are open plain-text formats; Dorico `.dorico` is an undocumented container.
- I found no source on ManuScript's current capabilities or whether Avid offers any external/remote API for Sibelius.
- I did not confirm the full list of MuseScore CLI import formats (e.g. whether it still imports Guitar Pro, capella, MIDI, MusicXML in 4.7).
- No evidence either way on any open-source reverse-engineered `.sib`, `.musx` or `.dorico` parser. Absence in my searches is weak evidence; a targeted GitHub search is needed.

## 2. Python library coverage, maintenance and adoption

### Takeaway
The Python ecosystem is healthy for MIDI (very high download counts) and adequate for MusicXML/MEI/kern via music21, partitura and verovio, all actively maintained. None of these is designed as an agent-facing tool layer, and none reads proprietary notation files.

### Cited Findings
GitHub stars / last push (API, 2026-10-13) and PyPI downloads (pypistats, last 30 days):
- music21: 2,599 stars, pushed 2026-10-10 — [cuthbertLab/music21](https://github.com/cuthbertLab/music21). PyPI figure not retrieved.
- mido: 1,649 stars, pushed 2026-09-16; 1,642,568 downloads/month — [mido/mido](https://github.com/mido/mido), [pypistats](https://pypistats.org/packages/mido).
- pretty_midi: 1,045 stars, pushed 2026-10-06; 1,198,464 downloads/month — [craffel/pretty-midi](https://github.com/craffel/pretty-midi), [pypistats](https://pypistats.org/packages/pretty-midi).
- verovio (MEI engraver with MusicXML and Humdrum support): 944 stars, pushed 2026-10-13; 95,227 downloads/month — [rism-digital/verovio](https://github.com/rism-digital/verovio), [pypistats](https://pypistats.org/packages/verovio).
- MidiTok: 904 stars, pushed 2026-09-30; 9,227 downloads/month — [Natooz/MidiTok](https://github.com/Natooz/MidiTok), [pypistats](https://pypistats.org/packages/miditok).
- muspy: 525 stars, pushed 2026-03-11; 780 downloads/month — [salu133445/muspy](https://github.com/salu133445/muspy), [pypistats](https://pypistats.org/packages/muspy).
- partitura: 377 stars, pushed 2026-10-11 — [CPJKU/partitura](https://github.com/CPJKU/partitura). PyPI figure not retrieved.
- PyGuitarPro: 370 stars, pushed 2026-06-02; 15,384 downloads/month — [Perlence/PyGuitarPro](https://github.com/Perlence/PyGuitarPro), [pypistats](https://pypistats.org/packages/pyguitarpro).
- abjad (Python API for building LilyPond files): 267 stars, pushed 2025-12-15; 2,613 downloads/month — [Abjad/abjad](https://github.com/Abjad/abjad), [pypistats](https://pypistats.org/packages/abjad).
- symusic: 189 stars, pushed 2026-08-11 — [Yikai-Liao/symusic](https://github.com/Yikai-Liao/symusic). PyPI figure not retrieved.
- Audiveris (OMR, Java): 2,876 stars, pushed 2026-10-13 — [Audiveris/audiveris](https://github.com/Audiveris/audiveris).
- Basic Pitch (audio to MIDI): 5,888 stars, last pushed 2025-11-13 — [spotify/basic-pitch](https://github.com/spotify/basic-pitch).
- ms3 (MuseScore file parser): 1,194 downloads/month — [pypistats](https://pypistats.org/packages/ms3).

### Inferences
- MIDI plumbing is a solved, commoditised layer (mido and pretty_midi each exceed 1M downloads/month). SongChain's existing `MIDIClip` wraps this layer and is not differentiated by it.
- Notation-level libraries are one to three orders of magnitude less downloaded than MIDI ones (verovio ~95k, PyGuitarPro ~15k, abjad ~2.6k, muspy <1k), indicating a much smaller developer audience for score-level work.
- Basic Pitch, one of SongChain's current adapters, has had no pushes for about 11 months; worth watching as a dependency.
- music21 (analysis, converters), partitura (score/performance alignment) and verovio (rendering to SVG) together already cover "read, query, convert, render"; the missing piece is packaging them as a coherent, token-aware agent toolset rather than new parsing capability.

### Gaps
- pypistats returned errors (likely rate limiting) for music21, partitura, symusic, basic-pitch, pypianoroll and note-seq; download figures for these are missing.
- I did not verify each library's exact format matrix this session (e.g. music21's and partitura's supported import/export formats, symusic's ABC support). These should be read from each project's docs before being quoted.
- The symusic star count returned by the API (189) is lower than I expected; re-check before citing.

## 3. AI products and models that already work with symbolic music

### Takeaway
Symbolic I/O is already mainstream in AI music products: audio generators now export MIDI, transcription services export MIDI/MusicXML/Guitar Pro, and research models generate MIDI or ABC directly. Incumbent notation vendors have shipped only narrow ML features, not conversational assistants.

### Cited Findings
- Suno Studio: after stem extraction, "Get MIDI" on a stem costs 10 credits and yields a MIDI file for any DAW; audio exports are WAV — [Suno help centre](https://help.suno.com/en/articles/8128193).
- Suno Studio 2.0 (reported shipped 2026-08-13) adds MIDI on the timeline, a built-in synth, AI chat and stem separation; no VST/AU hosting, no DAW sync, no desktop app; Studio is Premier-tier only — [Dubspot blog](https://blog.dubspot.com/suno-studio-2-0), [RouteNote](https://routenote.com/radar/suno-studio-2-0-launches-with-midi-support-ai-chat-and-advanced-stem-separation/) (third-party coverage).
- Udio: downloads were restricted during its transition period; claims that Udio offers MIDI stem export come only from SEO-style blogs and are unverified — [Songscription comparison](https://www.songscription.ai/blog/suno-vs-udio) (vendor-adjacent).
- Klangio: transcribes recordings to notation/tabs; exports PDF, MIDI, MusicXML and Guitar Pro; offers a developer API and per-instrument models — [Dataconomy listing](https://dataconomy.com/tools/klangio/) (secondary). Competitor Songscription claims PDF, MIDI, MusicXML and Guitar Pro from one upload — [Songscription](https://www.songscription.ai/blog/klangio-alternatives) (vendor claim).
- Avid: NAMM 2026 materials say Sibelius gains "AI-powered chord symbol generation"; no chat or natural-language assistant is described — [Avid press release, Jan 2026](https://www.avid.com/press-room/2026/01/avid-powers-the-art-of-sound-at-namm-2026).
- Dorico 6.2.20/6.2.30 and MuseScore Studio 4.6.4 added support for Cantai, an ML vocal/lyric synthesiser; MuseScore Studio 4.7 and Sibelius 2026.5 release coverage mentions no AI assistant features — [Scoring Notes updates](https://www.scoringnotes.com/tag/update/).
- Scoring Notes podcast listings mention third-party AI arranging/orchestration tools (ArrangementLabs, NotationAI, ScoreSynth) and community MCP bridges (mcp-musescore, dorico-mcp-server) — [Scoring Notes podcast](https://podcasts.apple.com/us/podcast/scoring-notes/id1514590215) (episode not identified; names unverified).
- Midi-LLM (NeurIPS 2025) adapts an LLM to generate multitrack MIDI from free-form text — [NeurIPS 2025](https://neurips.cc/virtual/2025/123799).
- NotaGen: 1,236 stars, last pushed 2025-04-21 — [ElectricAlexis/NotaGen](https://github.com/ElectricAlexis/NotaGen).
- CLaMP 3: 259 stars, last pushed 2025-05-11; predecessor CLaMP 2 handles ABC and MIDI and ships scripts converting interleaved ABC back to MusicXML — [sanderwood/clamp3](https://github.com/sanderwood/clamp3), [CLaMP 2 README](https://huggingface.co/sander-wood/clamp2/blob/main/README.md).
- Text2midi: 184 stars, last pushed 2025-02-28 — [AMAAI-Lab/Text2midi](https://github.com/AMAAI-Lab/Text2midi). Anticipatory Music Transformer: 203 stars, pushed 2026-07-19 — [jthickstun/anticipation](https://github.com/jthickstun/anticipation).
- ChatMusician introduced MusicTheoryBench and uses ABC as its music representation — [arXiv 2402.16153](https://www.arxiv-vanity.com/papers/2402.16153).
- Agent/MCP tooling that specifically handles notation (noted in passing; another researcher owns MCP depth):
  - mcp-score: 26 stars, pushed 2026-10-12, alpha, requires Python 3.14+. Live read/edit of the open MuseScore score (notes, dynamics, chord symbols, keys, time signatures, transpose, undo), score generation via music21 scripts, rendering via MuseScore CLI. Dorico experimental; no real Sibelius integration despite the topic tag; does not read `.sib`/`.dorico` — [tskovlund/mcp-score](https://github.com/tskovlund/mcp-score).
  - JordanSucher/musescore-mcp: 30 stars, last pushed 2025-04-20; cannot handle multiple voices in a staff — [README](https://cdn.jsdelivr.net/gh/JordanSucher/musescore-mcp@main/README.md).
  - strongbeen04/MUSESCORE-MCP: wraps the MuseScore CLI for conversion, transposition, tempo changes, harmony analysis — [Glama](https://glama.ai/mcp/servers/strongbeen04/MUSESCORE-MCP).
  - Gradus notation-mcp: JSON score in, SVG + MusicXML + MIDI out; listed with 0 stars — [socket.dev](https://socket.dev/npm/package/@gradusmusic/notation-mcp).
  - musicxml-abc-mcp: MusicXML to ABC conversion "for LLM-assisted score editing"; 262 PyPI downloads/month — [PyPI author page](https://pypi.org/user/raulkivi/), [pypistats](https://pypistats.org/packages/musicxml-abc-mcp).
  - dorico-mcp-server: drives Dorico through the WebSocket Remote Control API (port 4560, "Allow remote control" preference) — [Glama](https://glama.ai/mcp/servers/happycastle114/dorico-mcp-server).
  - For contrast, the DAW side is far more popular: ableton-mcp has 3,177 stars — [ahujasid/ableton-mcp](https://github.com/ahujasid/ableton-mcp).
- ScoreSpeak (Cal Poly master's thesis, Nathan Lim, 2026): an LLM agent with 80+ MusicXML editing tools; on a 752-case precise-edit benchmark the best configuration passed 99.60% versus 75.40% for a Cursor CLI coding-agent baseline editing the file directly; benchmark, agent and web editor are stated to be open-sourced — [Cal Poly Digital Commons](https://digitalcommons.calpoly.edu/theses/3338) (abstract only).

### Inferences
- The claim "no other AI interface works with MIDI" is false: MIDI export/import is now a standard feature of the largest generator (Suno) and of every transcription product found, and Ableton MCP tooling has thousands of stars.
- For notation, the claim is closer to "nothing mature exists": at least six notation-oriented MCP servers exist, but the most-starred has 30 stars, one is unmaintained since April 2025, and the most active is self-described alpha. Notation agent tooling is roughly 100x less adopted than DAW agent tooling by star count (26-30 vs 3,177).
- ScoreSpeak is the most important prior art for a repositioned SongChain: it shows domain tools beat a general coding agent editing raw MusicXML by about 24 points, which validates the "typed tool layer over scores" thesis but also means the idea is not novel.
- Vendors (Avid, Steinberg, Muse Group) have not shipped assistant-style AI in notation apps as of the releases found, leaving the space to third parties, but any of them could close it from inside the app.
- Most research models (NotaGen, CLaMP 3, Text2midi) have had no pushes for 17+ months, so "adapters to symbolic research models" is a low-maintenance but also low-momentum niche.

### Gaps
- Not researched this session, no claims made: AnthemScore, Soundslice, Flat.io, Noteflight, ScoreCloud, AIVA, Staccato, Lemonaide, Hookpad/Aria, MIDI Agent. Their import/export formats and AI features need a dedicated pass.
- NotaGen's and CLaMP 3's exact I/O formats were not confirmed from primary sources (background expectation: NotaGen emits ABC, CLaMP 3 spans ABC/MIDI/audio/text).
- The Scoring Notes mention of ArrangementLabs, NotationAI and ScoreSynth could not be traced to a specific article; treat product names as unverified.
- Udio's current export capabilities are unresolved (conflicting, low-quality sources).
- Whether the ScoreSpeak code is actually public, and its latency/cost numbers, were not confirmed.

## 4. How good frontier LLMs are at reading/writing symbolic music directly

### Takeaway
Benchmarks from late 2025 to mid 2026 agree: LLMs handle syntax and metadata well and can emit compilable notation zero-shot, but are poor at structural reasoning (bar ordering, continuation, error detection). Published benchmarks centre on ABC and LilyPond; I found no MusicXML- or MIDI-as-text benchmark for frontier models.

### Cited Findings
- ABC-Eval (Sept 2025): 1,086 samples, 10 sub-tasks, seven models (DeepSeek-chat/reasoner, Gemini 2.5 Pro/Flash, GPT-5/mini/nano). Best overall average is GPT-5 at 55.02; GPT-5-mini 53.51; DeepSeek-reasoner 52.01; Gemini Pro 51.25 — [arXiv 2509.23350](https://arxiv.org/html/2509.23350v1).
- ABC-Eval per-task: Metadata QA 98-100% for all models; error detection macro-F1 tops out at 27.22 (Gemini Pro) and is 24.12 for GPT-5; next-bar prediction best 50.42 (GPT-5); bar sequencing Kendall tau best 59.66; emotion/composer/genre recognition near the 25% chance level — [arXiv 2509.23350](https://arxiv.org/html/2509.23350v1).
- ABC-Eval authors report "a critical gap between LLMs' theoretical music knowledge and their practical symbolic music reasoning capabilities" and high sensitivity to prompt wording even on basic syntax tasks (DeepSeek-chat: 30% bar counting vs 100% metadata QA) — [arXiv 2509.23350](https://arxiv.org/html/2509.23350v1).
- MSU-Bench (ACL 2026 main): 1,800 QA pairs over complete scores at four comprehension levels, 15+ models, ABC text vs PDF image inputs; reports "pronounced modality gaps", "unstable level-wise performance", and that fine-tuning substantially helps — [arXiv 2511.20697](https://arxiv.org/abs/2511.20697).
- LilyBench (June 2026, Ital-IA 2026): 200-prompt generation suite plus ten understanding tasks adapted from ABC-Eval; finds "executable LilyPond generation is achievable in zero-shot settings", structural tasks are hard, composer/genre recognition is comparatively strong; tested open-weight models — [arXiv 2606.08722](https://arxiv.org/abs/2606.08722).
- "How Far Can Pretrained LLMs Go in Symbolic Music?" (Jan 2026) studies fine-tuning on ABC and the trade-off against retained general capability — [arXiv 2601.22764](https://arxiv.org/html/2601.22764v1).
- An EACL 2026 student-workshop paper treats ABC, MusicXML and MIDI as symbolic sub-modalities and notes that multimodal-model music evaluation mostly focuses on audio — [ACL Anthology preview](https://preview.aclanthology.org/ingest-eacl/2026.eacl-srw.28.pdf).
- On verbosity: the HNote and YNote papers argue MusicXML is "overly verbose and inconsistent across sources" and propose compact fixed-length notations for LLM fine-tuning — [HNote, arXiv 2509.25694](https://arxiv.org/pdf/2509.25694), [YNote, arXiv 2502.10467](https://arxiv.org/pdf/2502.10467).
- Tool-mediated editing beats raw-file editing: ScoreSpeak 99.60% vs 75.40% for a coding agent on 752 MusicXML edit cases — [Cal Poly thesis abstract](https://digitalcommons.calpoly.edu/theses/3338).

### Inferences
- The error-detection result (best F1 about 27) is the single most decision-relevant number: LLMs cannot be trusted to validate their own symbolic output, so deterministic validation (bar-duration checks, range checks, parse/compile checks) is a necessary part of any agent toolset, not a nice-to-have.
- The benchmark community has standardised on ABC as the LLM-facing text format. A repositioned SongChain should treat ABC (or a similarly compact form) as the model-facing view and MusicXML/MEI as the storage/interchange format, with lossless-as-possible mapping between them.
- No Claude model appears in ABC-Eval's table, and LilyBench used open-weight models, so there is no published head-to-head of Claude vs GPT vs Gemini on symbolic music in what I found.
- Recognition-style tasks differ across benchmarks (near chance on ABC-Eval, "strong" on LilyBench); the two are not directly comparable and the discrepancy is unexplained.

### Gaps
- No quantitative token-cost comparison (MusicXML vs ABC vs kern vs MEI for the same score) was found. The often-repeated claim that MusicXML costs many times more tokens than ABC is plausible but uncited here; it would be cheap for SongChain to measure and publish.
- No benchmark found for frontier LLMs reading or writing MusicXML directly, MIDI-as-text, MEI or Humdrum kern.
- MSU-Bench and LilyBench numeric results (model names, accuracies, compile rates) were not extracted; only abstracts were read.
- alphaXiv connector failed to connect (HTTP 429) during this session, so paper discovery relied on general web search.

## 5. Evidence of user demand and size of user bases

### Takeaway
Demand evidence is weak and indirect in what I could retrieve: supply-side signals exist (several hobby MCP servers, a thesis, vendor chord-AI features), but I found no forum or Reddit threads of composers asking for AI assistants over their Sibelius/Dorico/MuseScore/Guitar Pro files, and no reliable per-product user counts.

### Cited Findings
- Muse Group states it reaches "more than 400 million users worldwide" across its portfolio (Ultimate Guitar, MuseScore, Audacity, StaffPad, Hal Leonard); this is company-wide, not MuseScore-specific — [Muse Group](https://www.mu.se/posts/muse-group-unifies-hal-leonard-us-and-hal-leonard-europe-into-a-global-powerhouse).
- Muse Group's history page cites over 3M scores on MuseScore and over 2M tabs on Ultimate Guitar — [history.mu.se](https://history.mu.se/).
- A third-party analytics site lists the MuseScore iOS app at about 4.9M installs and roughly 264K monthly actives (estimate, mobile viewer only) — [AppGoblin](https://appgoblin.info/apps/835731296).
- The closest MuseScore forum request found is a March 2024 thread asking for AI/voice-command playback control ("play the bass line and piano only from bars 55 to 75 in a loop"); replies said nothing like it existed — [musescore.org node 361826](https://musescore.org/en/node/361826).
- Developer-side interest proxies: MuseScore repo 15,234 stars vs notation MCP servers at 26-30 stars and musicxml-abc-mcp at 262 downloads/month — [musescore/MuseScore](https://github.com/musescore/MuseScore), [tskovlund/mcp-score](https://github.com/tskovlund/mcp-score), [pypistats](https://pypistats.org/packages/musicxml-abc-mcp).

### Inferences
- The existence of 6+ independently built notation MCP servers in roughly 18 months shows builders feel the itch, but their very low adoption suggests either weak end-user pull, poor quality, or poor discoverability. The evidence cannot distinguish these.
- The likely addressable audience for a Python library is developers building notation/education/transcription products, not composers directly; composers would need an app or plugin surface.
- Because MuseScore is free, open and by far the largest community, a MuseScore-first strategy reaches the most users; a "Sibelius support" headline would be marketing over substance given the format is only reachable through export.

### Gaps
- Two targeted searches for Reddit/forum demand threads returned nothing relevant. This is a search-tool limitation as much as a finding; a manual search of r/composer, r/musescore, r/sibelius, the Steinberg Dorico forum and the Avid community is still needed before concluding demand is absent.
- No reliable user counts found for Sibelius, Dorico, Guitar Pro, or MuseScore Studio desktop specifically.
- No data on composer sentiment toward AI. Background expectation (unverified): notation communities are often hostile to generative AI, which would favour "assistant for tedious edits/conversion/proofreading" framing over "AI composes for you".

## 6. Where precisely the gap is

### Takeaway
The gap is not "AI cannot touch MIDI or notation". It is the absence of a maintained, application-independent, token-efficient score toolkit for agents: read, query, edit, validate, convert and render scores headlessly, with honest handling of the proprietary formats via MusicXML. The space is early and thinly contested, but not empty.

### Cited Findings
- Existing agent tooling is tied to a running app: mcp-score needs the MuseScore plugin window open for live editing and MuseScore installed for rendering — [tskovlund/mcp-score](https://github.com/tskovlund/mcp-score).
- Existing tooling has basic musical-model limitations (e.g. no multi-voice handling) or is unmaintained — [JordanSucher/musescore-mcp README](https://cdn.jsdelivr.net/gh/JordanSucher/musescore-mcp@main/README.md).
- Proprietary formats are not read natively by any tool found; Dorico access is "command-only, not verified" — [tskovlund/mcp-score](https://github.com/tskovlund/mcp-score); Sibelius access is via MusicXML export — [musescore.org](https://musescore.org/en/node/91181).
- LLM self-checking of symbolic music is unreliable (error detection F1 at most 27.22) — [ABC-Eval](https://arxiv.org/html/2509.23350v1).
- Domain tools substantially outperform raw-file editing by a coding agent (99.60% vs 75.40%) — [ScoreSpeak](https://digitalcommons.calpoly.edu/theses/3338).
- MusicXML is considered too verbose and inconsistent for direct LLM use — [HNote](https://arxiv.org/pdf/2509.25694).
- MusicXML round-trips between apps are inconsistent — [Steinberg forum](https://forums.steinberg.net/t/musicxml-compatibility-issue/123134).
- Vendors have shipped only narrow AI features (chord symbol generation, ML vocal synthesis) — [Avid](https://www.avid.com/press-room/2026/01/avid-powers-the-art-of-sound-at-namm-2026), [Scoring Notes](https://www.scoringnotes.com/tag/update/).

### Inferences
Candidate gaps, ranked by how well the evidence supports them:
1. **Headless, app-independent score tool layer for agents** (strongest). Everything found either drives a live GUI app or is a thin CLI wrapper. A pure-Python layer over music21/partitura/verovio offering addressable queries ("bars 12-16, violin II"), typed edits, and diff output would be distinct from existing MCP servers. ScoreSpeak is the closest prior art and should be studied before building.
2. **Deterministic validation** (strong). Given the error-detection numbers, checks such as bar-duration sums, voice consistency, instrument range, parse/compile success and MusicXML schema validity are where a library adds reliability an LLM cannot supply itself.
3. **Token-efficient, windowed score views** (plausible, unquantified). A compact model-facing representation with a faithful mapping back to MusicXML, plus published token-cost measurements, would fill a documented but unmeasured pain point.
4. **Cross-modal round trip** (plausible, fits SongChain's existing assets). Score to MIDI to audio preview and audio to MIDI to score, with rendering to SVG/PDF for visual verification. SongChain already has synthesis, Basic Pitch and Pop2Piano adapters; the missing half is MIDI-to-notation quantisation and engraving. Transcription vendors (Klangio, Songscription) already sell the audio-to-score direction as a product.
5. **Proprietary-format interop** (weakest as a differentiator). Honest scope is "MusicXML in/out with per-app quirk normalisation", optionally plus automation of an installed app. Native `.sib`/`.dorico`/`.musx` parsing appears infeasible and unsupported by any evidence found.

Risks to the repositioning:
- Vendors or Muse Group could ship an in-app assistant and absorb the end-user use case.
- Demand from composers is unproven in this research.
- The notation developer audience is small relative to MIDI/audio (download counts differ by 10-1000x).
- The space already has an academic system reporting 99.6% on precise edits; novelty must come from breadth (formats, validation, rendering, audio round trip) and maintenance quality, not from the idea itself.

### Gaps
- No evidence gathered on whether any commercial product (Soundslice, Flat.io, Noteflight, Hookpad) already exposes an agent/LLM API over scores; this could materially change the gap assessment.
- No measurement of how well existing libraries round-trip real-world MusicXML from Sibelius/Dorico/Finale exports; this is the practical crux of gap 5 and needs hands-on testing.
- MCP server coverage here is incidental; defer to the researcher who owns that area for completeness and for any servers published after my searches.
