"""End-to-end integration tests.

These run the complete user workflow — prompt to saved song — exactly as
documented in examples/make_song.py and the README, and assert the artifacts
are real: files on disk, audible audio, reloadable MIDI.
"""

import importlib.util
import sys
from pathlib import Path

import pytest

from songchain import AudioClip, Chain, MIDIClip, PromptTemplate, concat

EXAMPLES_DIR = Path(__file__).parent.parent / "examples"


def _load_example(name: str):
    """Import an example script as a module."""
    spec = importlib.util.spec_from_file_location(name, EXAMPLES_DIR / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class TestMakeSongEndToEnd:
    """The full built-in pipeline: prompts -> MIDI -> audio -> arrangement."""

    @pytest.fixture(scope="class")
    def song(self, tmp_path_factory):
        make_song = _load_example("make_song").make_song
        output_dir = tmp_path_factory.mktemp("song")
        wav_path, mid_path, clip = make_song(str(output_dir), verses=2)
        return wav_path, mid_path, clip

    def test_writes_wav_and_mid(self, song):
        wav_path, mid_path, _ = song
        assert Path(wav_path).exists()
        assert Path(mid_path).exists()

    def test_audio_is_substantial_and_audible(self, song):
        wav_path, _, clip = song
        reloaded = AudioClip(wav_path)
        # 2 verses x 4 two-second bars, minus crossfades, plus synth tail
        assert 14.0 < reloaded.duration < 20.0
        assert reloaded.duration == pytest.approx(clip.duration)
        # actual sound, not silence, and no clipping
        rms = reloaded.tensor.pow(2).mean().sqrt()
        assert rms > 0.01
        assert reloaded.tensor.abs().max() <= 1.0

    def test_fade_applied(self, song):
        _, _, clip = song
        assert clip.tensor[0, 0] == 0  # fade-in starts at silence
        assert clip.tensor[0, -1] == 0  # fade-out ends at silence

    def test_midi_reloads_with_full_arrangement(self, song):
        _, mid_path, _ = song
        midi = MIDIClip(mid_path)
        # 4 chords x 2 verses, one melody track each
        assert len(midi.midi.instruments) == 8
        # 8 arpeggio notes per bar
        assert all(len(i.notes) == 8 for i in midi.midi.instruments)
        assert 14.0 < midi.duration < 18.0

    def test_midi_renders_back_to_audio(self, song):
        """The saved MIDI is itself usable as new chain input."""
        _, mid_path, _ = song
        audio = MIDIClip(mid_path).synthesize(sample_rate=8000)
        assert audio.tensor.abs().max() > 0

    def test_quickstart_example_runs(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        _load_example("quickstart")
        assert (tmp_path / "quickstart_song.wav").exists()


class TestPretrainedWorkflowEndToEnd:
    """The README's MusicGen workflow, with the backend faked: build a song
    from text prompts via a pretrained text-to-audio model."""

    def test_prompt_to_song(self, monkeypatch, tmp_path):
        from tests.test_models import _install_fake_audiocraft

        _install_fake_audiocraft(monkeypatch)
        from songchain.models import MusicGen

        chain = Chain(
            [
                PromptTemplate("{genre} beat with {mood} vibes, {bpm} BPM"),
                MusicGen(size="small", duration=2.0),
            ]
        )
        verse = chain.run(genre="lofi", mood="chill", bpm=80)
        chorus = chain.run(genre="lofi", mood="uplifting", bpm=80)
        song = concat([verse, chorus, verse], crossfade=0.5)

        assert isinstance(song, AudioClip)
        assert song.duration == pytest.approx(5.0)  # 3x2s minus 2 crossfades

        path = song.save(str(tmp_path / "generated.wav"))
        reloaded = AudioClip(path)
        assert reloaded.duration == pytest.approx(5.0)
        assert reloaded.sample_rate == 32000
