import pickle
from pathlib import Path

from music21 import converter
from music21 import instrument
from music21 import note
from music21 import chord

DATASET_PATH = Path(
    "dataset"
)

OUTPUT_FILE = "notes.pkl"


def extract_notes():

    notes = []

    midi_files = list(
        DATASET_PATH.rglob(
            "*.mid"
        )
    )

    midi_files.extend(
        DATASET_PATH.rglob(
            "*.midi"
        )
    )

    print(
        f"Found "
        f"{len(midi_files)} MIDI files"
    )

    for midi_file in midi_files:

        print(
            f"Processing:"
            f" {midi_file}"
        )

        try:

            midi = converter.parse(
                str(midi_file)
            )

            parts = (
                instrument
                .partitionByInstrument(
                    midi
                )
            )

            if parts:

                notes_to_parse = (
                    parts.parts[0]
                    .recurse()
                )

            else:

                notes_to_parse = (
                    midi
                    .flatten()
                    .notes
                )

            for element in notes_to_parse:

                if isinstance(
                    element,
                    note.Note
                ):

                    notes.append(
                        str(
                            element.pitch
                        )
                    )

                elif isinstance(
                    element,
                    chord.Chord
                ):

                    notes.append(
                        ".".join(
                            str(n)
                            for n in
                            element.normalOrder
                        )
                    )

        except Exception as error:

            print(
                f"Skipped:"
                f" {midi_file}"
            )

            print(error)

    return notes


def main():

    print(
        "\nStarting "
        "Preprocessing...\n"
    )

    notes = extract_notes()

    with open(
        OUTPUT_FILE,
        "wb"
    ) as file:

        pickle.dump(
            notes,
            file
        )

    print(
        "\nCompleted."
    )

    print(
        f"Total Notes:"
        f" {len(notes)}"
    )


if __name__ == "__main__":

    main()