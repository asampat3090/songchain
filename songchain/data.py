"""Core data objects: AudioClip and MIDIClip.

These wrap an audio or MIDI source and expose the ML representations
(waveform, spectrogram, piano roll, note sequence, ...) that music models
consume, so chains can pass clips between models without manual conversion.
"""

import numpy as np
import pretty_midi
import pypianoroll
import soundfile
import torch

from songchain.errors import require


class AudioClip:
    """An audio clip backed by a (channels x frames) float32 torch tensor."""

    def __init__(
        self, filepath: str = None, tensor: torch.Tensor = None, sample_rate: int = None
    ) -> None:
        """Load from a file path, or wrap an existing tensor.

        Args:
            filepath: Path to an audio file readable by libsndfile
                (.wav, .flac, .ogg, ...).
            tensor: (channels x frames) or (frames,) float tensor. Used when
                no filepath is given.
            sample_rate: Required when constructing from a tensor.
        """
        if filepath is not None:
            data, sample_rate = soundfile.read(filepath, dtype="float32")
            # soundfile returns (frames,) or (frames, channels)
            tensor = torch.from_numpy(np.atleast_2d(data.T).copy())
        elif tensor is None or sample_rate is None:
            raise ValueError("provide either filepath, or tensor and sample_rate")
        else:
            tensor = torch.as_tensor(tensor, dtype=torch.float32)
            if tensor.dim() == 1:
                tensor = tensor.unsqueeze(0)

        self.filepath = filepath
        self.tensor = tensor
        self.sample_rate = int(sample_rate)
        # spectrogram params
        self.n_fft = 2048
        self.hop_length = 512
        # mel spectrogram params
        self.n_mels = 128
        self.f_min = 0
        self.f_max = 8000

    @classmethod
    def from_tensor(cls, tensor: torch.Tensor, sample_rate: int) -> "AudioClip":
        return cls(tensor=tensor, sample_rate=sample_rate)

    @property
    def duration(self) -> float:
        """Duration in seconds."""
        return self.tensor.shape[1] / self.sample_rate

    @property
    def num_channels(self) -> int:
        return self.tensor.shape[0]

    @property
    def mono(self) -> bool:
        return self.num_channels == 1

    @property
    def waveform(self) -> torch.Tensor:
        """(channels x frames) float32 waveform."""
        return self.tensor

    @property
    def spectrogram(self) -> torch.Tensor:
        """Power spectrogram (channels x freq_bins x frames) via STFT."""
        window = torch.hann_window(self.n_fft)
        stft = torch.stft(
            self.tensor,
            n_fft=self.n_fft,
            hop_length=self.hop_length,
            window=window,
            return_complex=True,
        )
        return stft.abs().pow(2)

    @property
    def mel_spectrogram(self) -> torch.Tensor:
        """Mel-scaled power spectrogram (channels x n_mels x frames)."""
        librosa = require("librosa")
        mel = librosa.feature.melspectrogram(
            y=self.tensor.numpy(),
            sr=self.sample_rate,
            n_fft=self.n_fft,
            hop_length=self.hop_length,
            n_mels=self.n_mels,
            fmin=self.f_min,
            fmax=self.f_max,
        )
        return torch.from_numpy(mel)

    @property
    def encodec(self) -> torch.Tensor:
        """EnCodec discrete codes from audiocraft's MusicGen compression model.

        Requires the optional ``audiocraft`` dependency. Slow on first call
        (downloads and loads the model).
        """
        require("audiocraft", extra="generation")
        from audiocraft.models import MusicGen

        model = MusicGen.get_pretrained("small", device="cpu")
        wav = self.resample(model.sample_rate).to_mono().tensor
        wav = wav.unsqueeze(0)  # (batch x channels x frames)
        with torch.no_grad():
            codes, scale = model.compression_model.encode(wav)
        assert scale is None
        return codes

    def to_mono(self) -> "AudioClip":
        """Return a mono version of this clip (mean over channels)."""
        if self.mono:
            return self
        return AudioClip.from_tensor(
            self.tensor.mean(dim=0, keepdim=True), self.sample_rate
        )

    def resample(self, sample_rate: int) -> "AudioClip":
        """Return a copy resampled to ``sample_rate``."""
        if sample_rate == self.sample_rate:
            return self
        librosa = require("librosa")
        resampled = librosa.resample(
            self.tensor.numpy(),
            orig_sr=self.sample_rate,
            target_sr=sample_rate,
        )
        return AudioClip.from_tensor(torch.from_numpy(resampled), sample_rate)

    def slice(self, start: float, end: float) -> "AudioClip":
        """Return the [start, end) segment, in seconds."""
        i = int(start * self.sample_rate)
        j = int(end * self.sample_rate)
        return AudioClip.from_tensor(self.tensor[:, i:j], self.sample_rate)

    def save(self, filepath: str) -> str:
        """Write the clip to disk (format inferred from the extension)."""
        soundfile.write(filepath, self.tensor.numpy().T, self.sample_rate)
        return filepath

    def __repr__(self) -> str:
        return (
            f"AudioClip(duration={self.duration:.2f}s, "
            f"sample_rate={self.sample_rate}, channels={self.num_channels})"
        )


