"""Chains: compose prompts and models into music pipelines.

A chain is an ordered list of steps. Each step is callable and declares an
``input_modality`` and ``output_modality`` (models and PromptTemplates do
this out of the box). Modalities are validated at construction time so a
mis-wired pipeline fails before any model weights load.

Usage:
    >>> from songchain import Chain, PromptTemplate
    >>> from songchain.models import NoteSequence, Transpose, MIDISynth
    >>> chain = Chain([
    ...     PromptTemplate("{root}4 {third}4 {fifth}4"),
    ...     NoteSequence(duration=0.25),
    ...     Transpose(semitones=12),
    ...     MIDISynth(sample_rate=22050),
    ... ])
    >>> clip = chain.run(root="C", third="E", fifth="G")
"""

from songchain.errors import ChainValidationError
from songchain.models.base import Modality


class Chain:
    """A validated, sequential pipeline of prompts and music models."""

    def __init__(self, steps: list, name: str = None) -> None:
        if not steps:
            raise ChainValidationError("a chain needs at least one step")
        for step in steps:
            if not callable(step):
                raise ChainValidationError(f"step {step!r} is not callable")
        self.steps = list(steps)
        self.name = name or "chain"
        self._validate()

    def _validate(self) -> None:
        for i in range(len(self.steps) - 1):
            out = getattr(self.steps[i], "output_modality", Modality.ANY)
            into = getattr(self.steps[i + 1], "input_modality", Modality.ANY)
            if Modality.ANY in (out, into) or out == into:
                continue
            raise ChainValidationError(
                f"step {i} ({self.steps[i]!r}) outputs {out.value} but "
                f"step {i + 1} ({self.steps[i + 1]!r}) expects {into.value}"
            )

    @property
    def input_modality(self) -> Modality:
        return getattr(self.steps[0], "input_modality", Modality.ANY)

    @property
    def output_modality(self) -> Modality:
        return getattr(self.steps[-1], "output_modality", Modality.ANY)

    def run(self, x=None, verbose: bool = False, **kwargs):
        """Run the chain and return the final output.

        Pass a single positional input, or keyword arguments when the first
        step is a :class:`~songchain.prompts.PromptTemplate`.
        """
        if x is None and kwargs:
            x = kwargs
        for i, step in enumerate(self.steps):
            x = step(x)
            if verbose:
                print(f"[{self.name}] step {i} ({type(step).__name__}): {x!r}")
        return x

    def run_with_intermediates(self, x=None, **kwargs) -> list:
        """Run the chain and return the output of every step, in order."""
        if x is None and kwargs:
            x = kwargs
        outputs = []
        for step in self.steps:
            x = step(x)
            outputs.append(x)
        return outputs

    def __call__(self, x=None, **kwargs):
        return self.run(x, **kwargs)

    def __or__(self, other) -> "Chain":
        """Compose chains/steps with ``|``, LCEL-style."""
        other_steps = other.steps if isinstance(other, Chain) else [other]
        return Chain(self.steps + other_steps, name=self.name)

    def __len__(self) -> int:
        return len(self.steps)

    def __repr__(self) -> str:
        arrow = " -> ".join(type(s).__name__ for s in self.steps)
        return f"Chain({arrow})"
