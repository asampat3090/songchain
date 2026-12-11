# Music/audio integrations for AI agents and the plugin ecosystems a music tool could ship into (as of 13 Oct 2026)

Method note: GitHub star counts and "last push" dates marked "(GitHub API, 2026-10-13)" were pulled live with `gh api` / `gh search repos` on 13 Oct 2026 and are linked to the repo. "Last push" is the last push to any branch, not necessarily a release. Directory and blog figures carry their own dates. Anything not confirmed in this session is listed under Gaps or flagged "unverified".

## 1. What music/audio/DAW/notation MCP servers exist today?

### Takeaway
Every major DAW and most live-coding and notation tools now have at least one community MCP server, but adoption is very top-heavy: ahujasid/ableton-mcp (~3.2k stars) is the only music MCP project above ~650 stars besides vendor servers (ElevenLabs ~1.5k, MiniMax ~1.6k), and almost everything else sits between 0 and 250 stars. The category is crowded with DAW remote-control servers and thin on file-based symbolic and audio processing.

### Cited Findings

DAW control (stars / last push from GitHub API, 2026-10-13)
- ahujasid/ableton-mcp: 3,177 stars, pushed 2026-09-22. Python, MIT. Socket to an Ableton MIDI Remote Script; creates tracks, MIDI clips, loads devices, transport. No audio export. — [GitHub](https://github.com/ahujasid/ableton-mcp); capabilities and limits ("timeouts, third-party plugins, no audio export") per [mcp.directory guide](https://mcp.directory/blog/ableton-mcp-complete-guide-2026)
- Same author's Blender MCP has 30,619 stars, roughly 10x the Ableton one. — [GitHub](https://github.com/ahujasid/mcp-for-blender)
- Simon-Kansara/ableton-live-mcp-server: 394 stars, last push 2025-03-26 (stale). OSC via AbletonOSC. — [GitHub](https://github.com/Simon-Kansara/ableton-live-mcp-server)
- adamjmurray/producer-pal: 328 stars, pushed 2026-10-13. Max for Live device exposing an MCP server; advertises Claude, Gemini, ChatGPT, Ollama support. — [GitHub](https://github.com/adamjmurray/producer-pal)
- uisato/ableton-mcp-extended: 275 stars, pushed 2026-05-07. — [GitHub](https://github.com/uisato/ableton-mcp-extended)
- xiaolaa2/ableton-copilot-mcp: 93 stars, pushed 2026-07-29; TypeScript on ableton-js, arrangement view. — [GitHub](https://github.com/xiaolaa2/ableton-copilot-mcp)
- jpoindexter/ableton-mcp: 56 stars; "200+ tools via MCP, REST API, and Max for Live". — [GitHub](https://github.com/jpoindexter/ableton-mcp)
- glincker/ableton-skills: 39 stars, created 2026-04-27, pushed 2026-09-23. A skills pack (not a server) for Claude Code, Cursor, Codex, Gemini CLI that "pairs with any Ableton MCP server". — [GitHub](https://github.com/glincker/ableton-skills)
- The official MCP registry returns 4 further Ableton servers on a search for "ableton" (e.g. one with "156 typed tools ... and offline .als analysis", one with 97 tools for Windows). — [MCP registry API](https://registry.modelcontextprotocol.io/v0/servers?search=ableton&limit=100&version=latest) (queried 2026-10-13)
- REAPER has at least six competing servers, none dominant: bonfire-systems/reaper-mcp 154 stars (pushed 2026-10-07), dschuler36/reaper-mcp-server 129, xDarkzx/Reaper-MCP 91 ("181 tools"), shiehn/total-reaper-mcp 85 ("100% ReaScript coverage"), TwelveTake-Studios/reaper-mcp 79 ("176 tools"). — [bonfire](https://github.com/bonfire-systems/reaper-mcp), [dschuler36](https://github.com/dschuler36/reaper-mcp-server), [xDarkzx](https://github.com/xDarkzx/Reaper-MCP), [shiehn](https://github.com/shiehn/total-reaper-mcp), [TwelveTake](https://github.com/TwelveTake-Studios/reaper-mcp)
- Logic Pro: MongLong0214/logic-pro-mcp 126 stars (pushed 2026-10-13); koltyj/logic-pro-mcp 117 stars (pushed 2026-09-05), Swift, 8 dispatcher tools + 7 resources, uses AppleScript/Accessibility/virtual MIDI. — [MongLong0214](https://github.com/MongLong0214/logic-pro-mcp), [koltyj](https://github.com/koltyj/logic-pro-mcp)
- FL Studio: karl-andres/fl-studio-mcp 208 stars (pushed 2026-09-30); calvinw/fl-studio-mcp 43 stars, 4 piano-roll tools. — [karl-andres](https://github.com/karl-andres/fl-studio-mcp), [calvinw](https://github.com/calvinw/fl-studio-mcp)
- Bitwig: WeModulate/bitwig-mcp-server 73 stars, last push 2025-04-10 (stale); fabb/WigAI 62 stars (native controller extension, pushed 2026-04-17). — [WeModulate](https://github.com/WeModulate/bitwig-mcp-server), [WigAI](https://github.com/fabb/WigAI)
- GarageBand: only toy-scale projects, top is visualfart/garageband-mcp at 3 stars (virtual MIDI). — [GitHub](https://github.com/visualfart/garageband-mcp)
- Pro Tools: skrul/protools-mcp-server, 19 stars, 36 tools on the official PTSL gRPC API, read-only by default, last push 2026-01-26. — [GitHub](https://github.com/skrul/protools-mcp-server)
- Cubase has two macOS-only servers driven by virtual MIDI / MIDI Remote; Studio One has none. — [ChatForest review, updated May 2026](https://chatforest.com/reviews/music-audio-production-mcp-servers/)

Notation
- ghchen99/mcp-musescore: 115 stars, pushed 2026-10-13, MIT. WebSocket plugin inside MuseScore; notes, rests, measures, lyrics, undo. — [GitHub](https://github.com/ghchen99/mcp-musescore)
- JordanSucher/musescore-mcp: 30 stars, last push 2025-04-20 (stale); no multi-voice per staff. — [GitHub](https://github.com/JordanSucher/musescore-mcp); limitation per [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/)
- tskovlund/mcp-score: 26 stars, created 2026-02-25, pushed 2026-10-12, MIT, self-described alpha. See section 2. — [GitHub](https://github.com/tskovlund/mcp-score)
- Dorico: happycastle114/dorico-mcp-server, 14 stars, last push 2026-01-06. Sibelius: a GitHub repo search for "sibelius mcp" returned nothing. — [GitHub](https://github.com/happycastle114/dorico-mcp-server)
- LilyPond: wspringer/lilypond-mcp, 1 star (engraves to PDF/EPS/SVG/PNG). — [GitHub](https://github.com/wspringer/lilypond-mcp)

Live coding
- williamzujkowski/live-coding-music-mcp (formerly strudel-mcp-server): 244 stars, pushed 2026-10-12. Controls Strudel.cc through Playwright; 40+ tools per its README, including audio analysis and MIDI import/export. — [GitHub](https://github.com/williamzujkowski/live-coding-music-mcp); tool list per [Glama README mirror](https://glama.ai/mcp/servers/@williamzujkowski/strudel-mcp-server/blob/6a12613c9a6e68854cc322c243fcf516ec143016/README.md)
- phildougherty/strudel-mcp-bridge: 21 stars, last push 2025-10-22. — [GitHub](https://github.com/phildougherty/strudel-mcp-bridge)
- Sonic Pi: abhishekjairath/sonic-pi-mcp, 19 stars, pushed 2026-03-22. Its Show HN (March 2025) got 5 points. — [GitHub](https://github.com/abhishekjairath/sonic-pi-mcp), [HN](https://news.ycombinator.com/item?id=43454003)
- SuperCollider: Tok/SuperColliderMCP 26 stars (last push 2025-05-14); Synohara/supercollider-mcp 10 stars. — [Tok](https://github.com/Tok/SuperColliderMCP), [Synohara](https://github.com/Synohara/supercollider-mcp)
- TidalCycles: a GitHub repo search for "tidalcycles mcp" returned no repos; Strudel (the JS port) is the de facto target. — [Strudel server README](https://glama.ai/mcp/servers/@williamzujkowski/strudel-mcp-server/blob/6a12613c9a6e68854cc322c243fcf516ec143016/README.md)

MIDI and theory
- tubone24/midi-mcp-server: 54 stars, pushed 2026-04-12. One tool that turns structured JSON into a .mid file; later versions add chord names and a piano-roll preview UI; stdio/HTTP/Cloudflare Workers. — [GitHub](https://github.com/tubone24/midi-mcp-server); features per [Glama listing](https://glama.ai/mcp/servers/rg3jgfsfc5)
- mikeborozdin/vibe-composer-midi-mcp: 25 stars; its HN posts got 5 and 2 points. — [GitHub](https://github.com/mikeborozdin/vibe-composer-midi-mcp), [HN](https://news.ycombinator.com/item?id=45161508)
- sandst1/mcp-server-midi: 17 stars, last push 2025-04-16; virtual MIDI out port (Note On/Off, CC, sequences). — [GitHub](https://github.com/sandst1/mcp-server-midi)
- Hardware-specific MIDI servers exist but are tiny: digitakt-midi-mcp 9 stars, morningstar-midi-mcp 2 stars; roomi-fields/osc-bridge (9 stars) claims an OSC/MIDI/SysEx bridge for 849 synths. — [digitakt](https://github.com/feamster/digitakt-midi-mcp), [osc-bridge](https://github.com/roomi-fields/osc-bridge)
- Music theory: BluesPrince/thiri-mcp, 11 stars (chord and Roman-numeral analysis, voicing, reharmonisation); voho/midi-composer-mcp, 1 star. — [thiri](https://github.com/BluesPrince/thiri-mcp), [voho](https://github.com/voho/midi-composer-mcp)
- music21: brightlikethelight/music21-mcp-server 26 stars (pushed 2026-06-23); kokoye2007 fork-like variant 3 stars; viktorkelemen/music21-composer-mcp 1 star; FernandoDaSilva-T/music21-mcp 0 stars. — [brightlikethelight](https://github.com/brightlikethelight/music21-mcp-server), [viktorkelemen](https://github.com/viktorkelemen/music21-composer-mcp)

Generation, voice, streaming, analysis
- elevenlabs/elevenlabs-mcp: 1,536 stars, ARCHIVED (last push 2026-08-20); ChatForest says it was archived on 20 Aug 2026 and replaced by a hosted endpoint. ElevenLabs also maintains elevenlabs/skills (485 stars, created 2026-01-24). — [elevenlabs-mcp](https://github.com/elevenlabs/elevenlabs-mcp), [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/), [elevenlabs/skills](https://github.com/elevenlabs/skills)
- MiniMax-AI/MiniMax-MCP: 1,585 stars, official, covers TTS/music/video APIs. — [GitHub](https://github.com/MiniMax-AI/MiniMax-MCP)
- Suno has no official MCP; wrappers go through third-party API resellers or browser automation: AceDataCloud/SunoMCP 65 stars, CodeKeanu/suno-mcp 14 stars. A repo search for "udio mcp" returned nothing. — [SunoMCP](https://github.com/AceDataCloud/SunoMCP), [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/)
- Spotify: varunneal/spotify-mcp 613 stars (last push 2026-03-11, marked inactive by ChatForest); marcelmarais/spotify-mcp-server 479 stars (pushed 2026-10-13). — [varunneal](https://github.com/varunneal/spotify-mcp), [marcelmarais](https://github.com/marcelmarais/spotify-mcp-server)
- Audio analysis/editing: hugohow/mcp-music-analysis (librosa + Whisper) 30 stars, last push 2025-08-12; misbahsy/video-audio-mcp (FFmpeg, 30+ tools) 89 stars, last push 2025-05-24. — [mcp-music-analysis](https://github.com/hugohow/mcp-music-analysis), [video-audio-mcp](https://github.com/misbahsy/video-audio-mcp)
- The official registry lists 47 servers matching "audio" (TTS, transcription, stem separation, loudness analysis, an "audio-file-mcp-app" with playback/spectrogram) but only 2 matching "midi", one of which is unrelated. — [MCP registry API](https://registry.modelcontextprotocol.io/v0/servers?search=audio&limit=100&version=latest) (queried 2026-10-13)

Vendor-official
- Anthropic launched "Claude for Creative Work" on 28 Apr 2026 with nine connectors including Ableton and Splice. — [Anthropic](https://anthropic.com/news/claude-for-creative-work); list per [noqta.tn](https://noqta.tn/en/news/anthropic-claude-creative-connectors-blender-adobe-2026)
- The Ableton connector is a documentation/knowledge assistant (manuals, KB, videos), labelled experimental; it does not control Live. Splice's MCP server (beta) searches sounds, builds stacks and downloads assets. — [Sonic Field, 29 Apr 2026](https://sonicfield.org/ai-agents-enter-the-studio-the-mcp-turn-in-audio)
- Epidemic Sound has an official MCP server in public beta since September 2025. — [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/)

### Inferences
- The supply of DAW remote-control servers is saturated (6+ for REAPER, 10+ for Ableton), and they compete on tool count (97, 156, 176, 181, 200+), which suggests little differentiation.
- No server found wraps open music models (MusicGen, Basic Pitch, Pop2Piano) behind MCP: a repo search for "musicgen mcp" and "basic pitch mcp" returned nothing. Model-backed generation over MCP is dominated by hosted commercial APIs (ElevenLabs, MiniMax, Suno resellers).
- Star counts are small relative to the general MCP ecosystem, so "popular" in music MCP means a few hundred stars; a well-executed entry can become a top-5 project in its niche with modest traction.

### Gaps
- Star counts are a weak proxy for use; no install or usage numbers were found for any music MCP server except a third-party "13.6K downloads" figure for ableton-mcp on [Playbooks](https://playbooks.com/mcp/ahujasid-ableton-live) whose method is unstated.
- No official MCP or agent integration was found from Avid, Steinberg, MuseScore (Muse Group), Cockos, Image-Line or Bitwig; I did not search each vendor's site directly, so absence is unverified.
- The official registry search for "music" failed (non-JSON response), so the registry count for that term is unknown.
- Tool quality was not tested hands-on; maturity judgements rest on READMEs, activity dates and one third-party review.

## 2. Is there already an MCP server or agent skill for symbolic score work (MusicXML/ABC/MIDI read, analyse, edit, convert, render)?

### Takeaway
Yes, but in fragments and with little adoption: three projects cover parts of it (mcp-score for MusicXML generation plus MuseScore rendering, music21-mcp-server for analysis, mcp-music-studio for ABC with inline sheet music), each under 120 stars. No single server found does read, analyse, edit, convert and render across MusicXML/ABC/MIDI/audio, and none bridges symbolic and audio (transcription, synthesis, stitching).

### Cited Findings
- tskovlund/mcp-score (26 stars, MIT, alpha, created Feb 2026): the assistant writes a music21 script that exports MusicXML (via a bundled `score-generate` skill in Claude Code, or `generate_score` tool elsewhere); `render_score` exports PDF, PNG, MIDI, MP3, WAV or MusicXML through the MuseScore Studio 4 CLI; live-edit tools talk to a running MuseScore 4.4.2+ via a QML WebSocket plugin; Dorico support is experimental and command-only. — [Glama listing](https://glama.ai/mcp/servers/tskovlund/mcp-score), [GitHub](https://github.com/tskovlund/mcp-score)
- mcp-score limitations: requires Python 3.14+, requires MuseScore installed, `generate_score` executes model-written scripts with the user's privileges. — [Glama listing](https://glama.ai/mcp/servers/tskovlund/mcp-score)
- brightlikethelight/music21-mcp-server (26 stars, MIT, on PyPI, 84% coverage badge, 196 commits, 19 open PRs): 13 tools: import/list/info/export/delete score, analyze key/chords/harmony/voice-leading, recognise patterns, harmonise melody, generate counterpoint, imitate style. Formats: MusicXML, MIDI, ABC, LilyPond, music21 corpus. Interfaces: MCP, HTTP, CLI, Python. — [GitHub](https://github.com/brightlikethelight/music21-mcp-server)
- That server shows no PDF or audio rendering, and transposition/time-stretch/orchestration are advertised but not among the 13 named tools; its README says Docker/Kubernetes/auth features were removed as "too unstable" while the repo description still advertises them. — [GitHub](https://github.com/brightlikethelight/music21-mcp-server)
- linxule/mcp-music-studio (74 stars, AGPL-3.0, created 2026-03-18, pushed 2026-10-13, 282 commits): tools `play-sheet-music` (render and play ABC), `play-live-pattern` (Strudel), `analyze-harmony`, `convert-abc-to-strudel`, `create-share-link`; exports WAV or MIDI; no MusicXML. It is a fork of the "Sheet Music Server" example in Anthropic's MCP ext-apps repo. The player renders inline in Claude/claude.ai and other MCP Apps hosts; terminal clients get a browser link. Offered as a hosted remote server and via `npx`. — [GitHub](https://github.com/linxule/mcp-music-studio)
- strongbeen04/MUSESCORE-MCP wraps the MuseScore CLI for converting .mscz/MusicXML/MIDI; 1 star. — [Glama](https://glama.ai/mcp/servers/strongbeen04/MUSESCORE-MCP), [GitHub](https://github.com/strongbeen04/MUSESCORE-MCP)
- An "audio2score-mcp" (audio to MIDI to MusicXML via music21) appears in Glama search results; a GitHub repo search for that name returned nothing. — [Glama search result summary](https://glama.ai/mcp/servers/t9yzo1fu4j)
- raulkivi/sheet-music-mcp: "six MCP servers that help choir singers digitize, render, synthesize, compare, and sing along with sheet music", 0 stars, pushed 2026-10-11. — [GitHub](https://github.com/raulkivi/sheet-music-mcp)
- ChatForest's review lists "no Sibelius, Finale, or Dorico servers, and no sheet music OCR" as notation gaps. — [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/)
- GitHub repo searches on 2026-10-13 for "musicxml mcp", "abc notation mcp", "musicxml claude skill", "midi claude skill", "music skill SKILL.md" returned no repositories. — searched via [GitHub search](https://github.com/search?q=musicxml+mcp&type=repositories)

### Inferences
- The closest functional overlap with SongChain is music21-mcp-server (analysis) plus mcp-score (generate/render). Neither offers audio-to-MIDI transcription, MIDI-to-audio synthesis, model-backed generation, or temporal composition (concat/overlay/loop), which is SongChain's existing surface.
- What is missing in the field: (1) one install that covers convert + analyse + edit + render without requiring a desktop notation app; (2) cross-modality (audio in, score out; score in, audio out); (3) a skill-first package (no music-notation Agent Skill surfaced in searches apart from mcp-score's bundled one and DAW-oriented ableton-skills); (4) inline score/audio preview outside the AGPL mcp-music-studio.
- mcp-music-studio being a fork of an official ext-apps example means an inline sheet-music UI has a ready MIT-licensed starting point.

### Gaps
- None of these servers was run; "how good is it" rests on READMEs and activity. No user reviews or issue-tracker analysis was done.
- Did not verify whether SongChain itself handles MusicXML/ABC today (project docs mention MIDI and audio only), so the "convert" gap may apply to SongChain too.
- GitHub repo search only matches names/descriptions; skills living inside larger skill collections would be missed.

## 3. How large and active are the distribution channels in 2026?

### Takeaway
MCP is the largest cross-client channel (about 30k unique servers in the official registry in Sept 2026 and roughly 97M monthly SDK downloads in March 2026), and Agent Skills grew faster still by listing count (skills.sh claims over 1M skills and ~280M installs). ComfyUI has the biggest verified creative end-user base (4M+ users) but a tiny music/MIDI node population; ChatGPT's app directory is still small (roughly 900 to 1,950 apps).

### Cited Findings

MCP
- Official MCP registry: 30,375 unique servers (99,114 version records) as of 10 Sep 2026, about 3x the ~9,650 in May 2026; August 2026 alone added 6,265. 54.8% remote-only, 38.9% local-only. Local packages: npm 8,673, PyPI 3,684, mcpb bundles 1,158, OCI 899. — [devtoolhub analysis](https://devtoolhub.com/mcp-registry-by-the-numbers/)
- Quality signal from the same analysis: 62% of servers have exactly one published version; ~18,200 publishers of whom 16,356 have a single server; the top 10 publishers account for 17.7% (largest has 1,505 servers). — [devtoolhub analysis](https://devtoolhub.com/mcp-registry-by-the-numbers/)
- Glama listed 50,845 open-source MCP servers on 3 Jul 2026 per one comparison, and ~71,258 on 2 Aug 2026 per a tracking dataset; Smithery ~7,000 and PulseMCP ~11,000 in older, less reliable figures. — [mcptoplist dataset](https://huggingface.co/datasets/BIFF-AI/mcptoplist), [claudemarket comparison](https://claudemarket.ai/blog/best-mcp-server-directories)
- MCP SDK monthly downloads: ~97M in March 2026, up from 22M in April 2025 (Agentic AI Foundation conference slide). — [Angie Jones slides](https://hosted-files.sched.co/mcpbengaluru26/c3/Angie%20Jones.pdf)
- 52.1M weekly npm downloads for the week of 9 Aug 2026 (single blog source). — [Towards AI](https://pub.towardsai.net/is-mcp-dead-its-npm-downloads-just-beat-openai-and-anthropic-277c81458c26)
- Reference repos (GitHub API, 2026-10-13): modelcontextprotocol/servers 91,202 stars; python-sdk 24,560; PrefectHQ/fastmcp 28,061; registry 7,347. — [servers](https://github.com/modelcontextprotocol/servers), [python-sdk](https://github.com/modelcontextprotocol/python-sdk), [fastmcp](https://github.com/PrefectHQ/fastmcp)
- MCP Apps (inline UI) hosts per official docs: Claude, Claude Desktop, VS Code GitHub Copilot, Microsoft 365 Copilot, Goose, Postman, MCPJam, Archestra.AI. ChatGPT is named by third-party/launch-era sources but not in that list. — [MCP Apps overview](https://modelcontextprotocol.io/extensions/apps/overview); ChatGPT claim per [policylayer glossary](https://policylayer.com/glossary/mcp-apps)

Claude Code plugins and Agent Skills
- anthropics/skills has 180,842 stars; anthropics/claude-plugins-official has 37,778 stars (GitHub API, 2026-10-13). — [skills](https://github.com/anthropics/skills), [claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
- The official plugin marketplace had 101 plugins (68 from partners) in March 2026. — [Build to Launch](https://buildtolaunch.substack.com/p/best-claude-code-plugins-tested-review)
- Third-party counts of all Claude Code plugins range from 3,688 plugins across 1,463 marketplace repos (Aug 2026 crawl) to ~32,000 "active plugins" from ~13,000 authors (Apr 2026 aggregator); neither is independently verified. — [Claude Market](https://www.claudemarket.ai/blog/claude-code-plugin-ecosystem-data-2026), [claudepluginhub](https://www.claudepluginhub.com/blog/what-are-claude-code-plugins)
- Claude Code auto-adds Anthropic's official marketplace on first interactive session; other marketplaces are any repo with `.claude-plugin/marketplace.json`, added by the user. The same plugin format also installs on claude.ai and Cowork with a different component set. — [Claude Code plugin docs](https://code.claude.com/docs/en/plugins)
- skills.sh (Vercel) reports more than 1 million skills and nearly 280 million installs within seven months of its January 2026 launch (vendor's own figure). vercel-labs/skills CLI: 34,165 stars. — [Vercel](https://vercel.com/blog/state-of-agent-skills), [GitHub](https://github.com/vercel-labs/skills)
- Agent Skills were published as an open standard in December 2025 and the SKILL.md format is reported to run in Claude Code, Codex CLI, Cursor and Gemini CLI as of May 2026 (single secondary source). — [developertoolkit.ai](https://developertoolkit.ai/en/developer-scorecard-guide/agent-skills/)

ChatGPT apps
- OpenAI opened app submissions and an in-ChatGPT directory in December 2025. — [OpenAI](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)
- Directory size: "almost 900" apps in May 2026 (Digiday via ATDb); 1,952 apps per ChatApp Radar (undated, mid-2026), which says the directory roughly doubled in six months. — [ATDb](https://www.theatdb.com/news/retailers-are-rushing-to-build-ai-apps-its-unclear-if-shoppers-will-use-them), [ChatApp Radar on Product Hunt](https://www.producthunt.com/p/chatapp-radar/chatapp-radar)
- Since 9 Jul 2026 the app directory was migrated to a "Plugins Directory" covering ChatGPT and Codex. — [OpenAI help](https://help.openai.com/pt-br/articles/9309188-add-files-from-connected-apps-in-chatgpt)

ComfyUI
- Comfy Org (April 2026 funding announcement: $30M at $500M valuation) claims over 4 million users, 60,000+ contributor-built nodes and 150,000+ daily downloads. — [ComfyUI](https://www.comfyui.org/en/comfyui-raises-30m-to-scale-open)
- Comfy-Org/ComfyUI 137,272 stars; ComfyUI-Manager 16,433 stars (GitHub API, 2026-10-13). — [ComfyUI](https://github.com/Comfy-Org/ComfyUI), [Manager](https://github.com/Comfy-Org/ComfyUI-Manager)
- The Comfy Registry API reports 5,991 node packs in total; a search for "audio" returns 317 and for "midi" returns 8 (queried 2026-10-13). — [Registry API](https://api.comfy.org/nodes?limit=1&page=1), [audio search](https://api.comfy.org/nodes/search?search=audio&limit=15), [midi search](https://api.comfy.org/nodes/search?search=midi&limit=10)
- MIDI-related packs have low registry download counts: jovi_midi 3,540, comfyui_controlfreak 3,185, some-mw (sing to MIDI) 2,244, ComfyUI-MIDI-Edit 501, ComfyUI-MuScriptor (audio to MIDI) 296, ComfyUI-basic-pitch 0. — [Registry API midi search](https://api.comfy.org/nodes/search?search=midi&limit=10)
- Open music generation is active around ComfyUI: ace-step/ACE-Step-1.5 has 13,485 stars; the official ACE-Step-ComfyUI node pack has 82 stars (last push 2026-03-01). — [ACE-Step-1.5](https://github.com/ace-step/ACE-Step-1.5), [ACE-Step-ComfyUI](https://github.com/ace-step/ACE-Step-ComfyUI)

Hugging Face Spaces / Gradio
- Any Gradio Space becomes an MCP server by adding `mcp_server=True` to `launch()`; the Hub has an `mcp-server` filter. — [HF Hub docs](https://huggingface.co/docs/hub/en/spaces-mcp-servers)
- Top music-related Spaces tagged mcp-server by likes (HF API, 2026-10-13): fffiloni/image-to-music-v2 577, sanchit-gandhi/musicgen-streaming 297, victor/MiniMax-Music3-Jam 106, hugging-apps/muscriptor-music-transcription 70; then single digits. — [HF API](https://huggingface.co/api/spaces?filter=mcp-server&search=music&limit=20&sort=likes&direction=-1)
- gradio-app/gradio: 43,746 stars. — [GitHub](https://github.com/gradio-app/gradio)

### Inferences
- Registry numbers overstate real competition: most entries are single-version, bulk-published or abandoned, so discovery depends on curation (official directories, vendor connector lists, reviews), not on being listed.
- ComfyUI offers the largest proven creative audience but its music/MIDI corner is small in both supply (8 packs matching "midi") and demand (low thousands of downloads), so it is low-saturation but also low-pull unless paired with a popular music model such as ACE-Step.
- Getting into Anthropic's official plugin marketplace (about 100 plugins in March 2026, auto-added for every Claude Code user) is far higher leverage than a third-party marketplace entry, but it is curated and partner-heavy.

### Gaps
- No user/MAU numbers were found for MCP clients (Claude Desktop, Claude Code, Cursor, VS Code, Gemini CLI) or for ChatGPT apps usage.
- mcp.so server count not found. Smithery and PulseMCP figures are stale and inconsistent across sources.
- Total number of HF Spaces tagged mcp-server could not be read from the API.
- GPT Store status in 2026, LangChain/LlamaIndex music tool integrations, and DAW plugin market sizes (VST3/AU/CLAP, Max for Live, ReaScript/ReaPack, MuseScore plugins) were not researched; no sourced data.
- The 60,000 "nodes" (Comfy Org) versus 5,991 registry "node packs" are different units; the mapping between them is my reading, not stated by a source.

## 4. Practical requirements and effort per packaging route; how audio/binary files move through MCP and agent tools

### Takeaway
For a Python library the cheapest routes are a FastMCP/official-SDK stdio server published to PyPI and a Claude Code plugin that bundles a skill plus that server; Gradio's `mcp_server=True` is the cheapest hosted route. The hard part is file handling: MCP has no robust standard for passing large binary files, so local-path arguments (stdio) or URLs (remote) are the workable patterns and base64 through the model is unreliable.

### Cited Findings
- A Claude Code plugin is a directory with an optional manifest at `.claude-plugin/plugin.json` plus components: `skills/<name>/SKILL.md`, `agents/*.md`, `hooks/hooks.json`, and `.mcp.json` for bundled MCP servers. Skills are namespaced as `/plugin-name:skill`. — [Claude Code plugin docs](https://code.claude.com/docs/en/plugins)
- Distribution is via a marketplace, which is just a repo containing `.claude-plugin/marketplace.json`; users add it once and install by name. Plugins can be loaded from a folder with `--plugin-dir` during development, and can be submitted to Anthropic's directory. — [Claude Code plugin docs](https://code.claude.com/docs/en/plugins)
- Cost of an enabled plugin: each skill's name and description sit in context every turn; full skill text loads only on use; bundled MCP servers run as processes in every session. The official marketplace shows a "Context cost" estimate per plugin. — [Claude Code plugin docs](https://code.claude.com/docs/en/plugins)
- Python is a minority but established packaging route in the registry: 3,684 PyPI-packaged servers versus 8,673 npm; `mcpb` (Claude Desktop bundle) accounts for 1,158. — [devtoolhub analysis](https://devtoolhub.com/mcp-registry-by-the-numbers/)
- Gradio: `mcp_server=True` (or env `GRADIO_MCP_SERVER`) exposes functions with type hints and docstrings as tools at `/gradio_api/mcp/` over streamable HTTP; `@gr.mcp.resource` and `@gr.mcp.prompt()` add resources and prompts. — [Gradio guide](https://www.gradio.app/guides/building-mcp-server-with-gradio)
- Gradio file handling: outputs are converted automatically with temp-file storage; file inputs must by default be full http(s) URLs; a companion stdio "file upload" MCP server uploads local files to the remote app and returns a URL. Some clients lack streamable HTTP and need `npx mcp-remote`; progress notifications add ~500 ms. — [Gradio guide](https://www.gradio.app/guides/building-mcp-server-with-gradio)
- MCP resources carry binary content (audio included) as base64 in a `blob` field. — [MCP resources concept doc mirror](https://modelcontextprotocol.info/docs/concepts/resources/)
- In MCP Apps, the UI iframe fetches binary resources through the host (`readServerResource`), decodes base64 itself and builds a Blob/object URL for a media element; the iframe never contacts the server directly. — [MCP Apps patterns](https://apps.extensions.modelcontextprotocol.io/api/documents/patterns.html), [sunpeak docs](https://sunpeak.ai/docs/mcp-apps/app/requests/read-server-resource)
- Servers can detect MCP Apps support during the handshake (extension id `io.modelcontextprotocol/ui`) and fall back to text-only output. — [sunpeak capability detection](https://sunpeak.ai/docs/mcp-apps/server/capability-detection)
- modelcontextprotocol/ext-apps (spec + SDK for MCP Apps): 2,946 stars; MCP-UI: 5,210 stars; the ext-apps repo contains a "Sheet Music Server" example that mcp-music-studio forked. — [ext-apps](https://github.com/modelcontextprotocol/ext-apps), [mcp-ui](https://github.com/MCP-UI-Org/mcp-ui), [mcp-music-studio](https://github.com/linxule/mcp-music-studio)
- Pain point, file upload: a developer survey of seven services found none supporting file upload "in the standard MCP way"; SEP-1306 (binary elicitation with upload URL) and SEP-2356 (declaring expected files on tools) are proposals that the author says are not in the 2026-07-28 release candidate. — [DEV Community](https://dev.to/kenimo49/7-services-0-upload-solutions-why-mcp-file-transfer-fails-2f2o)
- Pain point, base64 through the model: a Drive MCP `create_file` call silently truncated a 12 KB file around 10K base64 characters while reporting success (April 2026 issue); model-reproduced base64 can be corrupted and still pass validation. — [issue mirror](https://claudeissues.com/issue/50358-bug-drive-mcp-create-file-silently-truncates-binary-uploads-around-10k-base64-ch), [jztan blog](https://blog.jztan.com/mcp-file-upload-base64-corruption/)
- Common workaround for remote servers is presigned upload URLs. — [FutureSearch](https://futuresearch.ai/blog/mcp-large-dataset-upload)
- Existing music servers illustrate the options: mcp-music-studio returns a browser link in terminal clients and an inline player in MCP Apps hosts, and offers WAV/MIDI downloads plus 30-day share links; mcp-score writes files to disk and shells out to MuseScore for PDF/MP3/WAV. — [mcp-music-studio](https://github.com/linxule/mcp-music-studio), [mcp-score](https://glama.ai/mcp/servers/tskovlund/mcp-score)
- ComfyUI custom nodes are distributed through the Comfy Registry, which powers one-click install in ComfyUI-Manager. — [ComfyUI wiki](https://comfyui-wiki.com/en/directory/comfyui-registry), [Comfy blog](https://blog.comfy.org/p/comfyui-manager-joins-comfy-org?r=5b47sr)

### Inferences
- Effort ranking for SongChain (my estimate, not sourced): (1) Agent Skill + CLI: lowest, since SongChain is already a pip-installable library and skills run unchanged across Claude Code/Codex/Cursor/Gemini CLI; (2) stdio MCP server on PyPI via FastMCP with file-path in/out: low; (3) Claude Code plugin wrapping 1 and 2 with a marketplace.json: low incremental; (4) Gradio Space with `mcp_server=True`: low to medium, but heavy models need GPU hosting; (5) MCP Apps UI for sheet music/audio player: medium, front-end work with an MIT example to start from; (6) ComfyUI nodes: medium, a different data model (AUDIO tensors, node graph); (7) ChatGPT app: medium to high, needs a hosted remote MCP server, auth and review; (8) VST3/AU/CLAP: high, not a natural fit for a Python library.
- Local stdio with file paths sidesteps the binary-transfer problem entirely and suits heavy local models; it is the pattern used by mcp-score and the DAW servers. Remote hosting forces a URL/upload design.
- Because skill metadata is cheap in context and MCP tool lists are not, a small tool surface (convert, analyse, render, transcribe, compose) is preferable to the 150-200 tool designs seen in DAW servers.

### Gaps
- Did not fetch the current MCP specification to confirm tool-result content types (I recall an audio content type exists alongside text/image, which would contradict the DEV post's "text, base64 images, embedded resources" list; unverified this session).
- Client-side size limits for tool results and resources (Claude Desktop, ChatGPT, Cursor) were not found.
- OpenAI Apps SDK technical requirements and review process were not fetched; the statement that it requires a remote MCP server is from prior knowledge, unverified here.
- ComfyUI node API details (V3 schema, AUDIO type) and Comfy Registry publishing steps were not fetched.
- No sourced effort figures (hours/days) exist for any route.

## 5. Which music MCP/agent projects went viral or launched well, and which failed?

### Takeaway
The only clearly breakout music MCP project is ahujasid/ableton-mcp, driven by a short "two prompts to a synthwave track" demo video in March 2025 from an author who already had a viral Blender MCP; live in-chat playback (Strudel, ABC) is the other pattern with traction. Most launches of MIDI-file or theory servers got single-digit Hacker News points, and several early leaders are now stale or archived.

### Cited Findings
- Siddharth Ahuja posted the AbletonMCP demo on X on 20 Mar 2025 showing a synthwave track built from two prompts (instrument choice, melodies, reverb/distortion). — [mcp.directory guide](https://mcp.directory/blog/ableton-mcp-complete-guide-2026)
- Hacker News traction for Ableton MCP: "AbletonMCP" 57 points (31 Mar 2025); "Experiments with Ableton-MCP" 102 points (30 Dec 2025); "Show HN: Ableton Live MCP" 123 points, 79 comments (3 May 2026). — [HN 43532813](https://news.ycombinator.com/item?id=43532813), [HN 46428922](https://news.ycombinator.com/item?id=46428922), [HN 47999656](https://news.ycombinator.com/item?id=47999656)
- ableton-mcp star growth across crawls: 2.1k (Playbooks, early), 2,390 (SourcePulse), ~2,900 (ChatForest, May 2026), 3,177 (GitHub API, 13 Oct 2026). — [Playbooks](https://playbooks.com/mcp/ahujasid-ableton-live), [SourcePulse](https://www.sourcepulse.org/projects/1929175), [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/), [GitHub](https://github.com/ahujasid/ableton-mcp)
- Low-traction launches on HN: Sonic Pi MCP 5 points; "MCP server for vibe composing music" 5 points; hardware-synth sound-design MCP 11 points; "AI can now control Reaper DAW" 2 points; "AI Agents can generate music first Music MCP dropped" 2 points; Spotify MCP Show HN 2 points; "AI Jam Sessions" 1 point. — [Sonic Pi](https://news.ycombinator.com/item?id=43454003), [vibe composing](https://news.ycombinator.com/item?id=45161508), [hardware synth](https://news.ycombinator.com/item?id=43469735), [Reaper](https://news.ycombinator.com/item?id=48945413), [music MCP](https://news.ycombinator.com/item?id=45954082)
- Second-tier successes are tools with immediate audible/visible output: live-coding-music-mcp (Strudel) 244 stars; producer-pal 328 stars; mcp-music-studio 74 stars in seven months with an inline player. — [live-coding-music-mcp](https://github.com/williamzujkowski/live-coding-music-mcp), [producer-pal](https://github.com/adamjmurray/producer-pal), [mcp-music-studio](https://github.com/linxule/mcp-music-studio)
- Stale or abandoned: Simon-Kansara/ableton-live-mcp-server (394 stars, no push since Mar 2025); WeModulate/bitwig-mcp-server (73 stars, no push since Apr 2025); JordanSucher/musescore-mcp (no push since Apr 2025); sandst1/mcp-server-midi (Apr 2025); hugohow/mcp-music-analysis (Aug 2025); varunneal/spotify-mcp marked inactive March 2026. — [Simon-Kansara](https://github.com/Simon-Kansara/ableton-live-mcp-server), [WeModulate](https://github.com/WeModulate/bitwig-mcp-server), [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/)
- Vendor reversal: ElevenLabs archived its 1.5k-star open-source MCP server in August 2026 in favour of a hosted endpoint, and now also ships a skills repo. — [ChatForest](https://chatforest.com/reviews/music-audio-production-mcp-servers/), [elevenlabs/skills](https://github.com/elevenlabs/skills)
- Sonic Field's assessment (Apr 2026): community audio MCP projects are "often early, partial, or marked as work in progress" and not yet stable studio infrastructure; local file and session access raises trust and privacy concerns. — [Sonic Field](https://sonicfield.org/ai-agents-enter-the-studio-the-mcp-turn-in-audio)
- A Product Hunt listing "World's first AI music MCP" exists (text-to-music via one tool); no vote count was retrievable. — [Product Hunt](https://www.producthunt.com/products/world-s-first-ai-music-mcp-3)

### Inferences
- What worked: a 30-60 second demo with audible results in a tool people already own (Ableton), posted by someone with an existing audience; a single-command install; a famous host application in the name. What did not: headless "generates a .mid file" servers with no in-chat payoff.
- Churn is high: projects created in the March-May 2025 MCP wave are frequently unmaintained 18 months later, so an actively maintained, tested library has a durability advantage.
- Vendors moving from open-source local servers to hosted endpoints plus skills (ElevenLabs) suggests the packaging centre of gravity is shifting toward "remote MCP + skills".

### Gaps
- No view/like counts for the original X demo were found, so "viral" is supported only by stars and HN points.
- Which project the 123-point May 2026 "Show HN: Ableton Live MCP" refers to was not checked.
- No Product Hunt vote data for any music MCP tool; Reddit and X sentiment were not searched directly.
- No documented post-mortems from abandoned projects; reasons for abandonment are inferred from inactivity.

## 6. Current sentiment and best practice on MCP vs Skills vs CLI tools (2026)

### Takeaway
The 2026 consensus is "layers, not rivals": Skills carry procedure and know-how, CLIs are the cheapest execution path for local tools when the agent has a shell, and MCP is for remote, authenticated or structured integrations and for chat clients without a shell. Evidence that one is categorically better is weak.

### Cited Findings
- Framing repeated across sources: "Skill = know-how. MCP = protocol. CLI = executable interface"; Skills are the guidance layer and MCP the execution layer; Skills replaced MCP mainly where MCP had been over-engineered. — [aident.ai](https://aident.ai/blog/agent-skills-vs-mcp-vs-cli), [Maxim](https://www.getmaxim.ai/blog/the-skills-vs-mcp-debate-understanding-two-layers-of-the-same-stack/)
- One analysis states Claude Code and Cowork use both CLI and MCP as transports behind Skills as the higher-level abstraction. — [manveerc Substack](https://manveerc.substack.com/p/mcp-vs-cli-ai-agents)
- Token-cost argument for CLI + Skill: GitHub's MCP server reportedly consumed ~50,000 context tokens for tool descriptions versus ~200 for a SKILL.md doing the same job (one author's framing, not a controlled result). — [heyuan110 blog](https://www.heyuan110.com/posts/ai/2026-07-04-cli-skills-vs-mcp/)
- Arize's eval on GitHub tasks found near-identical accuracy across approaches (scores 0.826 to 0.845 for skill variants, MCP and baseline) and concluded "pick a side" was the wrong question. — [Arize](https://arize.com/blog/mcp-vs-cli-skills/)
- A Vercel eval is cited in which an 8 KB docs index in AGENTS.md hit a 100% pass rate while skills peaked at 79%, i.e. skills are not automatically best. — cited in [themenonlab](https://themenonlab.blog/blog/skills-vs-mcp-token-efficiency-ai-agents)
- Claude Code mitigates MCP context cost with tool search, and loads full skill text only when used. — [Claude Code plugin docs](https://code.claude.com/docs/en/plugins)
- MCP usage kept growing through the "is MCP dead" debate: SDK downloads rose from 22M to 97M per month between April 2025 and March 2026. — [Angie Jones slides](https://hosted-files.sched.co/mcpbengaluru26/c3/Angie%20Jones.pdf)
- Practice in the music niche already mirrors this: mcp-score ships a skill for Claude Code and a tool for other clients; ableton-skills is a skills pack layered on any Ableton MCP server; ElevenLabs maintains skills alongside its hosted MCP. — [mcp-score](https://glama.ai/mcp/servers/tskovlund/mcp-score), [ableton-skills](https://github.com/glincker/ableton-skills), [elevenlabs/skills](https://github.com/elevenlabs/skills)

### Inferences
- For a pip-installable Python library the best-practice shape is one core with three thin faces: a CLI (`songchain ...`), a SKILL.md that teaches agents to use the CLI/Python API, and a small MCP server for clients with no shell (Claude Desktop, claude.ai, ChatGPT), all bundled in one Claude Code plugin.
- Coding agents (Claude Code, Codex, Cursor, Gemini CLI) are reachable with skill + CLI alone; consumer chat surfaces require MCP, and inline audio/score previews require MCP Apps.

### Gaps
- Most sources on this debate are vendor-adjacent or single-author blogs; the only quantitative evals found (Arize, Vercel) are on coding/GitHub tasks, not media workflows.
- Figures such as "10-32x cost efficiency" and "28% MCP failure rate" appear in blogs without methodology and were not used.
- No primary-source confirmation from Google or OpenAI of SKILL.md support in Gemini CLI or Codex was retrieved.
