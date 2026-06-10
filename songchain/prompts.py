"""Prompt templates for text-conditioned music models."""

import string

from songchain.models.base import Modality


class PromptTemplate:
    """A format-string template that renders model prompts from variables.

    Usage:
        >>> prompt = PromptTemplate("{genre} beat, {bpm} BPM, {mood} mood")
        >>> prompt(genre="lofi", bpm=80, mood="chill")
        'lofi beat, 80 BPM, chill mood'

    A PromptTemplate is a valid first step of a :class:`songchain.Chain` —
    it consumes a dict of variables and produces text.
    """

    input_modality = Modality.PARAMS
    output_modality = Modality.TEXT

    def __init__(self, template: str) -> None:
        self.template = template
        self.variables = sorted(
            {name for _, name, _, _ in string.Formatter().parse(template) if name}
        )

    def format(self, **kwargs) -> str:
        missing = set(self.variables) - set(kwargs)
        if missing:
            raise KeyError(f"missing template variables: {', '.join(sorted(missing))}")
        return self.template.format(**kwargs)

    def __call__(self, variables=None, **kwargs) -> str:
        if variables:
            kwargs = {**variables, **kwargs}
        return self.format(**kwargs)

    def __repr__(self) -> str:
        return f"PromptTemplate({self.template!r})"
