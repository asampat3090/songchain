# Vendor and specialist forum demand for AI and automation on score files (test 3, vendor-forum half)

Scope: Steinberg Dorico forum, MuseScore (forum and GitHub), Sibelius and Avid sources, Finale migration threads, VI-Control, Scoring Notes, Soundslice, Guitar Pro-adjacent sources. Searched October 2026. About 30 search and fetch calls. Reply and view counts are only given where a fetched page showed them. The Discourse fetches showed the first page of posts (around 20) and no view counts.

Item tally (all items found, with links below):
- 6 Dorico threads asking for AI: 4 broad brainstorms or wishlists, 2 single-job asks.
- 2 MuseScore requests for "LLM edits my score": 1 GitHub issue, 1 forum thread.
- 3 Finale-migration batch-conversion threads, plus 1 paid conversion service.
- 1 OMR (scanning) thread with pricing data, from June 2026.
- 3 VI-Control threads touching on AI transcription.
- 2 open-source MCP servers for notation apps, plus 1 AI-written guide for Sibelius plugins.
- 4 vendor AI or automation launches: Dorico 6 proofreading, MuseScore Audio-to-Score, Sibelius chord AI, Muse/Cantai voices.

## (a) Demand: what score-file jobs do users ask AI or automation to do?

### Takeaway
Explicit requests for AI do show up regularly on the Dorico forum, about one new thread every few months from 2023 to 2026. But each thread is a wishlist from one person, with no replies from vendor staff, and most replies push back. The concrete jobs that keep coming up are: (1) transcribing audio or scans into an editable score, (2) proofreading and error checking, (3) "describe the edit in plain English" (natural-language editing), and (4) batch format migration out of Finale. The migration job is pull without AI attached. Generative composing gets almost no support.

