import pytest

from songchain import AudioClip, Chain, ChainValidationError, MIDIClip, PromptTemplate
from songchain.models import Gain, MIDISynth, NoteSequence, Transpose
from songchain.models.base import Modality


class TestChainValidation:
    def test_empty_chain_rejected(self):
        with pytest.raises(ChainValidationError):
            Chain([])

    def test_non_callable_step_rejected(self):
        with pytest.raises(ChainValidationError, match="not callable"):
            Chain(["not a step"])

    def test_incompatible_modalities_rejected(self):
        with pytest.raises(ChainValidationError, match="outputs midi"):
            Chain([NoteSequence(), Gain(db=3)])  # midi -> audio-effect

    def test_compatible_modalities_accepted(self):
        chain = Chain([NoteSequence(), Transpose(2), MIDISynth(8000)])
        assert chain.input_modality == Modality.TEXT
        assert chain.output_modality == Modality.AUDIO

    def test_plain_callables_pass_validation(self):
        chain = Chain([str.upper, NoteSequence()])
        assert len(chain) == 2


class TestChainRun:
    def test_text_to_audio_pipeline(self):
        chain = Chain(
            [
                NoteSequence(duration=0.25),
                Transpose(semitones=12),
                MIDISynth(sample_rate=8000),
                Gain(db=-6),
            ]
        )
        clip = chain.run("C4 E4 G4")
        assert isinstance(clip, AudioClip)
        assert clip.sample_rate == 8000

    def test_prompt_template_first_step_with_kwargs(self):
        chain = Chain(
            [
                PromptTemplate("{root}4 {third}4 {fifth}4"),
                NoteSequence(duration=0.5),
            ]
        )
        clip = chain.run(root="C", third="E", fifth="G")
        assert isinstance(clip, MIDIClip)
        notes = clip.midi.instruments[0].notes
        assert [n.pitch for n in notes] == [60, 64, 67]

    def test_callable_via_dunder_call(self):
        chain = Chain([NoteSequence()])
        assert isinstance(chain("C4"), MIDIClip)

    def test_run_with_intermediates(self):
        chain = Chain([NoteSequence(duration=0.5), MIDISynth(8000)])
        outputs = chain.run_with_intermediates("C4 E4")
        assert len(outputs) == 2
        assert isinstance(outputs[0], MIDIClip)
        assert isinstance(outputs[1], AudioClip)

    def test_run_with_intermediates_kwargs(self):
        chain = Chain([PromptTemplate("{note}4"), NoteSequence()])
        outputs = chain.run_with_intermediates(note="C")
        assert outputs[0] == "C4"

    def test_verbose_prints_steps(self, capsys):
        Chain([NoteSequence()], name="demo").run("C4", verbose=True)
        captured = capsys.readouterr()
        assert "[demo] step 0" in captured.out

    def test_pipe_operator_composition(self):
        chain = Chain([NoteSequence(duration=0.25)]) | MIDISynth(8000)
        assert len(chain) == 2
        assert isinstance(chain.run("C4"), AudioClip)

    def test_pipe_operator_chain_with_chain(self):
        a = Chain([NoteSequence()])
        b = Chain([Transpose(5), MIDISynth(8000)])
        merged = a | b
        assert len(merged) == 3
        assert isinstance(merged.run("C4"), AudioClip)

    def test_pipe_validates(self):
        with pytest.raises(ChainValidationError):
            Chain([NoteSequence()]) | Gain(db=1)

    def test_repr(self):
        chain = Chain([NoteSequence(), MIDISynth()])
        assert repr(chain) == "Chain(NoteSequence -> MIDISynth)"
