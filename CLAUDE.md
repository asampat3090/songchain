# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

SongChain is a "LangChain for music models": chain together ML models for music (text→audio, MIDI→MIDI, audio→MIDI, ...) with validated pipelines, plus temporal composition (concat/overlay/loop) to build full tracks from generated segments.

## Commands

```bash
pip install -e ".[dev]"            # install with dev tools

pytest                             # full suite (fast — no model downloads)
pytest --cov=songchain             # with coverage (kept at 100%)
pytest tests/test_chains.py::TestChainRun::test_text_to_audio_pipeline  # one test

coverage-badge -o coverage.svg -f  # refresh README badge after coverage changes
black songchain tests examples     # format (enforced via pre-commit)
flake8 songchain tests examples    # lint (.flake8: max-line-length=88, ignore E203)
```

## Architecture

Data flows between chain steps as one of the `Modality` enum values (PARAMS → TEXT → AUDIO/MIDI). Everything composes around that:

- **`songchain/data.py`** — `AudioClip` / `MIDIClip` wrap a file or in-memory data and expose every ML representation (waveform, STFT/mel spectrograms, EnCodec codes; piano rolls, note sequences) plus transforms (resample, slice, transpose, time_stretch, synthesize). Audio I/O uses **soundfile, not torchaudio** — torchaudio's `load()` requires torchcodec and is broken in this environment. `MIDIClip.synthesize` renders MIDI to audio via pretty_midi's sine synth (no fluidsynth needed). In-memory MIDI clips roundtrip through a temp file for pianoroll because `pypianoroll.from_pretty_midi` crashes on clips shorter than two beats.
- **`songchain/models/`** — `base.py` defines `BaseModel` + modality-typed ABCs; `registry.py` maps names to classes (`get_model("musicgen", ...)`). `builtin.py` models are dependency-free and cover every modality conversion. `audiocraft.py` / `transcription.py` are adapters for heavy backends (MusicGen, AudioGen, BasicPitch, Pop2Piano) — they call `require()` from `errors.py` in `__init__` so a missing optional dep fails fast with a pip hint.
- **`songchain/chains.py`** — `Chain` validates step modality compatibility at construction (before weights load), supports `run(**kwargs)` when the first step is a `PromptTemplate`, and `|` composition.
- **`songchain/compose.py`** — temporal stitching: `concat` (with crossfade), `overlay`, `loop`, `concat_midi`.

## Testing conventions

- Heavy backends are never downloaded in tests: fakes are injected via `monkeypatch.setitem(sys.modules, "audiocraft", ...)` (see `_install_fake_audiocraft` in `tests/test_models.py`). Follow that pattern for new adapters, and always include a `MissingDependencyError` test.
- Shared fixtures live in `tests/conftest.py` (`midi_clip`, `audio_clip` load real files from `tests/data/`; `chord_clip`, `tone_clip` are synthetic). Tests run from any directory.
- Coverage is 100% and CI gates at 95 (`--cov-fail-under=95` in `.github/workflows/ci.yml`). Regenerate `coverage.svg` when coverage changes — CI warns if it's stale.

## Gotchas

- Python gotcha that bit this repo: in a class body, `x = x` cannot read an enclosing function's variable (use a differently-named parameter).
- `pyproject.toml` is the single source of packaging truth (no setup.py). Optional extras: `generation`, `transcription`, `datasets`, `plot`, `dev`.
