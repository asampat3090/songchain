"""SongChain: chain together ML models for music, LangChain-style."""

from songchain.chains import Chain
from songchain.compose import concat, concat_midi, loop, overlay
from songchain.data import AudioClip, MIDIClip
from songchain.errors import (
    ChainValidationError,
    MissingDependencyError,
    SongChainError,
)
from songchain.prompts import PromptTemplate

__version__ = "0.2.0"

__all__ = [
    "AudioClip",
    "Chain",
    "ChainValidationError",
    "MIDIClip",
    "MissingDependencyError",
    "PromptTemplate",
    "SongChainError",
    "concat",
    "concat_midi",
    "loop",
    "overlay",
]
