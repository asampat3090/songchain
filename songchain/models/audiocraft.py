"""Adapters for Meta's audiocraft models (MusicGen, AudioGen).

These require the optional ``audiocraft`` dependency:
``pip install songchain[generation]``.
"""

import torch

from songchain.data import AudioClip
from songchain.errors import require
from songchain.models.base import TextToAudioModel
from songchain.models.registry import register


@register("musicgen")
class MusicGen(TextToAudioModel):
    """Text-to-music generation with Meta's MusicGen.

    Args:
        size: Pretrained checkpoint: "small", "medium", "large" or "melody".
        duration: Length of generated audio in seconds.
        device: Torch device ("cpu", "cuda", ...). Defaults to cpu.
    """

    def __init__(
        self, size: str = "small", duration: float = 8.0, device: str = "cpu"
    ) -> None:
        require("audiocraft", extra="generation")
        from audiocraft.models import MusicGen as _MusicGen

        self.duration = duration
        self._model = _MusicGen.get_pretrained(size, device=device)
        self._model.set_generation_params(duration=duration)

    @property
    def sample_rate(self) -> int:
        return self._model.sample_rate

    def generate(self, prompt: str, melody: AudioClip = None) -> AudioClip:
        """Generate audio from a text prompt, optionally melody-conditioned."""
        with torch.no_grad():
            if melody is not None:
                melody = melody.resample(self.sample_rate)
                wav = self._model.generate_with_chroma(
                    [prompt], melody.tensor.unsqueeze(0), self.sample_rate
                )
            else:
                wav = self._model.generate([prompt])
        return AudioClip.from_tensor(wav[0].cpu(), self.sample_rate)


@register("audiogen")
class AudioGen(TextToAudioModel):
    """Text-to-sound-effect generation with Meta's AudioGen."""

    def __init__(
        self, size: str = "medium", duration: float = 5.0, device: str = "cpu"
    ) -> None:
        require("audiocraft", extra="generation")
        from audiocraft.models import AudioGen as _AudioGen

        self.duration = duration
        self._model = _AudioGen.get_pretrained(
            f"facebook/audiogen-{size}", device=device
        )
        self._model.set_generation_params(duration=duration)

    @property
    def sample_rate(self) -> int:
        return self._model.sample_rate

    def generate(self, prompt: str) -> AudioClip:
        with torch.no_grad():
            wav = self._model.generate([prompt])
        return AudioClip.from_tensor(wav[0].cpu(), self.sample_rate)
