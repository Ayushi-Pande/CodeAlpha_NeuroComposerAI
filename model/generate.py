import random
import pickle
from pathlib import Path

from music21 import note
from music21 import chord
from music21 import stream

try:
    from model.emotion_mapper import get_emotion
except ImportError:
    from emotion_mapper import get_emotion

OUTPUT_DIR = Path(
    "generated_music"
)

OUTPUT_DIR.mkdir(
    exist_ok=True
)


def load_notes():

    with open(
        "notes.pkl",
        "rb"
    ) as file:

        notes = pickle.load(
            file
        )

    return notes


def build_markov_chain(
    notes
):

    chain = {}

    for i in range(
        len(notes) - 1
    ):

        current_note = notes[i]

        next_note = notes[i + 1]

        if current_note not in chain:

            chain[
                current_note
            ] = []

        chain[
            current_note
        ].append(
            next_note
        )

    return chain


def generate_sequence(
    chain,
    start_note,
    length
):

    generated = [
        start_note
    ]

    current = start_note

    for _ in range(
        length
    ):

        if current not in chain:

            current = random.choice(
                list(
                    chain.keys()
                )
            )

        next_note = random.choice(
            chain[current]
        )

        generated.append(
            next_note
        )

        current = next_note

    return generated


def create_midi(
    prediction_output,
    filename="generated_song.mid"
):

    offset = 0

    output_notes = []

    for pattern in prediction_output:

        if (
            "." in pattern
            or pattern.isdigit()
        ):

            notes_in_chord = (
                pattern.split(".")
            )

            chord_notes = []

            for current_note in notes_in_chord:

                new_note = note.Note(
                    int(current_note)
                )

                new_note.offset = offset

                chord_notes.append(
                    new_note
                )

            new_chord = chord.Chord(
                chord_notes
            )

            output_notes.append(
                new_chord
            )

        else:

            new_note = note.Note(
                pattern
            )

            new_note.offset = offset

            output_notes.append(
                new_note
            )

        offset += 0.5

    midi_stream = stream.Stream(
        output_notes
    )

    output_path = (
        OUTPUT_DIR /
        filename
    )

    midi_stream.write(
        "midi",
        fp=str(output_path)
    )

    return str(output_path)


def generate_music_by_emotion(
    emotion="happy"
):

    notes = load_notes()

    config = get_emotion(
        emotion
    )

    chain = build_markov_chain(
        notes
    )

    start_note = random.choice(
        notes
    )

    generated = generate_sequence(
        chain,
        start_note,
        config["length"]
    )

    output_file = create_midi(
        generated
    )

    return (
        generated,
        output_file
    )


def main():

    print(
        "\nGenerating Music..."
    )

    generated, file_path = (
        generate_music_by_emotion(
            "happy"
        )
    )

    print(
        f"\nGenerated Notes: "
        f"{len(generated)}"
    )

    print(
        f"Saved: "
        f"{file_path}"
    )


if __name__ == "__main__":

    main()