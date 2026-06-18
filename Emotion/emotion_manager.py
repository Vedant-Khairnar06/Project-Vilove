import json


class EmotionManager:

    def __init__(self):

        with open(
            "Memory/emotion_state.json",
            "r",
            encoding="utf-8"
        ) as file:

            self.emotions = json.load(
                file
            )

    def get_emotions(self):

        return self.emotions

    def increase(
        self,
        emotion,
        amount
    ):

        if emotion in self.emotions:

            self.emotions[emotion] += amount

            self.emotions[emotion] = max(
                0,
                min(
                    100,
                    self.emotions[emotion]
                )
            )

            self.save()
            
    def save(self):

        with open(
            "Memory/emotion_state.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.emotions,
                file,
                indent=4
            )

    def analyze_message(
        self,
        user_message
    ):

        text = user_message.lower()

    # ----------------
    # Affection
    # ----------------

        affection_words = [

            "thank you",
            "thanks",
            "good job",
            "love",
            "nice",
            "awesome",
            "great",
            "best"
        ]

        for word in affection_words:

            if word in text:

                self.increase(
                    "affection",
                    2
                )

                self.increase(
                    "happiness",
                    1
                )

    # ----------------
    # Curiosity
    # ----------------

        curiosity_words = [

            "code",
            "coding",
            "python",
            "project",
            "ai",
            "learn",
            "study"
        ]

        for word in curiosity_words:

            if word in text:

                self.increase(
                    "curiosity",
                    1
                )

    # ----------------
    # Energy
    # ----------------

        self.increase(
            "energy",
            -1
        )