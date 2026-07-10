EMOTIONS = {

    "happy": {

        "length": 400,
        "step": 0.4

    },

    "sad": {

        "length": 250,
        "step": 1.0

    },

    "calm": {

        "length": 300,
        "step": 0.8

    },

    "energetic": {

        "length": 500,
        "step": 0.25

    }
}


def get_emotion(
    emotion
):

    return EMOTIONS.get(
        emotion.lower(),
        EMOTIONS["happy"]
    )