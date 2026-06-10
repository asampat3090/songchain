import sys
import types

import pytest
import torch

from songchain import AudioClip, MIDIClip, MissingDependencyError
from songchain.models import (
    Fade,
    Gain,
    MIDISynth,
    MIDITimeStretch,
    NoteSequence,
    Reverse,
    Transpose,
    get_model,
    list_models,
)
from songchain.models.base import Modality


class TestRegistry:
    def test_list_models_includes_builtins_and_adapters(self):
        models = list_models()
        for name in (
            "note_sequence",
            "transpose",
            "midi_synth",
            "gain",
            "musicgen",
            "audiogen",
            "basic_pitch",
            "pop2piano",
        ):
            assert name in models

    def test_get_model(self):
        model = get_model("transpose", semitones=5)
        assert isinstance(model, Transpose)
        assert model.semitones == 5

    def test_get_model_unknown(self):
        with pytest.raises(KeyError, match="unknown model"):
            get_model("nope")


class TestNoteSequence:
    def test_parses_notes(self):
        clip = NoteSequence(duration=0.5).generate("C4 E4 G4")
        notes = clip.midi.instruments[0].notes
        assert [n.pitch for n in notes] == [60, 64, 67]
        assert clip.duration == pytest.approx(1.5)

    def test_per_note_durations(self):
        clip = NoteSequence().generate("C4:1.0 E4:0.25")
        assert clip.duration == pytest.approx(1.25)

    def test_modalities(self):
        model = NoteSequence()
        assert model.input_modality == Modality.TEXT
        assert model.output_modality == Modality.MIDI

    def test_repr(self):
        assert "text -> midi" in repr(NoteSequence())


class TestMIDITransforms:
    def test_transpose(self, chord_clip):
        result = Transpose(semitones=7)(chord_clip)
        assert [n.pitch for n in result.midi.instruments[0].notes] == [67, 71, 74]

    def test_time_stretch(self, chord_clip):
        result = MIDITimeStretch(factor=0.5)(chord_clip)
        assert result.duration == pytest.approx(chord_clip.duration / 2)

    def test_time_stretch_rejects_nonpositive(self):
        with pytest.raises(ValueError):
            MIDITimeStretch(factor=0)


class TestMIDISynth:
    def test_renders_audio(self, chord_clip):
        audio = MIDISynth(sample_rate=8000)(chord_clip)
        assert isinstance(audio, AudioClip)
        assert audio.sample_rate == 8000
        assert audio.tensor.abs().max() > 0


class TestAudioEffects:
    def test_gain(self, tone_clip):
        louder = Gain(db=6.0)(tone_clip)
        ratio = louder.tensor.abs().max() / tone_clip.tensor.abs().max()
        assert ratio == pytest.approx(10 ** (6 / 20), rel=1e-4)

    def test_reverse(self, tone_clip):
        reversed_clip = Reverse()(tone_clip)
        assert torch.allclose(reversed_clip.tensor.flip(dims=[1]), tone_clip.tensor)

    def test_fade(self, tone_clip):
        faded = Fade(fade_in=0.1, fade_out=0.1)(tone_clip)
        assert faded.tensor[0, 0] == 0
        assert faded.tensor[0, -1] == 0
        # middle untouched
        mid = tone_clip.tensor.shape[1] // 2
        assert faded.tensor[0, mid] == tone_clip.tensor[0, mid]

    def test_fade_noop(self, tone_clip):
        unfaded = Fade()(tone_clip)
        assert torch.allclose(unfaded.tensor, tone_clip.tensor)


