from music21 import stream
from music21 import note
import os

os.makedirs(
    "dataset/classical",
    exist_ok=True
)

for i in range(20):

    melody = stream.Stream()

    notes = [
        "C4",
        "E4",
        "G4",
        "C5",
        "G4",
        "E4"
    ]

    for n in notes:

        melody.append(
            note.Note(n)
        )

    melody.write(
        "midi",
        fp=f"dataset/classical/test_{i}.mid"
    )

print(
    "20 MIDI files created."
)
