"""Temporal composition: stitch clips together into larger pieces.

Chaining for music is not just model-to-model — outputs are arranged in
time. These functions concatenate, layer, and loop clips to build full
tracks from generated segments.
"""

import torch

from songchain.data import AudioClip, MIDIClip, _copy_pretty_midi


def _align(clips: list) -> list:
    """Resample/upmix clips to match the first clip's format."""
    if not clips:
        raise ValueError("need at least one clip")
    sample_rate = clips[0].sample_rate
    channels = max(c.num_channels for c in clips)
    aligned = []
    for clip in clips:
        clip = clip.resample(sample_rate)
        tensor = clip.tensor
        if clip.num_channels < channels:
            tensor = tensor.expand(channels, -1).contiguous()
        aligned.append(AudioClip.from_tensor(tensor, sample_rate))
    return aligned


def concat(clips: list, crossfade: float = 0.0) -> AudioClip:
    """Join audio clips end-to-end, with an optional linear crossfade.

    Args:
        clips: AudioClips to join, in order.
        crossfade: Overlap between consecutive clips, in seconds.
    """
    clips = _align(clips)
    sample_rate = clips[0].sample_rate
    fade_frames = int(crossfade * sample_rate)

    result = clips[0].tensor
    for clip in clips[1:]:
        tensor = clip.tensor
        overlap = min(fade_frames, result.shape[1], tensor.shape[1])
        if overlap > 0:
            ramp = torch.linspace(0, 1, overlap)
            mixed = result[:, -overlap:] * (1 - ramp) + tensor[:, :overlap] * ramp
            result = torch.cat(
                [result[:, :-overlap], mixed, tensor[:, overlap:]], dim=1
            )
        else:
            result = torch.cat([result, tensor], dim=1)
    return AudioClip.from_tensor(result, sample_rate)


def overlay(clips: list, normalize: bool = True) -> AudioClip:
    """Layer audio clips on top of each other (sum, padded to the longest).

    Args:
        clips: AudioClips to mix.
        normalize: Rescale so the mix peaks at 1.0 if it would clip.
    """
    clips = _align(clips)
    sample_rate = clips[0].sample_rate
    frames = max(c.tensor.shape[1] for c in clips)
    channels = clips[0].num_channels

    result = torch.zeros(channels, frames)
    for clip in clips:
        result[:, : clip.tensor.shape[1]] += clip.tensor
    peak = result.abs().max()
    if normalize and peak > 1.0:
        result = result / peak
    return AudioClip.from_tensor(result, sample_rate)


def loop(clip: AudioClip, times: int) -> AudioClip:
    """Repeat a clip back-to-back ``times`` times."""
    if times < 1:
        raise ValueError("times must be >= 1")
    return concat([clip] * times)


def concat_midi(clips: list) -> MIDIClip:
    """Join MIDI clips end-to-end by shifting note times.

    Each clip's instruments are appended as separate tracks with their note
    times offset by the running duration of the clips before them.
    """
    if not clips:
        raise ValueError("need at least one clip")
    result = _copy_pretty_midi(clips[0].midi)
    offset = clips[0].duration
    for clip in clips[1:]:
        shifted = _copy_pretty_midi(clip.midi)
        for instrument in shifted.instruments:
            for note in instrument.notes:
                note.start += offset
                note.end += offset
            result.instruments.append(instrument)
        offset += clip.duration
    return MIDIClip(midi=result)
