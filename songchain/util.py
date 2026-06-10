"""Audio utilities: dataset preparation and visualization."""

import math
import os

import torch
from tqdm import tqdm

from songchain.errors import require


def get_bip_bip(
    bip_duration=0.125, frequency=440, duration=0.5, sample_rate=32000, device="cpu"
):
    """Generate a series of bips at the given frequency (1 x frames)."""
    t = (
        torch.arange(int(duration * sample_rate), device=device, dtype=torch.float)
        / sample_rate
    )
    wav = torch.cos(2 * math.pi * frequency * t)[None]
    tp = (t % (2 * bip_duration)) / (2 * bip_duration)
    envelope = (tp >= 0.5).float()
    return wav * envelope


def split_audio_and_save(
    chunk_size: int, songs_path: str, description: str, output_dir: str = "output"
) -> list:
    """Split a folder of songs into fixed-size chunks with text descriptions.

    Writes ``III_JJJ.wav`` / ``III_JJJ.txt`` pairs (song index, chunk index)
    into ``songs_path/output_dir`` — the layout audiocraft-style fine-tuning
    datasets expect. The final chunk of each song may be shorter than
    ``chunk_size``.

    Args:
        chunk_size: Chunk length in seconds.
        songs_path: Directory of .mp3/.wav source files.
        description: Text description saved alongside every chunk.
        output_dir: Subdirectory of ``songs_path`` to write into.

    Returns:
        Paths of the chunk .wav files written.
    """
    pydub = require("pydub")

    input_songs = sorted(os.listdir(songs_path))
    output_path = os.path.join(songs_path, output_dir)
    os.makedirs(output_path, exist_ok=True)

    written = []
    for i, input_song in enumerate(tqdm(input_songs)):
        extension = os.path.splitext(input_song)[1].lower()
        if extension not in (".mp3", ".wav"):
            continue
        input_song_path = os.path.join(songs_path, input_song)
        try:
            song = pydub.AudioSegment.from_file(input_song_path)
        except Exception:
            print(f'skipping "{input_song}" since it cannot be decoded')
            continue
        for j, start_ms in enumerate(range(0, len(song), chunk_size * 1000)):
            end_ms = min(start_ms + chunk_size * 1000, len(song))
            chunk_name = f"{i:03d}_{j:03d}"
            wav_path = os.path.join(output_path, chunk_name + ".wav")
            song[start_ms:end_ms].export(wav_path, format="wav")
            with open(os.path.join(output_path, chunk_name + ".txt"), "w") as f:
                f.write(description)
            written.append(wav_path)
    return written


def plot_waveform(waveform, sample_rate) -> None:
    """Plot a (channels x frames) waveform tensor against time."""
    plt = require("matplotlib.pyplot", pip_name="matplotlib")
    waveform = waveform.numpy()

    num_channels, num_frames = waveform.shape
    time_axis = torch.arange(0, num_frames) / sample_rate

    figure, axes = plt.subplots(num_channels, 1)
    if num_channels == 1:
        axes = [axes]
    for c in range(num_channels):
        axes[c].plot(time_axis, waveform[c], linewidth=1)
        axes[c].grid(True)
        if num_channels > 1:
            axes[c].set_ylabel(f"Channel {c + 1}")
    figure.suptitle("waveform")
    plt.show(block=False)


def plot_specgram_from_waveform(waveform, sample_rate, title="Spectrogram") -> None:
    """Plot a spectrogram per channel from a (channels x frames) waveform."""
    plt = require("matplotlib.pyplot", pip_name="matplotlib")
    waveform = waveform.numpy()

    num_channels, _ = waveform.shape
    figure, axes = plt.subplots(num_channels, 1)
    if num_channels == 1:
        axes = [axes]
    for c in range(num_channels):
        axes[c].specgram(waveform[c], Fs=sample_rate)
        if num_channels > 1:
            axes[c].set_ylabel(f"Channel {c + 1}")
    figure.suptitle(title)
    plt.show(block=False)


def plot_spectrogram(
    spec, title=None, ylabel="freq_bin", aspect="auto", xmax=None
) -> None:
    """Plot a precomputed power spectrogram (freq_bins x frames) in dB."""
    plt = require("matplotlib.pyplot", pip_name="matplotlib")
    librosa = require("librosa")

    fig, axs = plt.subplots(1, 1)
    axs.set_title(title or "Spectrogram (db)")
    axs.set_ylabel(ylabel)
    axs.set_xlabel("frame")
    spec = spec.numpy() if isinstance(spec, torch.Tensor) else spec
    im = axs.imshow(librosa.power_to_db(spec), origin="lower", aspect=aspect)
    if xmax:
        axs.set_xlim((0, xmax))
    fig.colorbar(im, ax=axs)
    plt.show(block=False)
