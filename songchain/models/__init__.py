"""Music model interfaces, built-ins, and adapters for pretrained models."""

from songchain.models.base import (
    AudioToAudioModel,
    AudioToMIDIModel,
    BaseModel,
    MIDIToAudioModel,
    MIDIToMIDIModel,
    Modality,
    TextToAudioModel,
    TextToMIDIModel,
)
from songchain.models.registry import get_model, list_models, register
from songchain.models.builtin import (
    Fade,
    Gain,
    MIDISynth,
    MIDITimeStretch,
    NoteSequence,
    Reverse,
    Transpose,
)
from songchain.models.audiocraft import AudioGen, MusicGen
from songchain.models.transcription import BasicPitch, Pop2Piano

__all__ = [
    "AudioGen",
    "AudioToAudioModel",
    "AudioToMIDIModel",
    "BaseModel",
    "BasicPitch",
    "Fade",
    "Gain",
    "MIDISynth",
    "MIDITimeStretch",
    "MIDIToAudioModel",
    "MIDIToMIDIModel",
    "Modality",
    "MusicGen",
    "NoteSequence",
    "Pop2Piano",
    "Reverse",
    "TextToAudioModel",
    "TextToMIDIModel",
    "Transpose",
    "get_model",
    "list_models",
    "register",
]