def _install_fake_audiocraft(monkeypatch, sr=32000):
    """Install a minimal fake audiocraft package into sys.modules."""

    class FakeMusicGen:
        sample_rate = sr

        def set_generation_params(self, **kwargs):
            self.params = kwargs

        @classmethod
        def get_pretrained(cls, size, device="cpu"):
            model = cls()
            model.size, model.device = size, device
            return model

        def generate(self, prompts):
            frames = int(self.params["duration"] * self.sample_rate)
            return torch.zeros(len(prompts), 1, frames)

        def generate_with_chroma(self, prompts, melody, melody_sr):
            assert melody.dim() == 3
            return self.generate(prompts)

        class compression_model:
            @staticmethod
            def encode(wav):
                assert wav.dim() == 3
                return torch.zeros(1, 4, wav.shape[2] // 640, dtype=torch.int64), None

    class FakeAudioGen(FakeMusicGen):
        pass

    audiocraft = types.ModuleType("audiocraft")
    audiocraft_models = types.ModuleType("audiocraft.models")
    audiocraft_models.MusicGen = FakeMusicGen
    audiocraft_models.AudioGen = FakeAudioGen
    audiocraft.models = audiocraft_models
    monkeypatch.setitem(sys.modules, "audiocraft", audiocraft)
    monkeypatch.setitem(sys.modules, "audiocraft.models", audiocraft_models)
    return audiocraft_models


class TestMusicGenAdapter:
    def test_missing_dependency(self):
        from songchain.models import MusicGen

        with pytest.raises(MissingDependencyError, match="audiocraft"):
            MusicGen()

    def test_generate(self, monkeypatch):
        _install_fake_audiocraft(monkeypatch)
        from songchain.models import MusicGen

        model = MusicGen(size="small", duration=2.0)
        clip = model.generate("lofi chill beat")
        assert isinstance(clip, AudioClip)
        assert clip.sample_rate == 32000
        assert clip.duration == pytest.approx(2.0)

    def test_generate_with_melody(self, monkeypatch, tone_clip):
        _install_fake_audiocraft(monkeypatch)
        from songchain.models import MusicGen

        model = MusicGen(duration=1.0)
        clip = model.generate("cover this melody", melody=tone_clip)
        assert isinstance(clip, AudioClip)

    def test_via_registry(self, monkeypatch):
        _install_fake_audiocraft(monkeypatch)
        model = get_model("musicgen", duration=1.0)
        assert model.sample_rate == 32000


class TestEncodecProperty:
    def test_missing_dependency(self, tone_clip):
        with pytest.raises(MissingDependencyError, match="audiocraft"):
            tone_clip.encodec

    def test_encode(self, monkeypatch, tone_clip):
        _install_fake_audiocraft(monkeypatch, sr=tone_clip.sample_rate)
        codes = tone_clip.encodec
        assert codes.dtype == torch.int64
        assert codes.shape[0] == 1


class TestAudioGenAdapter:
    def test_missing_dependency(self):
        from songchain.models import AudioGen

        with pytest.raises(MissingDependencyError, match="audiocraft"):
            AudioGen()

    def test_generate(self, monkeypatch):
        _install_fake_audiocraft(monkeypatch)
        from songchain.models import AudioGen

        model = AudioGen(duration=1.0)
        clip = model.generate("dog barking")
        assert isinstance(clip, AudioClip)
        assert clip.duration == pytest.approx(1.0)


class TestBasicPitchAdapter:
    def test_missing_dependency(self):
        from songchain.models import BasicPitch

        with pytest.raises(MissingDependencyError, match="basic_pitch"):
            BasicPitch()

    def test_generate_uses_existing_file(
        self, monkeypatch, chord_clip, tone_clip, tmp_path
    ):
        import pretty_midi

        calls = []

        def fake_predict(path):
            calls.append(path)
            return None, pretty_midi.PrettyMIDI(), None

        basic_pitch = types.ModuleType("basic_pitch")
        inference = types.ModuleType("basic_pitch.inference")
        inference.predict = fake_predict
        basic_pitch.inference = inference
        monkeypatch.setitem(sys.modules, "basic_pitch", basic_pitch)
        monkeypatch.setitem(sys.modules, "basic_pitch.inference", inference)

        from songchain.models import BasicPitch

        model = BasicPitch()

        # in-memory clip: saved to a temp file, then cleaned up
        result = model.generate(tone_clip)
        assert isinstance(result, MIDIClip)
        assert calls[-1].endswith(".wav")

        # file-backed clip: existing path is reused
        wav = str(tmp_path / "input.wav")
        tone_clip.save(wav)
        result = model.generate(AudioClip(wav))
        assert calls[-1] == wav


class TestPop2PianoAdapter:
    def test_missing_dependency(self, monkeypatch):
        monkeypatch.setitem(sys.modules, "transformers", None)
        from songchain.models import Pop2Piano

        with pytest.raises(MissingDependencyError, match="transformers"):
            Pop2Piano()

    def test_generate(self, monkeypatch, tone_clip):
        import pretty_midi

        class FakeModel:
            @classmethod
            def from_pretrained(cls, checkpoint):
                return cls()

            def generate(self, input_features, composer):
                return torch.zeros(1, 4)

        class FakeProcessor(FakeModel):
            def __call__(self, audio, sampling_rate, return_tensors):
                return {"input_features": torch.zeros(1, 4)}

            def batch_decode(self, token_ids, feature_extractor_output):
                return {"pretty_midi_objects": [pretty_midi.PrettyMIDI()]}

        transformers = types.ModuleType("transformers")
        transformers.Pop2PianoForConditionalGeneration = FakeModel
        transformers.Pop2PianoProcessor = FakeProcessor
        monkeypatch.setitem(sys.modules, "transformers", transformers)

        from songchain.models import Pop2Piano

        result = Pop2Piano().generate(tone_clip)
        assert isinstance(result, MIDIClip)
