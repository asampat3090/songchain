"""SongChain quickstart: build a short piece with built-in models only.

Run: python examples/quickstart.py
Writes quickstart_song.wav to the current directory.
"""

from songchain import Chain, PromptTemplate, concat
from songchain.models import Fade, MIDISynth, NoteSequence, Transpose

# A chain that turns chord variables into a rendered, faded audio phrase.
phrase_chain = Chain(
    [
        PromptTemplate("{root}4 {third}4 {fifth}4 {root}5:1.0"),
        NoteSequence(duration=0.25),
        Transpose(semitones=-12),
        MIDISynth(sample_rate=44100),
        Fade(fade_in=0.05, fade_out=0.3),
    ],
    name="phrase",
)

c_major = phrase_chain.run(root="C", third="E", fifth="G")
a_minor = phrase_chain.run(root="A", third="C", fifth="E")
f_major = phrase_chain.run(root="F", third="A", fifth="C")
g_major = phrase_chain.run(root="G", third="B", fifth="D")

song = concat([c_major, a_minor, f_major, g_major], crossfade=0.1)
song.save("quickstart_song.wav")
print(f"wrote quickstart_song.wav ({song.duration:.1f}s)")
