import numpy as np
import pretty_midi
import pytest
import torch

from songchain import AudioClip, MIDIClip


class TestMIDIClip:
    def test_load_from_file(self, midi_clip, midi_path):
        assert midi_clip.filepath == midi_path
        assert isinstance(midi_clip.midi, pretty_midi.PrettyMIDI)
        assert midi_clip.duration == pytest.approx(44.21053)

    def test_requires_filepath_or_midi(self):
        with pytest.raises(ValueError):
            MIDIClip()

    def test_pianoroll_binary(self, midi_clip):
        result = midi_clip.pianoroll()
        assert result.shape == (128, 1680)  # default 24 ticks per beat
        assert result.max() == 1
        assert result.min() == 0
        assert torch.is_tensor(result)
        assert result.dtype == torch.int64

    def test_pianoroll_velocity(self, midi_clip):
        result = midi_clip.pianoroll(type="velocity")
        assert result.shape == (128, 1680)
        assert result.max() == 80
        assert result.min() == 0
        assert result.dtype == torch.int64

    def test_pianoroll_dtype_override(self, midi_clip):
        result = midi_clip.pianoroll(tensor_type=torch.float32)
        assert result.dtype == torch.float32

    def test_pianoroll_invalid_type(self, midi_clip):
        with pytest.raises(AssertionError):
            midi_clip.pianoroll(type="bogus")

    def test_notes_index(self, midi_clip):
        result = midi_clip.notes(type="index")
        assert result.shape == (1, 1680)
        assert result[0, 0] == 64
        assert isinstance(result, np.ndarray)

    def test_notes_note(self, midi_clip):
        result = midi_clip.notes(type="note")
        assert result.shape == (1, 1680)
        assert result[0, 0] == "E4"

    def test_notes_invalid_type(self, midi_clip):
        with pytest.raises(AssertionError):
            midi_clip.notes(type="bogus")

    def test_from_notes(self):
        clip = MIDIClip.from_notes(["C4", "E4", "G4"], duration=0.5)
        notes = clip.midi.instruments[0].notes
        assert [n.pitch for n in notes] == [60, 64, 67]
        assert clip.duration == pytest.approx(1.5)

    def test_from_notes_numbers_and_tuples(self):
        clip = MIDIClip.from_notes([60, ("E4", 1.0), 67], duration=0.5)
        notes = clip.midi.instruments[0].notes
        assert [n.pitch for n in notes] == [60, 64, 67]
        assert clip.duration == pytest.approx(2.0)

    def test_pianoroll_in_memory_clip(self, chord_clip):
        result = chord_clip.pianoroll()
        assert result.shape[0] == 128
        assert result.max() == 1

    def test_transpose(self, chord_clip):
        up = chord_clip.transpose(12)
        original = [n.pitch for n in chord_clip.midi.instruments[0].notes]
        shifted = [n.pitch for n in up.midi.instruments[0].notes]
        assert shifted == [p + 12 for p in original]

    def test_transpose_skips_drum_tracks(self, chord_clip):
        chord_clip.midi.instruments[0].is_drum = True
        result = chord_clip.transpose(12)
        assert [n.pitch for n in result.midi.instruments[0].notes] == [60, 64, 67]

    def test_transpose_clips_to_midi_range(self):
        clip = MIDIClip.from_notes([126])
        assert clip.transpose(12).midi.instruments[0].notes[0].pitch == 127

    def test_time_stretch(self, chord_clip):
        slower = chord_clip.time_stretch(2.0)
        assert slower.duration == pytest.approx(chord_clip.duration * 2)

    def test_synthesize(self, chord_clip):
        audio = chord_clip.synthesize(sample_rate=8000)
        assert isinstance(audio, AudioClip)
        assert audio.sample_rate == 8000
        assert audio.tensor.abs().max() <= 1.0
        assert audio.duration >= chord_clip.duration

    def test_save_roundtrip(self, chord_clip, tmp_path):
        path = chord_clip.save(str(tmp_path / "out.mid"))
        reloaded = MIDIClip(path)
        assert len(reloaded.midi.instruments[0].notes) == 3

    def test_repr(self, chord_clip):
        assert "MIDIClip" in repr(chord_clip)


class TestAudioClip:
    def test_load_from_file(self, audio_clip, wav_path):
        assert audio_clip.filepath == wav_path
        assert torch.is_tensor(audio_clip.tensor)
        assert audio_clip.sample_rate == 44100
        assert audio_clip.duration == 30.0
        assert audio_clip.mono is False
        assert audio_clip.waveform.shape == (2, 1323000)  # 30 * 44100

    def test_requires_filepath_or_tensor(self):
        with pytest.raises(ValueError):
            AudioClip()
        with pytest.raises(ValueError):
            AudioClip(tensor=torch.zeros(1, 10))  # missing sample_rate

    def test_from_tensor_1d(self):
        clip = AudioClip.from_tensor(torch.zeros(100), 100)
        assert clip.tensor.shape == (1, 100)
        assert clip.mono is True
        assert clip.duration == 1.0

    def test_spectrogram(self, tone_clip):
        spec = tone_clip.spectrogram
        # n_fft 2048, hop 512 -> 1025 freq bins, centered frames
        assert spec.shape == (1, 1025, 16)
        assert spec.min() >= 0  # power spectrogram
        # energy concentrated at 440 Hz bin
        bin_hz = tone_clip.sample_rate / tone_clip.n_fft
        assert spec[0].sum(dim=1).argmax() == pytest.approx(440 / bin_hz, abs=1)

    def test_mel_spectrogram(self, tone_clip):
        mel = tone_clip.mel_spectrogram
        assert mel.shape == (1, 128, 16)
        assert mel.min() >= 0

    def test_to_mono(self, audio_clip):
        mono = audio_clip.to_mono()
        assert mono.num_channels == 1
        assert mono.duration == audio_clip.duration
        # already-mono clips are returned as-is
        assert mono.to_mono() is mono

    def test_resample(self, tone_clip):
        resampled = tone_clip.resample(4000)
        assert resampled.sample_rate == 4000
        assert resampled.duration == pytest.approx(tone_clip.duration, abs=0.01)
        assert tone_clip.resample(tone_clip.sample_rate) is tone_clip

    def test_slice(self, tone_clip):
        segment = tone_clip.slice(0.25, 0.75)
        assert segment.duration == pytest.approx(0.5)

    def test_save_roundtrip(self, tone_clip, tmp_path):
        path = tone_clip.save(str(tmp_path / "tone.wav"))
        reloaded = AudioClip(path)
        assert reloaded.sample_rate == tone_clip.sample_rate
        assert reloaded.tensor.shape == tone_clip.tensor.shape
        assert torch.allclose(reloaded.tensor, tone_clip.tensor, atol=1e-4)

    def test_repr(self, tone_clip):
        assert "AudioClip" in repr(tone_clip)
