"""Built-in models with no heavy dependencies.

These run anywhere and cover every modality conversion, so chains can be
built and tested end-to-end without downloading large pretrained models.
"""

from songchain.data import AudioClip, MIDIClip
from songchain.models.base import (
    AudioToAudioModel,
    MIDIToAudioModel,
    MIDIToMIDIModel,
    TextToMIDIModel,
)
from songchain.models.registry import register


@register("note_sequence")
class NoteSequence(TextToMIDIModel):
    """Parse a text of note names into a MIDI clip.

    Notes are whitespace-separated names with an optional ``:duration``
    suffix in seconds, e.g. ``"C4 E4 G4:1.0 C5:2"``.
    """

    def __init__(
        self, duration: float = 0.5, velocity: int = 100, program: int = 0
    ) -> None:
        self.duration = duration
        self.velocity = velocity
        self.program = program

    def generate(self, text: str) -> MIDIClip:
        notes = []
        for token in text.split():
            if ":" in token:
                name, duration = token.split(":", 1)
                notes.append((name, float(duration)))
            else:
                notes.append((token, self.duration))
        return MIDIClip.from_notes(notes, velocity=self.velocity, program=self.program)


@register("transpose")
class Transpose(MIDIToMIDIModel):
    """Shift every note in a MIDI clip by a number of semitones."""

    def __init__(self, semitones: int) -> None:
        self.semitones = semitones

    def generate(self, clip: MIDIClip) -> MIDIClip:
        return clip.transpose(self.semitones)


@register("midi_time_stretch")
class MIDITimeStretch(MIDIToMIDIModel):
    """Scale all note timings by a factor (2.0 = half speed)."""

    def __init__(self, factor: float) -> None:
        if factor <= 0:
            raise ValueError("factor must be positive")
        self.factor = factor

    def generate(self, clip: MIDIClip) -> MIDIClip:
        return clip.time_stretch(self.factor)


@register("midi_synth")
class MIDISynth(MIDIToAudioModel):
    """Render MIDI to audio with pretty_midi's additive sine synthesizer."""

    def __init__(self, sample_rate: int = 44100) -> None:
        self.sample_rate = sample_rate

    def generate(self, clip: MIDIClip) -> AudioClip:
        return clip.synthesize(sample_rate=self.sample_rate)


@register("gain")
class Gain(AudioToAudioModel):
    """Apply gain in decibels to an audio clip."""

    def __init__(self, db: float) -> None:
        self.db = db

    def generate(self, clip: AudioClip) -> AudioClip:
        scale = 10 ** (self.db / 20)
        return AudioClip.from_tensor(clip.tensor * scale, clip.sample_rate)


@register("reverse")
class Reverse(AudioToAudioModel):
    """Reverse an audio clip in time."""

    def generate(self, clip: AudioClip) -> AudioClip:
        return AudioClip.from_tensor(clip.tensor.flip(dims=[1]), clip.sample_rate)


@register("fade")
class Fade(AudioToAudioModel):
    """Apply linear fade-in and/or fade-out, in seconds."""

    def __init__(self, fade_in: float = 0.0, fade_out: float = 0.0) -> None:
        self.fade_in = fade_in
        self.fade_out = fade_out

    def generate(self, clip: AudioClip) -> AudioClip:
        import torch

        tensor = clip.tensor.clone()
        num_frames = tensor.shape[1]
        in_frames = min(int(self.fade_in * clip.sample_rate), num_frames)
        out_frames = min(int(self.fade_out * clip.sample_rate), num_frames)
        if in_frames > 0:
            tensor[:, :in_frames] *= torch.linspace(0, 1, in_frames)
        if out_frames > 0:
            tensor[:, -out_frames:] *= torch.linspace(1, 0, out_frames)
        return AudioClip.from_tensor(tensor, clip.sample_rate)
