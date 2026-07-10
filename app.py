from flask import (
    Flask,
    render_template,
    jsonify,
    request,
    send_file
)

from pathlib import Path

from model.generate import (
    generate_music_by_emotion
)

app = Flask(__name__)

GENERATED_DIR = Path(
    "generated_music"
)

GENERATED_DIR.mkdir(
    exist_ok=True
)


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/api/status")
def status():

    return jsonify(
        {
            "project":
            "NeuroComposer AI",

            "status":
            "running",

            "version":
            "1.0"
        }
    )


@app.route(
    "/api/generate",
    methods=["POST"]
)
def generate_music():

    try:

        data = (
            request.get_json()
            or {}
        )

        emotion = data.get(
            "emotion",
            "happy"
        )

        generated_notes, file_path = (
            generate_music_by_emotion(
                emotion
            )
        )

        return jsonify(
            {
                "success": True,

                "emotion":
                emotion,

                "generated_notes":
                len(
                    generated_notes
                ),

                "file":
                Path(
                    file_path
                ).name
            }
        )

    except Exception as error:

        return jsonify(
            {
                "success":
                False,

                "error":
                str(error)
            }
        ), 500


@app.route("/api/download")
def download_music():

    file_path = (
        GENERATED_DIR /
        "generated_song.mid"
    )

    if not file_path.exists():

        return jsonify(
            {
                "success":
                False,

                "error":
                "No generated file found."
            }
        ), 404

    return send_file(
        file_path,
        as_attachment=True
    )


@app.route("/api/stats")
def stats():

    midi_count = len(
        list(
            Path("dataset").rglob(
                "*.mid"
            )
        )
    )

    return jsonify(
        {
            "dataset_files":
            midi_count,

            "generated_folder":
            str(
                GENERATED_DIR
            )
        }
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )