import pytest

from songchain import PromptTemplate
from songchain.models.base import Modality


class TestPromptTemplate:
    def test_format(self):
        prompt = PromptTemplate("{genre} beat, {bpm} BPM")
        assert prompt.format(genre="lofi", bpm=80) == "lofi beat, 80 BPM"

    def test_variables_extracted(self):
        prompt = PromptTemplate("{a} and {b} and {a}")
        assert prompt.variables == ["a", "b"]

    def test_missing_variable_raises(self):
        prompt = PromptTemplate("{genre} beat")
        with pytest.raises(KeyError, match="genre"):
            prompt.format()

    def test_call_with_dict(self):
        prompt = PromptTemplate("{x}-{y}")
        assert prompt({"x": 1, "y": 2}) == "1-2"

    def test_call_kwargs_override_dict(self):
        prompt = PromptTemplate("{x}")
        assert prompt({"x": 1}, x=2) == "2"

    def test_modalities(self):
        prompt = PromptTemplate("hi")
        assert prompt.input_modality == Modality.PARAMS
        assert prompt.output_modality == Modality.TEXT

    def test_repr(self):
        assert "PromptTemplate" in repr(PromptTemplate("{a}"))
