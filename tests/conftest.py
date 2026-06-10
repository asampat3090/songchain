import os
from pathlib import Path

import pytest

os.environ.setdefault("MPLBACKEND", "Agg")

DATA_DIR = Path(__file__).parent / "data"


@pytest.fixture
def midi_path() -> str:
    return str(DATA_DIR / "roja-ar-rahman-melody.mid")


@pytest.fixture
def wav_path() -> str:
    return str(DATA_DIR / "002_001.wav")


@pytest.fixture
def midi_clip(midi_path):
    from songchain import MIDIClip

    return MIDIClip(midi_path)


@pytest.fixture
def audio_clip(wav_path):
    from songchain import AudioClip

    return AudioClip(wav_path)


@pytest.fixture
def chord_clip():
    """A tiny in-memory MIDI clip (C major triad arpeggio)."""
    from songchain import MIDIClip

    return MIDIClip.from_notes(["C4", "E4", "G4"], duration=0.25)


@pytest.fixture
def fake_audiocraft(monkeypatch):
    """Factory that installs a minimal fake audiocraft package into
    sys.modules, so adapter and integration tests run without the real
    (heavy, Python-version-picky) dependency."""

    def install(sr=32000):
        import sys
        import types

        import torch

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
                    codes = torch.zeros(1, 4, wav.shape[2] // 640, dtype=torch.int64)
                    return codes, None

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

    return install


@pytest.fixture
def tone_clip():
    """A short 440 Hz mono tone."""
    import torch

    from songchain import AudioClip

    sample_rate = 8000
    t = torch.arange(sample_rate) / sample_rate  # 1 second
    tensor = 0.5 * torch.sin(2 * torch.pi * 440 * t).unsqueeze(0)
    return AudioClip.from_tensor(tensor, sample_rate)
