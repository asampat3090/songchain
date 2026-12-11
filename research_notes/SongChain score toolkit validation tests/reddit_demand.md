# Reddit demand for AI and automation on score and notation files (test 3, Reddit half)

**Method and coverage (read first).** Reddit blocks the search tool and direct fetches (WebSearch refuses reddit.com; reddit.com/old.reddit JSON returned 403). PullPush refused agent access, so I did not use it. I used the Arctic Shift archive API (arctic-shift.photon-reddit.com). Its full-text search timed out, so I downloaded **every post from 2024-01-01 to 2026-10-14** in 10 subreddits and filtered them locally: r/composer (15,344 posts), r/musictheory (25,600), r/Musescore (6,546), r/MusicEd (5,607), r/MusicTeachers (2,263), r/GuitarPro (1,113), r/Sibelius (851), r/Dorico (791), r/finale (69) and r/Orchestration (60). That is **58,244 posts**. r/arrangers returned 0. I then pulled the top comments for about 45 key threads.
- **Score caveat:** archive scores and comment counts are snapshots, often taken soon after posting, so they may understate final upvotes.
- **Not covered:** r/WeAreTheMusicMakers, r/classicalmusic, r/guitar, r/piano, r/LocalLLaMA, r/ClaudeAI, r/ChatGPT, r/singularity. They were too large to download in the time allowed and keyword search was down. See Gaps.
- **Link format:** every item links as https://www.reddit.com/r/{sub}/comments/{id}/. Format: score / comments / date.

## Q1. What do people ask for (transcription, arranging, transposing and parts, reharmonising, error checking, format conversion, exercises, LLMs with sheet music), and which threads are the strongest?

### Takeaway
People ask AI to do specific score-file jobs, but rarely and quietly. In 58k posts, about 20 distinct posts or comments ask an LLM or AI for a concrete notation-file job. Almost all score 0 to 5 with few comments. The only items with real upvotes are a custom GPT for Dorico help (22 and 17 points), a teacher's wish for one-click etudes (+28), and a non-AI MusicXML proofreading tool (81). The underlying jobs come up constantly without any mention of AI: keyword matches give about 780 transcription-to-score posts, 590 transposition, 330 arrange-for-ensemble, 210 format conversion and 180 error or range checking. Only 1 to 3% of them mention AI.

### Cited Findings
**Baseline volume of jobs (regex over 58,244 posts; noisy, treat as order of magnitude).** This is my own count from the archive dump, so it has no single URL. Example threads are linked below.
- transcribe audio to score/tab: ~779 posts (25 mention AI). transpose: ~588 (14). arrange or orchestrate for an ensemble: ~332 (2). format convert (Finale, .sib, MusicXML, GP, ABC): ~213 (12). error/range/parallels check: ~176 (6). OMR, PDF to editable: ~61 (5). exercise generation: ~33 (3). part extraction: ~28 (2). "batch/plugin/script/automate": ~886 (63).

**Demand: explicit asks for AI or LLMs on score files (2024-2026)**

