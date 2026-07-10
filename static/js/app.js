document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadStats();

        setupGenerator();

    }
);

let generatedSongs = 0;

/* --------------------------
   Load Dataset Statistics
---------------------------*/

async function loadStats() {

    try {

        const response =
            await fetch(
                "/api/stats"
            );

        const data =
            await response.json();

        const datasetElement =
            document.getElementById(
                "dataset-files"
            );

        if (datasetElement) {

            datasetElement.textContent =
                data.dataset_files;
        }

    }

    catch (error) {

        console.error(
            error
        );

        const datasetElement =
            document.getElementById(
                "dataset-files"
            );

        if (datasetElement) {

            datasetElement.textContent =
                "Unavailable";
        }
    }
}

/* --------------------------
   Generate Music
---------------------------*/

function setupGenerator() {

    const button =
        document.getElementById(
            "generate-btn"
        );

    if (!button) return;

    button.addEventListener(
        "click",
        generateMusic
    );
}

async function generateMusic() {

    const emotion =
        document.getElementById(
            "emotion"
        ).value;

    const resultBox =
        document.getElementById(
            "result"
        );

    resultBox.innerHTML =
        "Generating music...";

    try {

        const response =
            await fetch(
                "/api/generate",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                        "application/json"
                    },

                    body: JSON.stringify(
                        {
                            emotion
                        }
                    )
                }
            );

        const data =
            await response.json();

        if (data.success) {

            generatedSongs++;

            updateSongCounter();

            resultBox.innerHTML =

                `
                <div class="success">

                    <h3>
                        Music Generated Successfully
                    </h3>

                    <br>

                    <p>
                        Emotion:
                        ${data.emotion}
                    </p>

                    <p>
                        Notes Generated:
                        ${data.generated_notes}
                    </p>

                    <p>
                        File:
                        ${data.file}
                    </p>

                </div>
                `;

        } else {

            resultBox.innerHTML =

                `
                <div class="error">

                    ${data.error}

                </div>
                `;
        }

    }

    catch (error) {

        console.error(
            error
        );

        resultBox.innerHTML =

            `
            <div class="error">

                Server Error

            </div>
            `;
    }
}

/* --------------------------
   Counter
---------------------------*/

function updateSongCounter() {

    const counter =
        document.getElementById(
            "generated-count"
        );

    if (counter) {

        counter.textContent =
            generatedSongs;
    }
}