### Cited Findings
**Dorico forum (forums.steinberg.net)**
- "Brainstorm - How could Dorico use AI?" (started July 5, 2023, OLDER than the focus window; at least 19 replies, runs to page 2). Requested jobs: audio-to-notation and building a score from a mockup, checking parts for errors, recognising handwritten sketches, suggesting chords or progressions, realising figured bass, re-orchestrating or transposing parts into instrument ranges, and generating parts for changing ensembles. OP GATO_ARABE: "I am not talking about things that make musicians redundant." No Steinberg staff reply. Pushback: Derrek says AI belongs in auxiliary products; Alberto_Maria calls it "AS (Artificial Stupidity)". — [Steinberg forum](https://forums.steinberg.net/t/brainstorm-how-could-dorico-use-ai/857805)
- "Possible AI usages for Dorico?" (April 30, 2025; 20 or more replies, 2 pages). OP Teo asks for automatic dynamics from a melody and for turning DAW MIDI CC automation into dynamics and hairpins. drewnichols suggests the more realistic job is cleaning up MIDI-played piano parts (split hands, assign voices, quantise). No staff reply. Serioso is "not keen on generative AI anywhere." — [Steinberg forum](https://forums.steinberg.net/t/possible-ai-usages-for-dorico/987149)
- "AI integration into jump bar?" (November 1, 2025; 8 replies, 5 users). A Finale-to-Dorico switcher asks for natural-language commands: fit a piece to 2 pages, copy part formatting, randomise pitches, write a swing groove or a 5-bar transition. He frames these as replacing Finale's JW plugins. Most replies oppose it: "I personally would _not_ welcome AI in any part of Dorico" (Serioso). hrnbouma would go back to pen and paper if Dorico became non-deterministic. Another reply notes "propagate part formatting" already exists. — [Steinberg forum](https://forums.steinberg.net/t/ai-integration-into-jump-bar/1012979)
- "AI Assistant for Harmonic Analysis and Counterpoint" (January 5 to February 3, 2026; 19 visible replies, 13 users, 2 pages). Asks for a check of harmony, counterpoint and voice-leading before publication, and for an AI that learns which proofreading flags the user dismisses. Reactions are mixed. Some support it (m.raetzmann: "a very good idea"; useful for beginners and teachers grading exercises). Others reject it: "ChatGPT is lying to you" (Rikard); AI as "a crutch" (laughreyg). Several say it needs traditional rule-based code, not LLMs. — [Steinberg forum](https://forums.steinberg.net/t/ai-assistant-for-harmonic-analysis-and-counterpoint/1019910)
- "Full score orchestral score transcription from raw audio files" (November 20-21, 2024; 2 pages). A media, broadcast and theatre user wants orchestral audio cues turned into a full score. The replies are skeptical: "separating the eggs from the omelette" (Janus); "no real solution" after decades (eheilner); one guess of 10 or more years away. Demucs, Melodyne and audio-to-MIDI tools are suggested as partial workarounds. — [Steinberg forum](https://forums.steinberg.net/t/full-score-orchestral-score-transcription-from-raw-audio-files/953096)
- "[Request] Automatic transcription of intervals" (2024). The reply says Dorico "doesn't provide any tools like this at the moment." Seen in search results only, not fetched. — [Steinberg forum](https://forums.steinberg.net/t/request-automatic-transcription-of-intervals/921564)
- "Transcribing audio and video files": a staff reply (search snippet) says attaching audio for transcription was planned but did not make Dorico 5. — [Steinberg forum](https://forums.steinberg.net/t/transcribing-audio-and-video-files/905182)

**MuseScore**
- GitHub issue #34171 "Muse Bot" (July 12, 2026; 1 comment, open, no labels and no maintainer reply). The user already exports fragments to MusicXML, has ChatGPT edit them from plain-English instructions, and re-imports them. Examples: converting tuplets, transposing into unusual modes. "Having the ability to describe in plain English what score changes you want made would be a game changer." The one comment asks for it to work offline. — [GitHub](https://github.com/musescore/MuseScore/issues/34171)
- A MuseScore forum user had ChatGPT write a batch-export script (MIDI and MusicXML) but could not export only the piano part. A commenter blames API limits. Seen as a search snippet. — [musescore.org](https://musescore.org/en/node/379040)
- "Add MuseScore to ChatGPT" feature request on the OpenAI community forum. Seen in search results only. — [OpenAI community](https://community.openai.com/t/add-musescore-to-chat-gpt/1038714)

**Scanning (OMR): a recurring job with paying users**
- "Forget Scan2Notes. The answer is SoundSlice!" (June 8-15, 2026; 19 replies). cparmerlee is re-notating 300+ big-band arrangements, about 17 parts and roughly 40 pages each. Elwro is building Dorico scores from handwritten parts and says "ChatGPT failed" on his examples. Tools compared: Scan2Notes, Soundslice, PhotoScore, PlayScore 2, SmartScore, Audiveris, ChatGPT. Soundslice: "100X better than anything else I have seen." — [Steinberg forum](https://forums.steinberg.net/t/forget-scan2notes-the-answer-is-soundslice/1034353)

**VI-Control (composers who write orchestral mockups)**
- "Audio to piano roll transcript" (2025): a tool gives a "fairly decent" transcript of dense orchestral audio. Speculation about AI orchestrators next was rebutted. — [VI-Control](https://vi-control.net/community/threads/audio-to-piano-roll-transcript.173596/)
- "Are there any companies working on notation-to-AI-generated music?" (January 2025): members note many transcription projects but little notation-to-audio work, and say the training data does not exist. — [VI-Control](https://vi-control.net/community/threads/are-there-any-companies-working-on-notation-to-ai-generated-music.159800/)
- "What will the new AI work flows look like?" (November 2025): members expect AI to "render" written notation. — [VI-Control](https://vi-control.net/community/threads/what-will-the-new-ai-work-flows-look-like.168280/)
- "A tool to scan printed music that actually works at last" (Soundslice OMR). A user praises that "if it's unsure about something it asks." — [VI-Control](https://vi-control.net/community/threads/a-tool-to-scan-printed-music-that-actuay-works-at-last.158673/)

**Guitar Pro / tab**
- No Guitar Pro forum thread asking for AI was found. The demand there is met by consumer tools that export .gp files (Songscription, Songsterr AI, Guitar2Tabs). The one user report found (BassBuzz forum) says AI tabs were hard to sync in Guitar Pro. — [BassBuzz forum](https://forum.bassbuzz.com/t/new-songsterr-ai-is-impressive/70519?page=2); [Guitar2Tabs](https://www-cf.musehub.com/app/guitar2tabs)

### Inferences
- The recurring jobs, ranked by how often they appear in vendor forums: (1) getting music in, by OMR or audio transcription; (2) error checking and proofreading; (3) Finale migration and batch conversion; (4) natural-language edits ("do X to these bars"); (5) MIDI cleanup into notation (dynamics, voices, hand splitting). Generative jobs (write a transition, harmonise, compose) are asked for least and opposed most.
- Every AI-request thread was started by one user. None got an official vendor reply. Reply counts (8-20 or more) mostly come from debate, not "+1" agreement. This is a pattern of low intensity, not a groundswell.
- The "Muse Bot" issue is the closest match to the agent toolkit idea: a user is already doing MusicXML round-trips with an LLM by hand. It is also a one-off with 1 comment.

### Gaps
- No view counts for Discourse threads (not shown in fetches). The Sibelius (Avid) community forum and the Finale forum were not reached directly. No search surfaced AI-request threads there, but this is unverified.
- Flat.io and Hooktheory community pages were not examined.

## (b) Workarounds and scripting ecosystems in use today (proxy for willingness to automate)

### Takeaway
Willingness to automate is real but limited, and it is held back by the vendors' APIs. Finale had the richest scripting culture (JW Lua / RGP Lua, FinaleScript), and its users are now orphaned. Dorico's Lua and Remote Control API only issue commands and cannot query score content, which forum users complain about. MuseScore's QML plugin API is the most open. That openness is why the first MCP servers target MuseScore. A handful of hobbyist MCP servers for notation apps exist, with small numbers of GitHub stars.

### Cited Findings
- Dorico scripting: Lua is undocumented and limited to "procedural" macros, and there is "no way of querying properties." The Remote Control API (Dorico 4+, WebSocket) exposes about 994 commands and 1,744 options but "nothing useful from the score itself." It depends on the current selection. Steinberg said "we are not able to add new functionality at this time." — [Steinberg forum: Dorico API, scripting](https://forums.steinberg.net/t/dorico-api-scripting/979496); [Scripting](https://forums.steinberg.net/t/scripting/759938); [Help understanding Dorico WebSocket API - getting score data](https://forums.steinberg.net/t/help-understanding-dorico-websocket-api-getting-score-data-notes-dynamics-lyrics/969715) (snippets; direct fetch failed)
- Community tools built on the Dorico API: a .NET library and a Rust proof-of-concept for a DaVinci SpeedEditor controller. — [.NET library](https://forums.steinberg.net/t/remote-control-api-net-library/884017); [SpeedEditor PoC](https://forums.steinberg.net/t/proof-of-concept-controlling-dorico-via-remote-api-using-davinci-resolve-speededitor/966660)
- Finale: the finale-lua GitHub organisation keeps a CC0 central repository of Lua scripts for RGP Lua (successor to JW Lua, 2021). It is not affiliated with MakeMusic. Dorico's developer said in 2024 that scripts as complex as JW/RGP Lua were "not yet possible" in Dorico. — [finale-lua lua-scripts](https://github.com/MuseCraft-Studio/lua-scripts) (mirror); [Scoring Notes on RGP Lua](https://www.scoringnotes.com/tips/rgp-lua-is-a-powerful-plug-in-for-finale/); [CDM](https://cdm.link/finale-music-notation-software-discontinued-devs-embrace-dorico/)
- Batch Finale migration: "Batch convert Finale files to MusicXML?" (August 27, 2024; 3 or more pages). The OP has "slightly over a thousand Finale files," and Finale's batch export "failed spectacularly" because of a memory leak. MichaelGood (MusicXML's creator): "Several hundred usually work fine; several thousand not so much." frans_absil's FinaleScript "may take hours ... and may occasionally stop." Daniel Spreadbury (dspreadbury) asked for the script to include in a Dorico blog post on conversion. This is the only vendor-staff engagement found across all the threads. — [Steinberg forum](https://forums.steinberg.net/t/batch-convert-finale-files-to-musicxml/929956). Related threads: [Batch conversion of Finale files](https://forums.steinberg.net/t/batch-conversion-of-finale-files/952437), [Batch MusicXML exporting from Finale](https://forums.steinberg.net/t/batch-musicxml-exporting-from-finale/929554), [Finale .musx transition advice](https://forums.steinberg.net/t/finale-musx-transition-advice/935671)
- MusicXML round-trip fidelity is a recurring complaint. In one round-trip test "around a third of the hairpins are out of place." Finale's own guide says graphical tweaks "are not typically transferred." — [Steinberg forum snippet](https://forums.steinberg.net/t/musicxml-problem-bug/100889); [Finale migration guide](https://www.finalemusic.com/blog/from-finale-to-dorico-a-migration-guide/)
- Sibelius: there is a ManuScript plugin culture, centred on Bob Zawalich. In 2025 he published a write-up on translating an apparently AI-generated plugin into ManuScript. He found it "close" but nearly every line needed changing. A GitHub repo offers a "Sibelius Plugin Development Guide designed for Claude AI use." — [Zawalich PDF](https://bobzawalich.com/wp-content/uploads/2025/06/Translating-a-possibly-AI-Sibelius-Plugin-to-ManuScript.pdf); [GitHub guide](https://github.com/Amadeus-/SebeliusPluginDevGuide). A 2025 blog post covers using AI to enter lyrics in Sibelius. — [Making the most of notation software](https://makingthemostofnotationsoftware.blog/2025/02/15/how-to-use-ai-to-quickly-enter-lyrics-in-sibelius/)
- Existing proofreading plugins: Sibelius ships a "check for parallel fifths and octaves" proofreading plugin, used in theory teaching. One user calls it "absolutely dreadful and non-dependable." MuseScore has a checkParallels plugin. — [Kent State handout](https://www.personal.kent.edu/~sbirch/Theory/11122%20Theory_II/TH2_Sibelius_Files/theory_ii_sibelius_files.htm); [Steinberg forum](https://forums.steinberg.net/t/parallel-5ths-and-8ths/114505?page=8); [checkParallels](https://github-redirect.dependabot.com/heuchi/checkParallels)
- **LLM and MCP integrations already exist (all hobbyist or alpha):**
  - tskovlund/mcp-score: 27 stars, 6 forks, 116 commits, alpha, Python 3.14+. It generates music21 to MusicXML, live-edits MuseScore 4.4.2+ through a QML WebSocket plugin, and renders via the MuseScore CLI. Dorico support is "experimental, not verified." The Sibelius bridge was removed. — [GitHub](https://github.com/tskovlund/mcp-score); [PR #93](https://github.com/tskovlund/mcp-score/pull/93); [PyPI](https://pypi.org/project/mcp-score-server/)
  - happycastle114/dorico-mcp-server: 14 stars, 5 forks, 51 tools (harmony, orchestration ranges, counterpoint checks). Aimed at Korean composition students. Reading is limited to the current selection; "full score reading requires MusicXML export." — [GitHub](https://github.com/happycastle114/dorico-mcp-server)
  - ghchen99/mcp-musescore: WebSocket plugin for MuseScore 3/4. — [Glama](https://glama.ai/mcp/servers/@ghchen99/mcp-musescore)
  - "MODEL 1", a prototyping environment that exports MusicXML to Dorico, announced on the Steinberg forum in 2026. — [Steinberg forum](https://forums.steinberg.net/t/model-1-a-music-prototyping-environment-for-scores/1033857)

### Inferences
- The notation apps do not let you read score content headlessly. Dorico's API cannot query notes, so both MCP servers fall back to MusicXML export plus a Python library (music21). That is exactly the slot a headless toolkit would fill. But it is builders filling it, not end users asking for it.
- The independent MCP servers converge on the same design: music21 plus MusicXML plus an app bridge. This validates the architecture. Star counts of 14-27 show small adoption.
- The Finale diaspora (scripting-literate users who lost JW/RGP Lua) is the user group most willing to automate. Their explicit pain is batch migration and loss of scripting, not AI.

### Gaps
- No count was found of MuseScore plugins, Sibelius plugins (Zawalich's total) or Finale Lua scripts. Repo contributor counts were not visible.
- No evidence was found of end users (as opposed to developers) using these MCP servers.

## (c) Vendor responses and stated plans

### Takeaway
Vendors ship deterministic "smart" features and narrow AI, and avoid generative AI. Dorico's team publicly distanced its proofreading feature from AI. Muse Group is the most AI-forward: free in-house Audio-to-Score and AI singing voices. Avid's AI is limited to chord autocomplete. Transcription stays in add-on products.

### Cited Findings
- Dorico 6 (2025) headline feature: the Proofreading panel runs checks continuously as you edit (metre mismatches, unbalanced repeats, duplicate markings). The team calls it a "first iteration." Forum users report noisy flags. 6.0.22 and 6.1 extended it. — [Scoring Notes review](https://www.scoringnotes.com/reviews/dorico-6/); [6.0.22 news](https://www.scoringnotes.com/news/dorico-6-0-20/); [Sound On Sound](https://www.soundonsound.com/news/steinberg-launch-dorico-6); [Proofreading Dorico 6 thread](https://forums.steinberg.net/t/proofreading-dorico-6/987115?page=3)
- The Dorico team (secondhand, quoted by a forum member) said there is "nothing artificial" about proofreading, "certainly not in the generative-AI sense." No direct Spreadbury statement on AI was found. — [Steinberg forum](https://forums.steinberg.net/t/ai-integration-into-jump-bar/1012979)
- MuseScore (August 17, 2026): free Audio-to-Score (beta) on musescore.com. MP3 or YouTube link in, MSCZ out. Capped at 30 MB (about 3 minutes). Solo piano and acoustic guitar only. The model is trained in-house. — [Muse blog](https://www.mu.se/posts/musescore-audio-score-features)
- MuseScore Studio 4.6: Cantai AI singing voices, "ethically trained" on paid, contracted singers. — [Sound On Sound](https://www.soundonsound.com/news/musescore-studio-gains-cantai-integration); roadmap at [musescore.org 4.5-and-beyond](https://musescore.org/en/4.5-and-beyond)
- Avid Sibelius: AI chord-symbol autocomplete (June 2023, OLDER). Decondensing into parts in 2025.2 (not AI-branded). Transcription is sold separately as AudioScore Ultimate. A NAMM 2025 preview mentioned "speech-to-text AI," but I could not confirm that it shipped. — [Avid June 2023](https://www.avid.com/resource-center/whats-new-in-sibelius-june-2023); [Avid 2025.2](https://www.avid.com/resource-center/sibelius-february-2025-release); [AudioScore](https://www.avid.com/plugins/audioscore-ultimate)
- Scoring Notes coverage: a NAMM 2026 interview with klang.io's Sebastian Murgul (February 14, 2026) frames transcription as "a starting point, not an endpoint." Scoring Notes' tool index now lists AI arranging tools (ArrangementLabs, NotationAI, ScoreSynth) and transcription tools (Klang.io, Songscription). — [Scoring Notes article](https://www.scoringnotes.com/news/namm-2026-klangio-sebastian-murgul/); [podcast](https://www.scoringnotes.com/podcast/namm-2026-an-interview-with-sebastian-murgul/); [2025 year in review](https://www.scoringnotes.com/meta/2025-a-year-in-review/)
- Soundslice's founder (Adrian Holovaty) answers in the Dorico forum: "The main point of Soundslice is to be a learning/teaching tool," and scanning was built to get music into accounts. — [Steinberg forum](https://forums.steinberg.net/t/forget-scan2notes-the-answer-is-soundslice/1034353)
- Finale: discontinued August 2024. Crossgrade to Dorico; support ran to August 2025. Steinberg published a migration guide. — [Scoring Notes](https://www.scoringnotes.com/news/makemusic-ends-development-and-availability-of-finale/); [Dorico blog](https://blog.dorico.com/2024/08/finale-sunset/)

### Inferences
- Vendors are shipping the jobs that would compete most with an agent toolkit (proofreading, audio-to-score) as native, non-generative or free features. Error checking and basic transcription inside the apps will be commoditised.
- Vendors are not opening read APIs. That is the gap left open for a third party.

### Gaps
- No primary statement from Daniel Spreadbury or Steinberg on AI policy. No Avid roadmap statement on LLMs.

## (d) Resistance to AI

### Takeaway
Resistance is the majority voice on the Dorico forum and it is principled. The objections are non-determinism, hallucination, copyright and training data, loss of craft, and the opportunity cost for a small dev team. Acceptance is conditional: optional, deterministic or reviewable, and limited to "menial" jobs.

### Cited Findings
- "I personally would _not_ welcome AI in any part of Dorico." Another user would go back to pen and paper if Dorico became non-deterministic. AI is "near totally useless for factual retrieval," acceptable only for menial tasks. — [Steinberg forum](https://forums.steinberg.net/t/ai-integration-into-jump-bar/1012979)
- "not keen on generative AI anywhere"; dynamics are interpretive. — [Steinberg forum](https://forums.steinberg.net/t/possible-ai-usages-for-dorico/987149)
- "ChatGPT is lying to you"; AI as "a crutch"; demands for an off switch. — [Steinberg forum](https://forums.steinberg.net/t/ai-assistant-for-harmonic-analysis-and-counterpoint/1019910)
- Copyright: "Music copyright is absolutely draconian." Pastiche and feedback-loop worries. — [Steinberg forum](https://forums.steinberg.net/t/brainstorm-how-could-dorico-use-ai/857805)
- MuseScore forum: "Is MuseScore regarded as A.I.?" A user says they would lose motivation if transcription and arranging were automated. — [musescore.org](https://musescore.org/en/node/388539)
- ChatGPT failed at reading scanned or handwritten parts in the June 2026 OMR thread. — [Steinberg forum](https://forums.steinberg.net/t/forget-scan2notes-the-answer-is-soundslice/1034353)

### Inferences
- A toolkit for this audience should be framed as deterministic tooling that an agent drives (read, validate, convert, check), with human review. It should not be framed as "AI that writes music." "Remember my choices" and proofreading were the ideas the skeptics accepted.

### Gaps
- No quantitative sentiment measure (polls, vote counts).

## (e) Paid tools and willingness to pay, with demand verdict

### Takeaway
People do pay for getting music into notation (OMR and audio transcription) and for migration services, mostly through low-cost subscriptions. Pro users resist subscriptions and ask for pay-per-page or perpetual licences. No paid orchestration-checking or "AI score assistant" product with traction was found in these forums.

### Cited Findings
- Soundslice Plus: $5/month (billed $50/year) for 100 scanned pages/month (user report). The free tier gave 2 single-page scans/month in 2024. — [Steinberg forum](https://forums.steinberg.net/t/forget-scan2notes-the-answer-is-soundslice/1034353); [Simon Willison, June 2024](https://feeds.simonwillison.net/2024/Jun/20/music-scanning-by-soundslice/)
- Scan2Notes: subscription only, 50 scans/month, no free trial. "the subscriptions make no sense." PlayScore 2 is a subscription; SmartScore and PhotoScore are perpetual licences (PhotoScore last updated about 6 years ago). — [Steinberg forum](https://forums.steinberg.net/t/forget-scan2notes-the-answer-is-soundslice/1034353)
- Klang.io sells subscriptions (Transcription Studio, Universe; 40% spring sale to April 6, 2026). Songscription has Free, Plus and Pro plans. AnthemScore is a one-time purchase. Exact prices not verified. — [Klang.io sale](https://news.hummingbirdmedia.com/klangio-announces-spring-sale-40-off-transcription-studio-and-universe-subscriptions); [Songscription comparison (vendor)](https://www.songscription.ai/blog/songscription-vs-klangio-vs-anthemscore)
- Avid AudioScore Ultimate is sold as a separate transcription add-on. — [Avid](https://www.avid.com/plugins/audioscore-ultimate)
- Just a Theory Press sells Finale-to-Dorico conversion of scores and parts, quoted per project. Price not public. — [Just a Theory Press](https://justatheorypress.com/pages/finale-conversion-services)
- MuseScore's Audio-to-Score is free, which caps what a third party can charge for simple piano or guitar transcription. — [Muse blog](https://www.mu.se/posts/musescore-audio-score-features)

### Inferences: demand verdict
- **Verdict for "AI assistant or agent working on score files," from vendor and specialist forums: WEAK.** The evidence is not absent: there are recurring wishlist threads (about 6 Dorico threads from 2023 to 2026), 1 GitHub issue describing a manual ChatGPT-to-MusicXML loop, and 2-3 hobbyist MCP servers. But every thread is a one-off, there is no vendor endorsement, most replies are hostile or skeptical, and the integrations have small star counts.
- **Jobs with the most pull, ranked:**
  1. Getting music in: OMR scanning and audio-to-score. Recurring, with paying users and multiple vendors, but crowded and now partly free (MuseScore).
  2. Batch format migration and conversion (Finale to MusicXML to Dorico/MuseScore, at the 1,000-file scale). This is real, painful and vendor-acknowledged. It peaked from 2024 to 2025 and is time-limited.
  3. Proofreading and validation (ranges, metre, parallels, duplicate markings). Accepted even by AI skeptics, but Dorico 6 now ships it natively.
  4. Natural-language score edits through MusicXML round-trips (the Muse Bot pattern). The best match for an agent toolkit, with the weakest volume.
- **Implication for SongChain:** the vendor-forum audience will not pull a "headless score toolkit for AI agents" product by itself. The more credible customers are developers already building notation MCP servers. Each of them reinvented music21 plus MusicXML plus an app bridge, because app APIs cannot read scores. That is evidence for an infrastructure niche (headless read, query and validate), not for end-user demand.

### Gaps
- No subscriber or revenue figures for any transcription or OMR vendor.
- No prices for conversion services, or for human transcription and copyist work, in these sources.
- No paid orchestration-checking plugin was found.
