import pickle
import json
import numpy as np
from pathlib import Path

SEQUENCE_LENGTH = 50

OUTPUT_DIR = Path("model")
OUTPUT_DIR.mkdir(exist_ok=True)


def load_notes():

    with open(
        "notes.pkl",
        "rb"
    ) as file:

        notes = pickle.load(file)

    return notes


def create_vocab(notes):

    unique_notes = sorted(
        set(notes)
    )

    note_to_int = {
        note: number
        for number, note
        in enumerate(unique_notes)
    }

    int_to_note = {
        number: note
        for number, note
        in enumerate(unique_notes)
    }

    return (
        unique_notes,
        note_to_int,
        int_to_note
    )


def create_sequences(
    notes,
    note_to_int
):

    network_input = []
    network_output = []

    for i in range(
        len(notes)
        - SEQUENCE_LENGTH
    ):

        sequence_in = notes[
            i:i + SEQUENCE_LENGTH
        ]

        sequence_out = notes[
            i + SEQUENCE_LENGTH
        ]

        network_input.append(
            [
                note_to_int[n]
                for n in sequence_in
            ]
        )

        network_output.append(
            note_to_int[
                sequence_out
            ]
        )

    return (
        network_input,
        network_output
    )


def main():

    print(
        "\nLoading notes..."
    )

    notes = load_notes()

    print(
        f"Total Notes: "
        f"{len(notes)}"
    )

    (
        unique_notes,
        note_to_int,
        int_to_note
    ) = create_vocab(
        notes
    )

    print(
        f"Vocabulary Size: "
        f"{len(unique_notes)}"
    )

    (
        network_input,
        network_output
    ) = create_sequences(
        notes,
        note_to_int
    )

    X = np.array(
        network_input,
        dtype=np.int32
    )

    y = np.array(
        network_output,
        dtype=np.int32
    )

    np.save(
        OUTPUT_DIR /
        "X.npy",
        X
    )

    np.save(
        OUTPUT_DIR /
        "y.npy",
        y
    )

    with open(
        OUTPUT_DIR /
        "note_to_int.json",
        "w"
    ) as file:

        json.dump(
            note_to_int,
            file,
            indent=4
        )

    with open(
        OUTPUT_DIR /
        "int_to_note.json",
        "w"
    ) as file:

        json.dump(
            int_to_note,
            file,
            indent=4
        )

    print(
        "\nTraining dataset created."
    )

    print(
        f"X Shape: "
        f"{X.shape}"
    )

    print(
        f"y Shape: "
        f"{y.shape}"
    )


if __name__ == "__main__":

    main()