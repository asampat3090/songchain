"""Audio-to-MIDI transcription model adapters.

These require optional dependencies:
``pip install songchain[transcription]``.
"""

import os
import tempfile

from songchain.data import AudioClip, MIDIClip
from songchain.errors import require
from songchain.models.base import AudioToMIDIModel
from songchain.models.registry import register


@register("basic_pitch")
class BasicPitch(AudioToMIDIModel):
    """Spotify's Basic Pitch: general-purpose audio-to-MIDI transcription."""

    def __init__(self) -> None:
        require("basic_pitch", pip_name="basic-pitch", extra="transcription")

    def generate(self, clip: AudioClip) -> MIDIClip:
        from basic_pitch.inference import predict

        filepath = clip.filepath
        tmp_path = None
        if filepath is None:
            fd, tmp_path = tempfile.mkstemp(suffix=".wav")
            os.close(fd)
            filepath = clip.save(tmp_path)
        try:
            _, midi_data, _ = predict(filepath)
        finally:
            if tmp_path is not None:
                os.unlink(tmp_path)
        return MIDIClip.from_pretty_midi(midi_data)


@register("pop2piano")
class Pop2Piano(AudioToMIDIModel):
    """Pop2Piano: generate a piano cover MIDI from pop audio (HuggingFace)."""

    CHECKPOINT = "sweetcocoa/pop2piano"

    def __init__(self, composer: str = "composer1") -> None:
        transformers = require("transformers", extra="transcription")
        self.composer = composer
        self._model = transformers.Pop2PianoForConditionalGeneration.from_pretrained(
            self.CHECKPOINT
        )
        self._processor = transformers.Pop2PianoProcessor.from_pretrained(
            self.CHECKPOINT
        )

    def generate(self, clip: AudioClip) -> MIDIClip:
        mono = clip.to_mono()
        inputs = self._processor(
            audio=mono.tensor.squeeze(0).numpy(),
            sampling_rate=mono.sample_rate,
            return_tensors="pt",
        )
        tokens = self._model.generate(
            input_features=inputs["input_features"], composer=self.composer
        )
        midi = self._processor.batch_decode(
            token_ids=tokens, feature_extractor_output=inputs
        )["pretty_midi_objects"][0]
        return MIDIClip.from_pretty_midi(midi)