| # | Job | User | Signal | Quote | Link |
|---|---|---|---|---|---|
| 1 | Learn notation software via an LLM (help, not editing) | composer/engraver | 22/3 and 17/19, Aug and Oct 2024 | Custom GPT trained on the Dorico manual: "This thing is SO unbelievably helpful." The author retired it in Aug 2025: "ChatGPT 5, especially in thinking mode, is now just as good." | [1f3bckm](https://www.reddit.com/r/Dorico/comments/1f3bckm/), [1g1e9h4](https://www.reddit.com/r/Dorico/comments/1g1e9h4/) |
| 2 | Generate exercises and etudes | educator | top comment +28 on a 43/14 post, Dec 2024 | "Still waiting for AI to be incorporated into some notation software so I can crank out common practice etudes for my students… at the touch of a button." A reply (+11) says an SATB generator "saved me a lot of prep time." | [1he2b2p](https://www.reddit.com/r/MusicEd/comments/1he2b2p/) |
| 3 | Have an LLM run actions inside Sibelius | arranger | 0/8, May 2026 | "giving claude over it's chat instructions that it executes inside Sibelius". Top reply: "no" (+13) | [1tfv8tl](https://www.reddit.com/r/Sibelius/comments/1tfv8tl/) |
| 4 | Dorico MCP for big band orchestration | arranger (Sibelius user) | 3/0, May 2026 | "could really help save some time when working on big band Orchestration… if it's something that i can really benefit from im eager to switch" | [1tfw2ym](https://www.reddit.com/r/Dorico/comments/1tfw2ym/) |
| 5 | Batch edit files (staff size 6 to 5 mm) using LLM-written plugin code | engraver | 0/0, May 2026 | "I need to convert several files in a folder… I consulted GEMINI, which returned several JavaScript codes, but none of them actually worked." | [1t7365i](https://www.reddit.com/r/Sibelius/comments/1t7365i/) |
| 6 | An "XML clipboard" to move MusicXML between an LLM and MuseScore | hobbyist composer | 0/1, Mar 2025 | "AI systems currently mostly deal with text. Musescore understands textual representations of the score (XML) but it's all under the hood." | [1jhzm5f](https://www.reddit.com/r/Musescore/comments/1jhzm5f/) |
| 7 | AI that works on MuseScore files to arrange | hobbyist | 0/0, Jan 2025 | "any AI that can work with musescore files to generate arrangements" | [1i2ux0p](https://www.reddit.com/r/Musescore/comments/1i2ux0p/) |
| 8 | Arrange for small student groups | educator | 0/6, May 2026 | Top reply: "Do it yourself and don't use AI. AI is shit at music." (+12) | [1t0f1f3](https://www.reddit.com/r/MusicEd/comments/1t0f1f3/) |
| 9 | Check playability of string double stops | hobbyist | 0/33, May 2024 | "I've tried asking Claude and Chat-GPT". Reply (+20): "chat gpt does not understand double stops." | [1cyilft](https://www.reddit.com/r/composer/comments/1cyilft/) |
| 10 | Grammarly-style engraving proofreading, plus critique | hobbyist | 0/9, Feb 2025 | "kinda like a Grammarly where it proof-reads to make sure engraving is proper". Commenter: "looking for parallel fifths which is a mechanical and tedious form of critique" | [1irl37y](https://www.reddit.com/r/Musescore/comments/1irl37y/) |
| 11 | Harmonic analysis, range checks, motif search across 500+ scores | composer (same type of pitch) | 0/5, Feb 2026 | "Searching your 500+ scores for a specific motif or chord progression instead of just filenames." Top reply (+13) is hostile. | [1rcnq5g](https://www.reddit.com/r/Musescore/comments/1rcnq5g/) |
| 12 | SATB autofill and orchestral-to-piano reduction | arranger (one author posting to 3 subs) | 0/9 Dorico, 0/5 MuseScore, 0/2 Sibelius, Jan 2026 | "Taking a 20-staff orchestral score and condensing it into a playable piano reduction is a manual nightmare." | [1qdnhyo](https://www.reddit.com/r/Dorico/comments/1qdnhyo/), [1qdn7ua](https://www.reddit.com/r/Musescore/comments/1qdn7ua/), [1qdnal2](https://www.reddit.com/r/Sibelius/comments/1qdnal2/) |
| 13 | Batch-edit drums by natural language | guitarist/producer | comment on 0/6, Jul 2024 | "'Update all kick sounds from midi note 36 to 35'… AI should stay a stupid machine but with a nicer interface than classic batch processors." Others ask for audio-to-tab (+4 twice). | [1ebsn15](https://www.reddit.com/r/GuitarPro/comments/1ebsn15/) |
| 14 | Turn Suno audio into sheet music for a choir | church music director | 0/5, Dec 2025 | Replies: "Suno is evil"; "get tf out man" | [1pgazwq](https://www.reddit.com/r/Musescore/comments/1pgazwq/) |
| 15 | Orchestral arrangement from an audio file | parent | 0/17, Feb 2025 | Consensus reply: no such tool exists | [1iohtdj](https://www.reddit.com/r/composer/comments/1iohtdj/) |
| 16 | AI OMR from paper scores to MusicXML for the DAW | hobbyist | 1/0, Jul 2024 | "convert physical sheet music into… MIDI / MusicXML" | [1e7nq47](https://www.reddit.com/r/composer/comments/1e7nq47/) |
| 17 | AI arranger for one's own tunes | songwriter | 1/2, Mar 2024 | "All I have seen doesn't allow me to use my own tunes." | [1bckqa6](https://www.reddit.com/r/composer/comments/1bckqa6/) |
| 18 | Sheet music for amateur choirs (SAB mashups) | choir director | comment on 0/7, Oct 2025 | "I'm able to… get them into a decent SAB choir piece on Musescore. But it's time consuming." | [1o6n84e](https://www.reddit.com/r/Musescore/comments/1o6n84e/) |
| 19 | Sibelius team-up with AI | composer | 0/2, Sep 2024 | A commenter: "before that I just want it to take away my copying work" | [1fa1d7f](https://www.reddit.com/r/Sibelius/comments/1fa1d7f/) |

**Demand that is strong but does not involve AI (the closest analogues to the toolkit's jobs)**
- **Audio to MusicXML pipeline.** An arranger: "getting from a recording to a clean MusicXML file is where my workflow falls apart… type into MuseScore one bar at a time." Replies mention Songscription ("straight to XML and MIDI in one pass… pedal-heavy stuff it sometimes invents notes, and lead sheet chord symbols are hit and miss") and AnthemScore ("you really have to clean up the rhythms"). Top replies (+9, +5) say "ear training." 5/9, May 2026. [1td4myd](https://www.reddit.com/r/Musescore/comments/1td4myd/)
- **Automated proofreading of MusicXML.** "My proofreading tool for MuseScore" (Corepto), built by a user who left Sibelius and "exported all my works to MusicXML". It scored **81/9**, Oct 2025, and the reception was warm ("Incredible work deciphering that mess of a format"; one user asked for a perpetual license). This is the highest-signal positive item in the dataset, and it is deterministic, not AI. [1o4xxz5](https://www.reddit.com/r/Musescore/comments/1o4xxz5/)
- **Finale migration.** "So what's the best non-Finale option?" scored 30/41, Aug 2024 [1f2k6u1](https://www.reddit.com/r/composer/comments/1f2k6u1/). A Finale-to-Dorico upgrade question scored 4/11, Feb 2025 [1ilppka](https://www.reddit.com/r/composer/comments/1ilppka/). "Finale to Dorico – concerns" scored 8/10, Sep 2024 [1f7tji7](https://www.reddit.com/r/Dorico/comments/1f7tji7/). Migration threads are about which product to choose, not about conversion tooling. I found no thread asking AI to convert files.
- **"It's 2024, why is this still so awkward?"** (r/composer, 87/62, Jun 2024) is a top workflow complaint thread that matched the AI filter. I did not read its comments. [1dgwi1t](https://www.reddit.com/r/composer/comments/1dgwi1t/)

### Inferences
- The jobs themselves (transcription, transposing, arranging, checking, converting) are very common. Asking AI to do them is rare and low-engagement on Reddit notation subs.
- The jobs with the most pull are (1) audio or PDF to clean, editable MusicXML, (2) mechanical checks and proofreading (ranges, parallels, playability, engraving), (3) batch and repetitive edits across files, and (4) generating exercises and etudes for teachers. Generative arranging or harmonising draws the most asks but also the most hostility.
- Repeated pattern: "the tool does not need to be AI." The best-received tool (Corepto) is deterministic.

### Gaps
- I did not read r/WeAreTheMusicMakers, r/guitar, r/piano, r/classicalmusic, r/LocalLLaMA, r/ClaudeAI, r/ChatGPT or r/singularity. Those are where "I pasted ABC or MusicXML into ChatGPT" posts are most likely, so demand there is unmeasured.
- Comment-level search was not possible (search endpoint down). Asks buried in comments of unrelated threads are undercounted.
- The r/musictheory download hit 41 retry failures, so a small fraction of posts may be missing.

## Q2. Are people already doing this with LLMs (ABC prompts, MusicXML in ChatGPT, MCP servers for MuseScore), and what goes wrong?

### Takeaway
Yes, a handful are. Workarounds seen: LLM-generated MusicXML imported into MuseScore, uploading a PDF to Claude and asking for MusicXML back, custom GPTs for software help, LLM-written plugin scripts, MuseScore and Dorico MCP servers, and an AI natural-language score editor. Every one is a one-off with 0 to 3 upvotes, except the Dorico help GPT. The failures are consistent: wrong theory, bad voice leading, plugin code that does not work, and rhythm cleanup after transcription.

### Cited Findings
- **ChatGPT writes MusicXML and MuseScore renders the PDF** (1/30, Feb 2024). Top critique (+15): "ChatGPT always uses parallel and similar motion… Every voice is going all going up at the sane time." Also: "indistinguisible from a very bad beginner piece" (+7). [1b21bvl](https://www.reddit.com/r/composer/comments/1b21bvl/)
- **MuseScore MCP plugin built by a user** (JordanSucher/musescore-mcp; 0/0, Apr 2025). Use cases: "adding basic chords to a melody, creating ornamented variations… inserting arpeggios". The author adds: "Don't come at me about AI generated music being lame and/or evil - I agree!" A commenter describes a workaround: "uploading a PDF song i.e. Sonata Pathetique to Claude… make it slightly more jazzy… exporting as MusicXML file that I can then upload directly into MuseScore 4. It is iteratively improving." [1k3qnt0](https://www.reddit.com/r/Musescore/comments/1k3qnt0/)
- **Dorico MCP server** (happycastle114/dorico-mcp-server) is mentioned twice in 2026. Neither thread has any report of real use. [1tfw2ym](https://www.reddit.com/r/Dorico/comments/1tfw2ym/), [1tfv8tl](https://www.reddit.com/r/Sibelius/comments/1tfv8tl/)
- **Maestro Studio**, a natural-language score editor ("Transpose measures 5–12 down a fifth", "Make the left hand easier to play"). It was cross-posted in Sep 2026 to r/MusicTeachers (0/1: "I asked it 'change into one hand' and it did it!"), r/Musescore (0/1: "Keep AI away from composting please", +5) and r/MusicEd (0/0). [1wdvuh0](https://www.reddit.com/r/MusicTeachers/comments/1wdvuh0/), [1we7h7t](https://www.reddit.com/r/Musescore/comments/1we7h7t/), [1wdvl45](https://www.reddit.com/r/MusicEd/comments/1wdvl45/)
- **Gemini-written Sibelius ManuScript did not persist its changes:** "Sibelius logs confirm the execution and saving… the changes do not seem to persist." [1t7365i](https://www.reddit.com/r/Sibelius/comments/1t7365i/)
- **Self-built MuseScore plugin using AI for diagnosis:** "I used it to develop a plugin for Musescore that helps me diagnose what's wrong with a passage… directs me to the relevant section on OpenMusicTheory". This is a comment in a 0/46 thread, Feb 2026. [1r5q2u4](https://www.reddit.com/r/composer/comments/1r5q2u4/)
- **LLMs as software help:** "Google Gemini has already been helpful for this a few times" (+8). Pushback from a university teacher (+5): "the number of times I have seen them do completely back-assward things to their projects based on asking an AI chatbot for help is very, very high." [1rkadcx](https://www.reddit.com/r/Dorico/comments/1rkadcx/)
- **Accuracy failures drive the most-upvoted AI content:**
  - "Don't use ChatGPT for theory! It makes mistakes when listing Blues scales" (289/150, Jan 2024; older than the 2025-26 window). [192r4p2](https://www.reddit.com/r/musictheory/comments/192r4p2/)
  - An AI-generated circle-of-fifths chart, "How many mistakes can you find" (145/31, Sep 2026). [1waaahm](https://www.reddit.com/r/MusicEd/comments/1waaahm/)
  - "Ai doesn't understand theory" (21/28, Aug 2025). [1n1yuqy](https://www.reddit.com/r/musictheory/comments/1n1yuqy/)
  - "Claude and Chat-GPT are pretty terrible at basic music theory… I work in AI and I'm a string-playing musician" (+7). [1cyilft](https://www.reddit.com/r/composer/comments/1cyilft/)
- **AI tab transcription stress-tested:** "doesn't know what a triplet is… no options for 5/7 string, capo, or alternate tuning. Did not recognize time signature." The vendor admitted the quantizer "only snaps to straight 8th/16th notes". 0/2, Sep 2026. [1wn3jss](https://www.reddit.com/r/GuitarPro/comments/1wn3jss/)
- **AI-built Guitar Pro editor:** TabForge, an open-source GP5-style editor "fully vibe-coded. Claude and GPT write basically all the code". 0/10, Sep 2026. The author reports "a lot of backlash (mainly on guitar subreddit)". [1wrjx7q](https://www.reddit.com/r/GuitarPro/comments/1wrjx7q/)

### Inferences
- Builders (MCP servers, Maestro, TabForge, Corepto) now outnumber users asking for this. Posts announcing new AI score tools get 0 to 1 comments, which suggests supply is ahead of demand on these subs.
- The text-format barrier (copying MusicXML in and out of the editor) is named explicitly in a single post ([1jhzm5f](https://www.reddit.com/r/Musescore/comments/1jhzm5f/)). That is the exact gap a headless toolkit fills, but with n=1 it is not a pattern.
- Theory errors are the main reason given for distrust. A toolkit that validates deterministically (ranges, voice leading, round-trip checks) speaks directly to the failure people mock most.

### Gaps
- I found no Reddit posts in the covered subs about ABC-notation prompting specifically. It probably lives in the uncovered AI subs.
- I found no first-hand reports of sustained MCP use for notation.

## Q3. How do commenters respond, and how does sentiment differ between generative and assistive AI?

### Takeaway
The notation and composer subs are formally and loudly hostile to generative AI:
- r/musictheory banned all AI content (622 points, Sep 2025).
- r/composer added AI rules (156/59, Apr 2026).
- Job-loss threads draw 117 to 150 comments.

Assistive AI (manual chatbots, tedious mechanical checks, batch edits) gets a softer, conditional reception ("if there has to be any AI at all…"). It is still often downvoted, and a recurring rebuttal is "that doesn't need AI, write normal code." Educators are the most pragmatic group.

### Cited Findings
- **Moderation:**
  - r/musictheory: "AI content will be removed, both in posts and comments" (622, Sep 2025). [1ne2k59](https://www.reddit.com/r/musictheory/comments/1ne2k59/)
  - r/composer rule: no Suno-style AI music and no vibe-coded apps, but "You **may** post computer generated/algorithmic music" and using AI to assist programming is allowed (156/59, Apr 2026). A commenter (+8): AI tools "will certainly be used with non-creative parts of the process, but for composing itself, I'm not sure". [1susa3e](https://www.reddit.com/r/composer/comments/1susa3e/)
- **Economic threat drives hostility:**
  - "Just lost my 4th contract in 6 months to AI" (223/117, Feb 2026). [1rgc0s8](https://www.reddit.com/r/composer/comments/1rgc0s8/)
  - "First Project rejection down to AI" (175/74, Sep 2026). [1woz9d7](https://www.reddit.com/r/composer/comments/1woz9d7/)
  - "The music I made for an indie game project got replaced by AI generated music" (257/89, Nov 2024). [1gv1jkm](https://www.reddit.com/r/composer/comments/1gv1jkm/)
- **Hostility toward generative help inside notation tools:**
  - "if Dorico even so much as suggests that I let it tell me what my harmony… should be I am completely uninstalling it" (+12).
  - "This is possibly the worst feature idea I've ever heard for notation software" (+7).
  - Both from [1qdnhyo](https://www.reddit.com/r/Dorico/comments/1qdnhyo/).
- **Assistive AI accepted conditionally:**
  - "If there has to be any AI at all, I would much rather see… an agent that helps you find the answer for accomplishing something with the Dorico program itself" (+8).
  - "The only AI I would want in Dorico would be an AI help mode… stay out of the way" (+5).
  - "I would just insist on being able to completely turn it off" (+4).
  - Top comment (+12): composing is too personal. "I mostly use Dorico for orchestration or engraving."
  - All from [1rkadcx](https://www.reddit.com/r/Dorico/comments/1rkadcx/).
- **"Doesn't need AI" rebuttal (recurring, at least 4 instances):**
  - "None of the features you listed… requires AI. It's possible to write 'normal' code… more 'deterministic'." [1qdnhyo](https://www.reddit.com/r/Dorico/comments/1qdnhyo/)
  - "half of these don't even need AI and could probably be done just with normal code" (+2). [1qdn7ua](https://www.reddit.com/r/Musescore/comments/1qdn7ua/)
  - "Range checks are very simple… Neither of these are AI." [1qdnhyo](https://www.reddit.com/r/Dorico/comments/1qdnhyo/)
  - "what use for AI in music notation software is 1: accurate enough to not need to waste time double checking its work… 2: something useful and time-saving (that isn't already accomplished by a plugin)". [1irl37y](https://www.reddit.com/r/Musescore/comments/1irl37y/)
- **Even assistive checks are resisted on artistic grounds:** "I can't think of anything I'd want less than AI Powered Real-Time Stylistic Guardrails… parallel fifths… can, and often should, be broken." [1rcnq5g](https://www.reddit.com/r/Musescore/comments/1rcnq5g/)
- **Educators are more pragmatic:**
  - The etude wish (+28) and the SATB generator (+11). [1he2b2p](https://www.reddit.com/r/MusicEd/comments/1he2b2p/)
  - "Lots of people have been using AI with their ensembles for years! …SmartMusic, PracticeFirst, or Sight Reading Factory". Teachers report using ChatGPT for bellwork, grants and sub plans. [1faa2d4](https://www.reddit.com/r/MusicEd/comments/1faa2d4/), [1fj0scd](https://www.reddit.com/r/MusicEd/comments/1fj0scd/)
  - There is still pushback: "Am I the only one who thinks this is insane?" (+13). [1faa2d4](https://www.reddit.com/r/MusicEd/comments/1faa2d4/)
- **Guitar Pro users are open to mechanical uses:** audio-to-tab, chord detection, harmonizing a second guitar, batch edits. [1ebsn15](https://www.reddit.com/r/GuitarPro/comments/1ebsn15/)

### Inferences
- **Positioning:** pitching the product as "AI that composes or arranges for you" will be rejected on these subs. A headless, deterministic toolkit (parse, validate, convert, render) that an agent happens to call fits the "normal code, but with a nicer interface than batch processors" framing that commenters accept.
- **User types with the most openness:** educators (exercise generation), arrangers and engravers (batch and repetitive edits, reductions), and guitarists (audio-to-tab). Concert composers are the most hostile.

### Gaps
- The uncovered AI-community subs (r/ChatGPT, r/ClaudeAI, r/LocalLLaMA) probably show more enthusiasm. That gives a sampling bias toward hostility in this pass.

## Q4. Demand verdict

### Takeaway
**Weak** on Reddit as direct pull for an AI agent score toolkit. The underlying jobs are **strong and recurring**. The previous pass's "absent" was too pessimistic: about 20 distinct explicit asks or workarounds exist from 2024 to 2026, including two people asking for LLM-driven actions inside Sibelius or Dorico in May 2026. But nearly all are single, low-engagement posts, and the communities are actively hostile to generative AI.

### Cited Findings
- About 20 distinct asks or workarounds across 58k posts. Only 3 items have meaningful upvotes: the Dorico GPT (22, 17), the etude comment (+28) and Corepto (81, non-AI). [1f3bckm](https://www.reddit.com/r/Dorico/comments/1f3bckm/), [1he2b2p](https://www.reddit.com/r/MusicEd/comments/1he2b2p/), [1o4xxz5](https://www.reddit.com/r/Musescore/comments/1o4xxz5/)
- Hostility is institutional: rules and bans, with high upvotes. [1ne2k59](https://www.reddit.com/r/musictheory/comments/1ne2k59/), [1susa3e](https://www.reddit.com/r/composer/comments/1susa3e/)

### Inferences
Jobs ranked by pull (strongest first):
1. Audio or PDF to clean, editable MusicXML or tab. This is high volume (~780 transcription posts) and people pay for tools (Songscription, AnthemScore, Klangio), but the pain is accuracy and cleanup.
2. Deterministic proofreading and validation (ranges, playability, parallels, engraving). Best-received tool in the dataset.
3. Batch and repetitive edits across files, through natural language or scripts (Sibelius staff resize, Guitar Pro drum remaps, "copying work").
4. Exercise and etude generation for teachers.
5. Reductions and part-writing (SATB, piano reduction). Asked for, but heavily attacked.

Format conversion after Finale shows up as product-choice anxiety, not as asks for automation.

Implication: Reddit does not validate end users pulling for an agent toolkit. Any pull is more likely from developers building agents (who already build MCP servers) and from educators and arrangers who want mechanical help. Sell it as deterministic, not generative.

### Gaps
- The verdict excludes the AI-community subs and r/WeAreTheMusicMakers. If the parent needs those, rerun with Arctic Shift's search once it responds, or with Reddit's official API.
