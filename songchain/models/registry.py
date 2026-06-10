"""Model registry: look up model classes by name, LangChain-style."""

_REGISTRY = {}


def register(name: str):
    """Class decorator that registers a model under ``name``."""

    def decorator(cls):
        _REGISTRY[name] = cls
        return cls

    return decorator


def get_model(name: str, **kwargs):
    """Instantiate a registered model by name.

    >>> model = get_model("transpose", semitones=5)
    """
    if name not in _REGISTRY:
        available = ", ".join(sorted(_REGISTRY))
        raise KeyError(f"unknown model '{name}'. Available: {available}")
    return _REGISTRY[name](**kwargs)


def list_models() -> list:
    """Names of all registered models."""
    return sorted(_REGISTRY)
