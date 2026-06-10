import pytest
import torch

from songchain import AudioClip, MIDIClip, concat, concat_midi, loop, overlay


@pytest.fixture
def short_clip():
    return AudioClip.from_tensor(torch.ones(1, 800) * 0.5, 8000)


class TestConcat:
    def test_concat_durations_add(self, short_clip):
        result = concat([short_clip, short_clip, short_clip])
        assert result.duration == pytest.approx(0.3)

    def test_concat_empty_rejected(self):
        with pytest.raises(ValueError):
            concat([])

    def test_crossfade_shortens_result(self, short_clip):
        result = concat([short_clip, short_clip], crossfade=0.05)
        assert result.duration == pytest.approx(0.15)
        # crossfade of two equal constants stays constant
        assert torch.allclose(
            result.tensor, torch.full_like(result.tensor, 0.5), atol=1e-6
        )

    def test_concat_resamples_to_first(self, short_clip):
        other = AudioClip.from_tensor(torch.zeros(1, 400), 4000)
        result = concat([short_clip, other])
        assert result.sample_rate == 8000
        assert result.duration == pytest.approx(0.2)

    def test_concat_mixes_channel_counts(self, short_clip):
        stereo = AudioClip.from_tensor(torch.zeros(2, 800), 8000)
        result = concat([short_clip, stereo])
        assert result.num_channels == 2


class TestOverlay:
    def test_overlay_pads_to_longest(self, short_clip):
        longer = AudioClip.from_tensor(torch.zeros(1, 1600), 8000)
        result = overlay([short_clip, longer])
        assert result.duration == pytest.approx(0.2)

    def test_overlay_sums(self, short_clip):
        result = overlay([short_clip, short_clip], normalize=False)
        assert result.tensor.max() == pytest.approx(1.0)

    def test_overlay_normalizes_clipping(self, short_clip):
        result = overlay([short_clip, short_clip, short_clip])
        assert result.tensor.abs().max() <= 1.0


class TestLoop:
    def test_loop_repeats(self, short_clip):
        result = loop(short_clip, 4)
        assert result.duration == pytest.approx(0.4)

    def test_loop_rejects_zero(self, short_clip):
        with pytest.raises(ValueError):
            loop(short_clip, 0)


class TestConcatMIDI:
    def test_concat_midi_shifts_times(self):
        a = MIDIClip.from_notes(["C4"], duration=1.0)
        b = MIDIClip.from_notes(["E4"], duration=1.0)
        result = concat_midi([a, b])
        assert result.duration == pytest.approx(2.0)
        second_track_note = result.midi.instruments[1].notes[0]
        assert second_track_note.start == pytest.approx(1.0)

    def test_concat_midi_empty_rejected(self):
        with pytest.raises(ValueError):
            concat_midi([])

    def test_originals_untouched(self):
        a = MIDIClip.from_notes(["C4"], duration=1.0)
        b = MIDIClip.from_notes(["E4"], duration=1.0)
        concat_midi([a, b])
        assert b.midi.instruments[0].notes[0].start == 0.0
        assert len(a.midi.instruments) == 1
