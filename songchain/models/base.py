"""Base model interfaces.

Every songchain model declares an input and output modality and implements
``generate``. Chains use the declared modalities to validate that steps fit
together before running anything expensive.
"""

from abc import ABC, abstractmethod
from enum import Enum


class Modality(str, Enum):
    """The kinds of data that flow between chain steps."""

    PARAMS = "params"  # dict of template variables
    TEXT = "text"
    AUDIO = "audio"  # AudioClip
    MIDI = "midi"  # MIDIClip
    ANY = "any"


class BaseModel(ABC):
    """Abstract base for all music models.

    Subclasses set ``input_modality`` / ``output_modality`` class attributes
    and implement :meth:`generate`. Models are callable, so they can be used
    directly as chain steps.
    """

    input_modality: Modality = Modality.ANY
    output_modality: Modality = Modality.ANY

    @abstractmethod
    def generate(self, x, **kwargs):
        """Transform the input into this model's output modality."""

    def __call__(self, x, **kwargs):
        return self.generate(x, **kwargs)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}"
            f"({self.input_modality.value} -> {self.output_modality.value})"
        )


class TextToAudioModel(BaseModel):
    input_modality = Modality.TEXT
    output_modality = Modality.AUDIO


class TextToMIDIModel(BaseModel):
    input_modality = Modality.TEXT
    output_modality = Modality.MIDI


class AudioToAudioModel(BaseModel):
    input_modality = Modality.AUDIO
    output_modality = Modality.AUDIO


class AudioToMIDIModel(BaseModel):
    input_modality = Modality.AUDIO
    output_modality = Modality.MIDI


class MIDIToMIDIModel(BaseModel):
    input_modality = Modality.MIDI
    output_modality = Modality.MIDI


class MIDIToAudioModel(BaseModel):
    input_modality = Modality.MIDI
    output_modality = Modality.AUDIO
