"""SongChain: chain together ML models for music, LangChain-style.

Top-level names are imported lazily so that lightweight subpackages such as
``songchain.score`` can be used without installing torch.
"""

from importlib import import_module

__version__ = "0.2.0"

_EXPORTS = {
    "AudioClip": "songchain.data",
    "Chain": "songchain.chains",
    "ChainValidationError": "songchain.errors",
    "MIDIClip": "songchain.data",
    "MissingDependencyError": "songchain.errors",
    "PromptTemplate": "songchain.prompts",
    "SongChainError": "songchain.errors",
    "concat": "songchain.compose",
    "concat_midi": "songchain.compose",
    "loop": "songchain.compose",
    "overlay": "songchain.compose",
}

__all__ = sorted(_EXPORTS)


def __getattr__(name):
    if name in _EXPORTS:
        value = getattr(import_module(_EXPORTS[name]), name)
        globals()[name] = value
        return value
    raise AttributeError(f"module 'songchain' has no attribute {name!r}")


def __dir__():
    return sorted(list(globals()) + __all__)
