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
def tone_clip():
    """A short 440 Hz mono tone."""
    import torch

    from songchain import AudioClip

    sample_rate = 8000
    t = torch.arange(sample_rate) / sample_rate  # 1 second
    tensor = 0.5 * torch.sin(2 * torch.pi * 440 * t).unsqueeze(0)
    return AudioClip.from_tensor(tensor, sample_rate)
