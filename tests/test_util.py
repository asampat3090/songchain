import pytest
import torch

from songchain import AudioClip
from songchain.errors import MissingDependencyError, require
from songchain.util import (
    get_bip_bip,
    plot_specgram_from_waveform,
    plot_spectrogram,
    plot_waveform,
    split_audio_and_save,
)


class TestRequire:
    def test_returns_module(self):
        import math

        assert require("math") is math

    def test_missing_module_raises_with_hint(self):
        with pytest.raises(MissingDependencyError, match="pip install nope2000"):
            require("nope2000")

    def test_extra_in_hint(self):
        with pytest.raises(MissingDependencyError, match=r"songchain\[generation\]"):
            require("nope2000", extra="generation")


class TestGetBipBip:
    def test_shape_and_envelope(self):
        wav = get_bip_bip(duration=0.5, sample_rate=8000)
        assert wav.shape == (1, 4000)
        assert wav[0, 0] == 0  # starts in the silent half of the envelope
        assert wav.abs().max() > 0


class TestSplitAudioAndSave:
    def test_splits_wavs_into_chunks(self, tmp_path):
        # two 3-second tones
        for name in ("a.wav", "b.wav"):
            tone = AudioClip.from_tensor(torch.zeros(1, 3 * 8000), 8000)
            tone.save(str(tmp_path / name))
        (tmp_path / "notes.txt").write_text("ignore me")

        written = split_audio_and_save(2, str(tmp_path), "test description")

        # 3s songs in 2s chunks -> 2 chunks per song
        assert len(written) == 4
        output_dir = tmp_path / "output"
        assert (output_dir / "000_000.wav").exists()
        assert (output_dir / "000_001.txt").read_text() == "test description"
        # final chunk is the 1s remainder
        last = AudioClip(str(output_dir / "000_001.wav"))
        assert last.duration == pytest.approx(1.0)

    def test_skips_undecodable_files(self, tmp_path, capsys):
        (tmp_path / "broken.wav").write_bytes(b"not audio")
        written = split_audio_and_save(2, str(tmp_path), "desc")
        assert written == []
        assert "skipping" in capsys.readouterr().out


class TestPlots:
    def test_plot_waveform(self, tone_clip):
        plot_waveform(tone_clip.waveform, tone_clip.sample_rate)

    def test_plot_waveform_stereo(self):
        stereo = torch.zeros(2, 1000)
        plot_waveform(stereo, 8000)

    def test_plot_specgram_from_waveform(self, tone_clip):
        plot_specgram_from_waveform(tone_clip.waveform, tone_clip.sample_rate)

    def test_plot_specgram_stereo(self):
        plot_specgram_from_waveform(torch.rand(2, 8000), 8000)

    def test_plot_spectrogram(self, tone_clip):
        plot_spectrogram(tone_clip.spectrogram[0], title="test", xmax=10)

    def teardown_method(self):
        import matplotlib.pyplot as plt

        plt.close("all")