class MIDIClip:
    """A MIDI clip backed by a :class:`pretty_midi.PrettyMIDI` object."""

    def __init__(
        self, filepath: str = None, midi: pretty_midi.PrettyMIDI = None
    ) -> None:
        """Load from a .mid file path, or wrap an existing PrettyMIDI object."""
        if filepath is not None:
            midi = pretty_midi.PrettyMIDI(midi_file=filepath)
        elif midi is None:
            raise ValueError("provide either filepath or midi")
        self.filepath = filepath
        self.midi = midi

    @classmethod
    def from_pretty_midi(cls, midi: pretty_midi.PrettyMIDI) -> "MIDIClip":
        return cls(midi=midi)

    @classmethod
    def from_notes(
        cls, notes: list, duration: float = 0.5, velocity: int = 100, program: int = 0
    ) -> "MIDIClip":
        """Build a single-track clip from a sequence of note names or numbers.

        Args:
            notes: e.g. ``["C4", "E4", "G4"]`` or ``[60, 64, 67]``. Each entry
                may also be a (note, duration) tuple to vary note lengths.
            duration: Default duration of each note in seconds.
            velocity: MIDI velocity (0-127) for all notes.
            program: General MIDI program number for the track.
        """
        midi = pretty_midi.PrettyMIDI()
        instrument = pretty_midi.Instrument(program=program)
        time = 0.0
        for note in notes:
            note_duration = duration
            if isinstance(note, tuple):
                note, note_duration = note
            if isinstance(note, str):
                note = pretty_midi.note_name_to_number(note)
            instrument.notes.append(
                pretty_midi.Note(
                    velocity=velocity,
                    pitch=int(note),
                    start=time,
                    end=time + note_duration,
                )
            )
            time += note_duration
        midi.instruments.append(instrument)
        return cls(midi=midi)

    @property
    def duration(self) -> float:
        """Duration in seconds."""
        return self.midi.get_end_time()

    def _multitrack(self, resolution: int) -> pypianoroll.Multitrack:
        if self.filepath is not None:
            return pypianoroll.read(self.filepath, resolution=resolution)
        # pypianoroll.from_pretty_midi mis-handles clips shorter than two
        # beats, so roundtrip in-memory clips through a temp .mid file
        import os
        import tempfile

        fd, tmp_path = tempfile.mkstemp(suffix=".mid")
        os.close(fd)
        try:
            self.midi.write(tmp_path)
            return pypianoroll.read(tmp_path, resolution=resolution)
        finally:
            os.unlink(tmp_path)

    def pianoroll(
        self,
        resolution: int = 24,
        type: str = "binary",
        tensor_type: torch.dtype = torch.int64,
    ) -> torch.Tensor:
        """Piano roll representation of the first track (128 x time_steps).

        The piano roll is a matrix where rows are pitches and columns are time
        steps. Two forms are supported:

        1) ``binary``: entries in {0, 1} indicate whether a note sounds at a
           given step and pitch. Used by e.g. MidiNet and MuseGAN.
        2) ``velocity``: entries in [0, 127] carry the note velocity. Used by
           velocity-aware models such as Music Transformer.

        Args:
            resolution: Ticks per beat (default 24).
            type: "binary" or "velocity".
            tensor_type: dtype of the returned tensor.

        Returns:
            torch.Tensor of shape (128 x time_steps).
        """
        assert type in ["binary", "velocity"], "type must be binary or velocity"
        multitrack = self._multitrack(resolution)
        if type == "binary":
            multitrack.binarize()
        piano_roll = multitrack.tracks[0].pianoroll.astype(int)
        piano_roll = np.swapaxes(piano_roll, 0, 1)
        return torch.from_numpy(piano_roll).to(dtype=tensor_type)

    def notes(self, resolution: int = 24, type: str = "index") -> np.ndarray:
        """Monophonic note sequence per track (tracks x time_steps).

        At most one note per time step (the highest-amplitude pitch), useful
        for models that consume one note at a time (e.g. MelodyRNN, DeepBach,
        MusicVAE).

        Args:
            resolution: Ticks per beat (default 24).
            type: "index" for MIDI numbers (e.g. 64) or "note" for names
                (e.g. "E4").

        Returns:
            np.ndarray of shape (tracks x time_steps).
        """
        assert type in ["index", "note"], "type must be either index or note"
        multitrack = self._multitrack(resolution)
        result = []
        for track in multitrack.tracks:
            indices = track.pianoroll.argmax(axis=1)
            if type == "index":
                result.append(indices.tolist())
            else:
                result.append([pretty_midi.note_number_to_name(i) for i in indices])
        return np.array(result)

    def transpose(self, semitones: int) -> "MIDIClip":
        """Return a copy with every note shifted by ``semitones``."""
        midi = _copy_pretty_midi(self.midi)
        for instrument in midi.instruments:
            if instrument.is_drum:
                continue
            for note in instrument.notes:
                note.pitch = int(np.clip(note.pitch + semitones, 0, 127))
        return MIDIClip(midi=midi)

    def time_stretch(self, factor: float) -> "MIDIClip":
        """Return a copy with note times scaled by ``factor`` (2.0 = slower)."""
        midi = _copy_pretty_midi(self.midi)
        for instrument in midi.instruments:
            for note in instrument.notes:
                note.start *= factor
                note.end *= factor
        return MIDIClip(midi=midi)

    def synthesize(self, sample_rate: int = 44100, wave=np.sin) -> AudioClip:
        """Render to audio with pretty_midi's additive synthesizer."""
        waveform = self.midi.synthesize(fs=sample_rate, wave=wave)
        peak = np.abs(waveform).max()
        if peak > 0:
            waveform = waveform / peak
        tensor = torch.from_numpy(waveform.astype(np.float32)).unsqueeze(0)
        return AudioClip.from_tensor(tensor, sample_rate)

    def save(self, filepath: str) -> str:
        """Write the clip to a .mid file."""
        self.midi.write(filepath)
        return filepath

    def __repr__(self) -> str:
        return (
            f"MIDIClip(duration={self.duration:.2f}s, "
            f"tracks={len(self.midi.instruments)})"
        )


def _copy_pretty_midi(midi: pretty_midi.PrettyMIDI) -> pretty_midi.PrettyMIDI:
    """Deep-copy a PrettyMIDI object (notes only, metadata preserved)."""
    import copy

    return copy.deepcopy(midi)
