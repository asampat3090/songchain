# Existing Tool Coverage: Agent Frameworks, Node Tools, Model Hubs and Hosted Music APIs (as of 2026-10-13)

Method note: GitHub star counts / last-push dates were pulled from the GitHub REST API on 2026-10-13; PyPI figures from pypistats.org and pypi.org JSON on the same day. Web search results were summaries of mostly third-party pages; anything not confirmed on a primary page is flagged "unverified" or "third-party".

## 1. Do general agent frameworks have first-class audio/music generation or MIDI tooling, or only generic tool-calling?

### Takeaway
Only generic tool-calling. The only audio integrations found in LangChain / LlamaIndex are ElevenLabs text-to-speech tools; smolagents can wrap any Gradio Space or MCP server as a tool and has an `audio` I/O type, but ships nothing music- or MIDI-specific. None validates modality compatibility between steps or does temporal composition.

### Cited Findings
- LangChain's official docs list an `ElevenLabsText2SpeechTool` (TTS: generate, save to temp file, or stream). No official music-generation or MIDI tool was found. — [LangChain docs](https://docs.langchain.com/oss/python/integrations/tools/eleven_labs_tts)
- LlamaIndex has a community package `llama-index-tools-elevenlabs` exposing `text_to_speech` and `get_voices` only. — [PyPI](https://pypi.org/project/llama-index-tools-elevenlabs)
- Third-party route: Composio wires the ElevenLabs MCP server into LangChain agents (wrapper layer, not native). — [Composio](https://composio.dev/toolkits/elevenlabs/framework/langchain)
- smolagents (docs v1.26.0): tool `inputs`/`output_type` may be `"string", "boolean", "integer", "number", "image", "audio", "array", "object", "any", "null"` — i.e. `audio` is a recognized tool type, but there is no MIDI type and no check that tool A's output type matches tool B's input. — [smolagents tools tutorial](https://huggingface.co/docs/smolagents/en/tutorials/tools)
- smolagents `Tool.from_space()` turns any Gradio Space into a tool via `gradio-client`; `Tool.from_langchain()`, `MCPClient` and `ToolCollection.from_mcp()/from_hub()` import LangChain tools, MCP servers and Hub collections. The documented examples are image generation (FLUX) and web search; no music example. — [smolagents tools tutorial](https://huggingface.co/docs/smolagents/en/tutorials/tools)
- Adoption (GitHub API, 2026-10-13): langchain 147,751 stars; crewAI 59,642; llama_index 52,475; langgraph 43,195; openai-agents-python 30,008; smolagents 29,816; claude-agent-sdk-python 8,262. All pushed within the prior week. — [langchain](https://github.com/langchain-ai/langchain), [crewAI](https://github.com/crewAIInc/crewAI), [llama_index](https://github.com/run-llama/llama_index), [langgraph](https://github.com/langchain-ai/langgraph), [openai-agents-python](https://github.com/openai/openai-agents-python), [smolagents](https://github.com/huggingface/smolagents), [claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python)
- smolagents PyPI downloads: 425,605 last month. — [pypistats](https://pypistats.org/packages/smolagents)
- ElevenLabs states Music integration with its own Agents Platform is "coming soon" (i.e. not shipped at time of fetch). — [ElevenLabs music docs](https://elevenlabs.io/docs/overview/capabilities/music)
- Research-side agent systems are symbolic/LLM-prompt based, not libraries for chaining audio models: ComposerX (2024; GPT-4 multi-agent: leader, melody, harmony, instrument, reviewer, arrangement agents) — [arXiv 2404.18081](https://arxiv.org/abs/2404.18081v2); CoComposer (Aug 2025; five agents) — [arXiv 2509.00132](https://arxiv.org/abs/2509.00132v1); "Libretto: Giving LLM Agents a Sense of Musical Structure" (2026, arXiv 2606.22708; only the related-work excerpt was seen) — [HF papers](https://huggingface.co/papers/2606.22708.md)

### Inferences
- An agent in any of these frameworks reaches music models through (a) a hand-written function tool, (b) a Gradio Space, or (c) an MCP server. The "glue" SongChain offers (uniform adapters) is replaceable by these generic mechanisms; what they do not supply is typed audio/MIDI objects, representation conversion, or stitching.
- smolagents' `audio` type plus `Tool.from_space` is the closest generic equivalent to a SongChain adapter, for any Space-hosted model, with zero music-specific code.

### Gaps
- Did not verify Claude Agent SDK, OpenAI Agents SDK, CrewAI or LangGraph docs page-by-page for audio tools; the conclusion "generic tool-calling only" for those four rests on absence of search hits, not a positive check of their tool catalogs.
- Did not verify whether OpenAI's or Google's agent stacks expose a hosted music tool natively (e.g. Lyria as a built-in Gemini tool).
- "MusicAgent" (Microsoft muzic) status could not be checked — GitHub API rate limit hit; no search hits.

## 2. What do hosted music generation APIs offer today (official API? stems/MIDI? commercial terms)?

### Takeaway
Official self-serve APIs exist for Google Lyria (Gemini API), ElevenLabs Music, Stability Stable Audio and Mureka; Suno and Udio still have none (Suno: invite-only intake form since July 2026; Udio: licensed walled garden). All of these return finished audio (some with stems); none of the official generation APIs confirmed here returns MIDI, and none exposes intermediate ML representations.

### Cited Findings
**Suno**
- No official self-serve public API and no published API docs as of Oct 2026; Suno's CPO announced on 2026-07-01 that it is "exploring" a developer API via an intake form, with no timeline or pricing. Third-party wrappers are unofficial and carry ToS/licensing risk. (Third-party sources; one claims partner beta access, unconfirmed.) — [aimusicpreneur](https://www.aimusicpreneur.com/ai-tools-news/suno-developer-api/), [sonilo](https://sonilo.com/blog/guides/official-suno-api-saas-builders-2026)
- Suno Studio 2.0 launched 2026-08-13 with MIDI, stem separation, effects, automation, and a beta chat bar; Premier tier only. A 2026-09-17 update reportedly improved MIDI transcription and added stem generation from MIDI input. One review calls the MIDI export quality "rough". (Secondary sources.) — [layer3labs](https://www.layer3labs.io/guides/suno-studio-explained), [songscription](https://www.songscription.ai/blog/suno-vs-udio)
- From 2026-09-03: download caps of 20/month (Pro), 60/month (Premier), 7 lifetime (free); commercial rights attach only to songs downloaded during an active paid subscription; Studio multitrack/stem export (32-bit/48 kHz) for Premier reported as outside the caps. — [Music Business Worldwide](https://musicbusinessworldwide.com/5-things-to-know-about-sunos-bmg-licensing-deal-download-caps-watermarks-and-more)
- Legal: settled with Warner (Nov 2025), BMG licensing deal (Aug 2026); UMG and Sony litigation ongoing; a Munich court ruled against Suno in the GEMA case on 2026-07-31 (single secondary source for the last item). — [Music Business Worldwide](https://musicbusinessworldwide.com/5-things-to-know-about-sunos-bmg-licensing-deal-download-caps-watermarks-and-more), [frankx.ai](https://frankx.ai/blog/suno-vs-udio-2026)

**Udio**
- Settled with UMG (Oct 2025) and agreed to relaunch in 2026 as a licensed "walled garden"; downloads were disabled immediately after the deal (briefly reopened for 48 h). — [Digital Music News](https://www.digitalmusicnews.com/2025/10/29/umg-udio-deal-everything-we-know/)
- A mid-2026 explainer says the relaunched platform is rolling out in stages and tracks cannot be exported as MP3/WAV/stems or uploaded elsewhere (single blog source). No API was found in any result. — [sonilo](https://sonilo.com/blog/comparisons/udio-v4-warner-music-licensing-explained)

**Google Lyria (Gemini API)**
- Models: `lyria-3-clip-preview` (always a 30 s MP3 clip) and `lyria-3.5` (full songs "a couple of minutes", MP3 or WAV). 44.1 kHz stereo; text prompts or up to 10 images; vocals, timed lyrics, custom lyrics with `[Verse]`/`[Chorus]` tags; timestamps to control structure. — [Gemini API music generation docs](https://ai.google.dev/gemini-api/docs/music-generation)
- Limits: single-turn only (no iterative editing of a generated clip); artist-voice / copyrighted-lyric prompts blocked; all output carries a SynthID watermark. Stems and MIDI are not mentioned. — [Gemini API music generation docs](https://ai.google.dev/gemini-api/docs/music-generation)
- Lyria RealTime: model `models/lyria-realtime-exp` (labelled experimental); bidirectional WebSocket; weighted text prompts blendable mid-stream; controls for guidance (0–6), BPM (60–200), density, brightness, scale, `mute_bass`, `mute_drums`, `only_bass_and_drums`, temperature/top_k/seed; output raw 16-bit PCM 48 kHz stereo; instrumental only; watermarked. — [Lyria RealTime docs](https://ai.google.dev/gemini-api/docs/realtime-music-generation)
- Pricing (third-party aggregator, read 2026-09-11, not confirmed on Google's page): $0.04 per 30 s clip (Lyria 3 Clip Preview), $0.08 per song (Lyria 3 Pro Preview / Lyria 3.5). — [benchlm.ai](https://benchlm.ai/md/media-pricing/lyria.md)
- Riffusion rebranded to Producer.ai (July 2025) and was acquired by Google (announced 2026-02-24); the product reportedly now runs on Lyria 3 + Gemini. No public Producer API found. — [Sky9 Capital](https://www.sky9capital.com/news/sky9-capital-portfolio-company-producerai-acquired-by-google/), [fast.io review](https://fast.io/resources/producer-ai-review-2026/)

**ElevenLabs Music**
- Models Music v1, v2, v2.5 (`model_id="music_v2_5"`); 3 s to 5 min per track; composition plans; inpainting (regenerate one section); Audio Reference (~30 s reference track); Music Finetunes (custom model in ~5–10 min); MP3 (44.1 kHz) and WAV; multilingual vocals. API available to paid subscribers. No MIDI output mentioned. — [ElevenLabs music docs](https://elevenlabs.io/docs/overview/capabilities/music)
- Marketing page lists streaming, stems, timestamps and editing for the self-serve API, cap "up to 6,600 min/month" (a third-party article says 4,800); Enterprise adds all-media rights (film/TV/games). — [ElevenLabs Music API page](https://elevenlabs.io/hi/eleven-music-api)
- Licensing: "cleared for nearly all commercial uses", trained on licensed music; rights vary by plan. — [ElevenLabs music docs](https://elevenlabs.io/docs/overview/capabilities/music)

**Stability AI Stable Audio**
- Stable Audio 2.5 API: up to 3 min, 44.1 kHz stereo; text-to-audio, audio-to-audio, audio inpainting. Reported price $0.20 per generation (20 credits at $0.01) on Stability's platform; resellers list $0.20–$0.68. All price sources are third-party. — [apis.io](https://apis.io/providers/stability-audio/), [eachlabs](https://www.eachlabs.ai/stability/stable-audio/stable-audio-2-5-text-to-audio), [empiriolabs](https://empiriolabs.ai/models/stable-audio-2-5)
- Stable Audio Open (open weights): Stability's page states the Stability AI Community License — non-commercial use, and commercial use for those under $1M annual revenue; older press described a non-commercial research license. — [Stability AI](https://stability.ai/news/stable-audio-open-research-paper); contradicted by [VentureBeat (2024)](https://venturebeat.com/ai/stability-ai-debuts-new-stable-audio-open-for-sound-design)
- `stable-audio-tools`: 3,882 stars, MIT, last push 2026-10-09. — [GitHub](https://github.com/Stability-AI/stable-audio-tools)

**Mureka**
- Has a developer API on prepaid balance: returns two full songs per request; custom lyrics, instrumental, reference song/melody, extend, remix, region editing, "stem song", vocal cloning, music transcription endpoints. Model names conflict across sources (mureka-9 / O2 vs V6–V8). All third-party; a consumer review also lists MIDI export, not confirmed for the API. — [dev.to / useapi](https://dev.to/useapi/how-to-generate-ai-music-with-the-mureka-api-suno-udio-alternative-32aj), [apiframe guide](https://apiframe.ai/guides/mureka-api-guide), [musci.io review](https://musci.io/de/blog/mureka-review)

**Open-weights entrants (self-host rather than API)**
- ACE-Step 1.5: 13,485 stars, MIT, last push 2026-10-11; LM planner + diffusion transformer; runs in <4 GB VRAM; LoRA training from a few songs (~12 GB VRAM); cover, repaint, vocal-to-BGM; model table also lists "Extract" and "Lego" tasks for base/SFT variants. — [GitHub](https://github.com/ACE-Step/ACE-Step-1.5), [HF model card](https://huggingface.co/ACE-Step/Ace-Step1.5/blob/refs%2Fpr%2F1/README.md)
- ACE-Step (v1): 4,923 stars, Apache-2.0, last push 2026-02-15. — [GitHub](https://github.com/ace-step/ACE-Step)
- YuE: 11,867 stars, Apache-2.0, last push 2026-10-06. — [GitHub](https://github.com/multimodal-art-projection/YuE)
- DiffRhythm: 2,347 stars, Apache-2.0, last push 2025-11-27. — [GitHub](https://github.com/ASLP-lab/DiffRhythm)
- Meta MusicGen/AudioCraft: no hosted first-party API; code MIT, weights CC-BY-NC 4.0 (non-commercial). — [GitHub](https://github.com/facebookresearch/audiocraft)

### Inferences
- The two models SongChain adapts for generation (MusicGen, AudioGen) are 2023-era, non-commercial-weight models; the quality frontier has moved to hosted (Lyria 3.5, Eleven Music v2.5, Suno) and to permissively licensed open models (ACE-Step 1.5 MIT, YuE Apache-2.0) that SongChain does not wrap.
- Hosted APIs increasingly do full-song structure, section editing/inpainting and extension server-side, which overlaps the use case of SongChain's concat/overlay/loop for "building a full track from segments" when the goal is simply a finished song.
- No hosted API surveyed returns MIDI from its official generation endpoint; symbolic output remains a gap in the hosted world (Suno's MIDI is UI/Studio-only; Mureka's is unconfirmed).
- Provider fragmentation (different auth, length limits, output formats, license terms, watermarking) is itself an argument for a thin uniform adapter layer, but that niche is also served by aggregators (fal/Replicate-style resellers appear throughout the pricing sources).

### Gaps
- Official pricing pages for Lyria, Stability and ElevenLabs Music were not fetched directly; all dollar figures are third-party. Lyria RealTime pricing not found.
- ElevenLabs stems: listed on the marketing page but not on the capabilities doc page; per-stem pricing unknown.
- Could not confirm whether Udio has any partner/enterprise API; could not confirm Suno partner beta.
- ACE-Step "Extract"/"Lego" task semantics (possibly stem extraction / track layering) not confirmed. MiniMax Music, Tencent SongGeneration, HeartMuLa and other entrants not researched.
- User counts (Suno/Udio MAU) not collected.

## 3. What does ComfyUI offer for audio/music, and how large is the user base?

### Takeaway
ComfyUI now treats audio as a first-class modality with native music-model support (its README lists ACE-Step 1.5, Stable Audio, MiniMax Music and YuE families) and has by far the largest user base of any pipelining tool here (137k GitHub stars). It is the closest functional analog to "chain music models", but as a visual graph, not a typed Python library.

### Cited Findings
- ComfyUI repo: 137.3k stars, 16.3k forks. README "Audio generation" section lists ACE-Step 1.5, Stable Audio 3, MiniMax Music 3 and Yue 2; "Audio and video generation" lists MiniMax H3 and LTX-AV. (Model version names as reported by the page fetch; not independently cross-checked.) — [GitHub Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)
- Official docs: ACE-Step 1.5 is "natively supported in ComfyUI" (LM planner + DiT both run inside ComfyUI); cover and repaint are model capabilities "not yet supported in ComfyUI" at time of the doc. — [docs.comfy.org](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5)
- Third-party guide: text-to-music uses native 1.5 workflows; older ACE-Step v1 (3.5B) workflows remain the fallback for music-to-music, repainting and segment editing; workflows are tied to node versions. — [techtactician](https://techtactician.com/local-ai-generated-music-comfyui-ace-step-setup-tutorial/)
- Native ACE-Step nodes exist in core (e.g. `TextEncodeAceStepAudio1.5`). — [RunComfy node reference](https://www.runcomfy.com/comfyui-nodes/ComfyUI/text-encode-ace-step-audio1-5)
- Stable Audio in ComfyUI: `EmptyLatentAudio` node, DiT generator, T5 text encoder, 44.1 kHz (from a docs mirror; unverified against official docs). — [mintlify mirror](https://www.mintlify.com/Comfy-Org/ComfyUI/models/audio-models)
- Comfy's own blog framed ACE-Step as a "Stable Diffusion moment of audio". — [blog.comfy.org](https://blog.comfy.org/p/stable-diffusion-moment-of-audio)

### Inferences
- For users who want to wire generation -> edit -> mix visually, ComfyUI already covers the pipelining idea with current SOTA open models and a vastly larger community; SongChain competes there only on being scriptable/importable and lightweight.
- ComfyUI's graph is latent/audio-tensor oriented; no evidence was found of native MIDI/symbolic nodes or audio->MIDI transcription in core, so cross-modal (MIDI <-> audio) typed chains remain a differentiator — but this is an absence-of-evidence inference.

### Gaps
- Custom node packs (audio separation, audio scheduling, MMAudio, community ACE-Step nodes, any MIDI nodes) could not be inventoried: GitHub API rate limit was hit before those repos were queried.
- No install/active-user figure beyond GitHub stars was found.
- Whether ComfyUI core has MIDI nodes was not positively checked.

## 4. What do Hugging Face pipelines, Diffusers audio pipelines and Spaces cover for chaining music models?

### Takeaway
They cover single-model inference well (one-line `text-to-audio` pipeline for MusicGen; Diffusers pipelines for latent audio models) and Spaces-as-tools for agents, but provide no chaining, modality validation, or audio/MIDI composition; chaining is manual Python.

### Cited Findings
- `transformers` audio pipelines: `audio-classification`, `automatic-speech-recognition`, `text-to-audio`/`text-to-speech` (`TextToAudioPipeline`), `zero-shot-audio-classification`. `TextToAudioPipeline` works with any `AutoModelForTextToWaveform`/`AutoModelForTextToSpectrogram`; docs examples use `suno/bark-small` and `facebook/musicgen-small`, returning `{"audio", "sampling_rate"}`. The page describes no pipeline chaining and no audio-to-MIDI pipeline task. — [transformers pipelines docs](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- Diffusers: the original AudioLDM pipeline is marked deprecated ("we won't test the pipeline anymore and won't accept any changes"); AudioLDM 2 docs on main show no deprecation banner in the retrieved snippet. — [Diffusers AudioLDM docs](https://huggingface.co/docs/diffusers/main/en/api/pipelines/audioldm), [AudioLDM 2 docs](https://huggingface.co/docs/diffusers/main/api/pipelines/audioldm2.md)
- Spaces: any Gradio Space can be imported as an agent tool with `Tool.from_space()` (uses `gradio-client`). — [smolagents tools tutorial](https://huggingface.co/docs/smolagents/en/tutorials/tools)
- Downloads: diffusers 4,970,946 last month; torchaudio 5,475,808; librosa 8,560,686. — [pypistats diffusers](https://pypistats.org/packages/diffusers), [torchaudio](https://pypistats.org/packages/torchaudio), [librosa](https://pypistats.org/packages/librosa)

### Inferences
- `pipeline("text-to-audio", model="facebook/musicgen-small")` makes SongChain's MusicGen adapter a convenience rather than a necessity, and it avoids the audiocraft dependency entirely (see Q6).
- HF's ecosystem leaves the same gap as agent frameworks: no shared audio/MIDI clip object and no stitching utilities.

### Gaps
- Current status of `StableAudioPipeline` and `MusicLDMPipeline` in Diffusers (2026) not confirmed; no 2026-dated source retrieved.
- The second half of the transformers pipelines page (chars 100k–198k) was not read.
- Pop2Piano's current status inside `transformers` (it has lived there as `Pop2PianoForConditionalGeneration`) was not verified for 2026; the original `sweetcocoa/pop2piano` repo could not be queried (rate limit).

## 5. Are there libraries that directly overlap with SongChain's "chain music models" idea, and are they maintained?

### Takeaway
No maintained library was found that combines typed cross-modal (text/MIDI/audio) model chaining with temporal composition; the overlap is piecewise — each SongChain layer has a much more widely used specialist (pedalboard, pretty_midi, symusic, MidiTok, librosa/torchaudio), while the historical "do everything" music-ML toolkit (Magenta) is archived.

### Cited Findings
- Magenta (classic): 19,791 stars, repo archived (last push 2026-01-06). — [GitHub](https://github.com/magenta/magenta)
- Magenta RealTime 2: 1,824 stars, Apache-2.0 code, last push 2026-10-02; open-weights real-time model (`mrt2_small` 230M, `mrt2_base` 2.4B), `magenta-rt` Python library (JAX/MLX), C++ engine for Apple Silicon, AUv3 plugin; text prompts and note control; real-time streaming needs Apple Silicon, offline inference on NVIDIA GPU; no chaining API described; v1 moved to `v1_legacy` branch. — [GitHub](https://github.com/magenta/magenta-realtime)
- pedalboard (Spotify; audio effects, VST3/AU hosting, audio I/O): 6,352 stars, GPL-3.0, v0.9.26 released 2026-10-07, 862,063 downloads last month. — [GitHub](https://github.com/spotify/pedalboard), [pypistats](https://pypistats.org/packages/pedalboard)
- pretty_midi: 1,045 stars, MIT, latest 0.2.11.post0 (2026-07-28), 1,198,464 downloads last month. — [GitHub](https://github.com/craffel/pretty-midi), [pypistats](https://pypistats.org/packages/pretty_midi)
- symusic (fast C++ MIDI/symbolic library): 189 stars, MIT, v0.6.0 (2026-04-08), 438,198 downloads last month. — [GitHub](https://github.com/Yikai-Liao/symusic), [pypistats](https://pypistats.org/packages/symusic)
- MidiTok (MIDI tokenizers for ML): 904 stars, MIT, v3.1.0 (2026-09-30), 9,227 downloads last month. — [GitHub](https://github.com/Natooz/MidiTok), [pypistats](https://pypistats.org/packages/miditok)
- MusPy: 525 stars, MIT; latest PyPI release 0.5.0 dated 2022-04-16 (repo pushed 2026-03-11). — [GitHub](https://github.com/salu133445/muspy), [PyPI](https://pypi.org/project/muspy/)
- music21: 2,599 stars, BSD-3, last push 2026-10-10. — [GitHub](https://github.com/cuthbertLab/music21)
- note-seq (Magenta note-sequence library): 20,633 downloads last month. — [pypistats](https://pypistats.org/packages/note-seq)
- audiocraft bundles its own model zoo (MusicGen, AudioGen, EnCodec, Multi Band Diffusion, MAGNeT, AudioSeal, MusicGen Style, JASCO) but is a model/training repo, not a cross-model chaining layer. — [GitHub](https://github.com/facebookresearch/audiocraft)
- SongChain itself: v0.2.0 on PyPI, uploaded 2026-06-10, requires Python >=3.9. — [PyPI](https://pypi.org/project/songchain/)
- Agent-style research projects (ComposerX, CoComposer) target LLM-driven symbolic composition, not reusable model-chaining libraries. — [arXiv 2404.18081](https://arxiv.org/abs/2404.18081v2), [arXiv 2509.00132](https://arxiv.org/abs/2509.00132v1)

### Inferences
- SongChain's individual pieces are redundant with dominant specialists: MIDI representations (pretty_midi/symusic/MidiTok/pypianoroll), audio representations (librosa/torchaudio/EnCodec), effects and mixing (pedalboard). SongChain already depends on several of these, so its value is the unifying wrapper, not the primitives.
- The non-redundant combination is: (1) construction-time modality validation across text/MIDI/audio steps, (2) one clip object exposing multiple ML representations, (3) crossfade concat / overlay / loop over model outputs. No surveyed library offers all three; ComfyUI offers (roughly) the first and third visually for audio only.
- Download scale gap is large: specialists see 0.4M–8.5M downloads/month; SongChain's pypistats entry returned no data, suggesting negligible usage so far.

### Gaps
- Microsoft muzic/MusicAgent, MusicGPT (gabotechs), WavJourney, ChatMusician, AudioLDM2 repo, librosa, torchaudio, diffusers GitHub stats could not be fetched (GitHub API rate limit); maintenance status of these is unverified.
- pypistats returned no data for songchain, muspy, music21, mido, pypianoroll, langchain, stable-audio-tools and magenta-rt (API error / throttling), so their download numbers are unknown, not zero.
- Magenta RealTime weights license not stated on the repo page.
- No search was done specifically for newer "LangChain for audio"-style projects on PyPI/GitHub beyond the named list; a direct competitor could exist undetected.

## 6. Is audiocraft still maintained and installable in 2026? State of Basic Pitch and Pop2Piano?

### Takeaway
audiocraft is not archived but is effectively frozen: last PyPI release June 2024, README still pins Python 3.9 / PyTorch 2.1.0, 371 open issues; Basic Pitch's last release is August 2024. Both of SongChain's flagship backends are stale dependencies with awkward installs on modern Python/torch.

### Cited Findings
- audiocraft GitHub: 23,696 stars, MIT code, not archived, last push 2026-03-03; 253 commits total; 371 open issues and 30 open PRs; README: "AudioCraft requires Python 3.9, PyTorch 2.1.0"; weights CC-BY-NC 4.0. — [GitHub](https://github.com/facebookresearch/audiocraft)
- audiocraft PyPI: latest version 1.3.0 uploaded 2024-06-03, `requires_python >=3.8.0`. — [PyPI](https://pypi.org/project/audiocraft/)
- audiocraft downloads: pypistats reported 9,327 last month but 10,997 last week — internally inconsistent, treat as order-of-magnitude (~10k) only. — [pypistats](https://pypistats.org/packages/audiocraft)
- Community workarounds seen: use Python 3.9–3.11, install the torch 2.1.0 pin first, then `pip install audiocraft --no-deps` and add runtime deps manually (skipping xformers); forum answers state audiocraft is not supported on Python 3.12 (older, undated-for-2026 sources). — [discuss.python.org](https://discuss.python.org/t/i-cant-fix-these-errors-can-anybody-help-me/45627), [HF Space postInstall](https://huggingface.co/spaces/yongyeol/imagetoaudio/blame/main/postInstall)
- MusicGen is usable without audiocraft through `transformers` `pipeline(task="text-to-audio", model="facebook/musicgen-small")`. — [transformers pipelines docs](https://huggingface.co/docs/transformers/main/en/main_classes/pipelines)
- Basic Pitch: 5,888 stars, Apache-2.0, last push 2025-11-13; latest PyPI release 0.4.0 dated 2024-08-16; 436,922 downloads last month. — [GitHub](https://github.com/spotify/basic-pitch), [PyPI](https://pypi.org/project/basic-pitch/), [pypistats](https://pypistats.org/packages/basic-pitch)

### Inferences
- audiocraft's hard torch 2.1.0 / Python 3.9 pin conflicts with 2026 environments (the same search surfaced torch 2.11 on Python 3.12 as a current stack), so SongChain's `generation` extra is likely fragile; routing MusicGen through `transformers` would remove that dependency.
- Basic Pitch remains heavily downloaded despite no release in two years — it is still the de facto lightweight audio-to-MIDI tool, so that adapter is not obsolete, just unmaintained upstream.
- Combined with Q2, SongChain's adapter set (MusicGen, AudioGen, Basic Pitch, Pop2Piano) reflects a 2023 model landscape; none of the 2025–2026 models or hosted APIs are covered.

### Gaps
- No 2026-dated primary report confirming audiocraft install success/failure on Python 3.12+/current torch was found; the "fragile" conclusion is inferred from the README pin and old forum threads.
- What the 2026-03-03 audiocraft push contained (maintenance vs. trivial) is unknown.
- Pop2Piano: neither the original repo nor its `transformers` implementation was verified for 2026 status (GitHub rate limit; no fetch of the transformers model doc).
- Basic Pitch compatibility with current TensorFlow/CoreML/ONNX and Python 3.12+ not checked.
