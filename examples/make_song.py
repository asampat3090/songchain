"""End-to-end SongChain example: compose a complete short song.

Builds a four-chord lo-fi piece (C - Am - F - G) from nothing but built-in
models — no pretrained weights, no GPU — and writes both the rendered audio
and the underlying MIDI:

    melody chain: PromptTemplate -> NoteSequence -> MIDISynth -> Fade
    bass chain:   PromptTemplate -> NoteSequence -> Transpose -> MIDISynth
    arrangement:  overlay(melody, bass) per bar -> concat bars -> loop -> fade

Run: python examples/make_song.py
Writes song.wav and song.mid to the current directory.
"""

from songchain import Chain, PromptTemplate, concat, concat_midi, loop, overlay
from songchain.models import Fade, MIDISynth, NoteSequence, Transpose

SAMPLE_RATE = 22050

# One bar per chord: eight sixteenth-note arpeggio over root-third-fifth.
MELODY_BAR = (
    "{root}5:0.25 {third}5:0.25 {fifth}5:0.25 {third}5:0.25 "
    "{root}5:0.25 {fifth}5:0.25 {third}5:0.25 {root}5:0.25"
)
BASS_BAR = "{root}3:1.0 {root}3:1.0"

PROGRESSION = [
    {"root": "C", "third": "E", "fifth": "G"},  # C major
    {"root": "A", "third": "C", "fifth": "E"},  # A minor
    {"root": "F", "third": "A", "fifth": "C"},  # F major
    {"root": "G", "third": "B", "fifth": "D"},  # G major
]


def make_song(output_dir: str = ".", verses: int = 2):
    """Compose the song and write song.wav + song.mid into ``output_dir``.

    Returns:
        (wav_path, mid_path, audio_clip) for inspection.
    """
    melody_midi = Chain(
        [PromptTemplate(MELODY_BAR), NoteSequence()],
        name="melody",
    )
    bass_midi = Chain(
        [PromptTemplate(BASS_BAR), NoteSequence(), Transpose(semitones=-12)],
        name="bass",
    )
    synth = MIDISynth(sample_rate=SAMPLE_RATE)

    bars = []
    melody_clips = []
    for chord in PROGRESSION:
        melody = melody_midi.run(**chord)
        bass = bass_midi.run(**chord)
        melody_clips.append(melody)
        bar = overlay([synth(melody), synth(bass)])
        # trim the synth's decay tail so bars sit back-to-back in time
        bars.append(bar.slice(0, 2.0))

    verse = concat(bars, crossfade=0.05)
    song = loop(verse, verses)
    song = Fade(fade_in=0.1, fade_out=1.0)(song)

    wav_path = f"{output_dir}/song.wav"
    mid_path = f"{output_dir}/song.mid"
    song.save(wav_path)
    concat_midi(melody_clips * verses).save(mid_path)
    return wav_path, mid_path, song


if __name__ == "__main__":
    wav, mid, clip = make_song()
    print(f"wrote {wav} ({clip.duration:.1f}s) and {mid}")
