"""Exceptions and optional-dependency helpers for songchain."""

import importlib


class SongChainError(Exception):
    """Base class for all songchain errors."""


class MissingDependencyError(SongChainError, ImportError):
    """Raised when an optional model backend is not installed."""


class ChainValidationError(SongChainError):
    """Raised when chain steps have incompatible modalities."""


class ScoreError(SongChainError):
    """Raised when a score file cannot be read, written or converted."""


def require(module: str, pip_name: str = None, extra: str = None):
    """Import an optional dependency or raise a helpful error.

    Args:
        module: Importable module name (e.g. "audiocraft").
        pip_name: Name to pip install if different from ``module``.
        extra: songchain extra that pulls this dependency in
            (e.g. "generation" -> ``pip install songchain[generation]``).

    Returns:
        The imported module.
    """
    try:
        return importlib.import_module(module)
    except ImportError as exc:
        pip_name = pip_name or module
        hint = f"pip install {pip_name}"
        if extra:
            hint += f" (or: pip install songchain[{extra}])"
        raise MissingDependencyError(
            f"The '{module}' package is required for this feature. "
            f"Install it with: {hint}"
        ) from exc
