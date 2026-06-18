import json


class ConversationManager:

    def __init__(self):

        self.file = (
            "Memory/conversation_summary.json"
        )

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as file:

            self.data = json.load(
                file
            )

    def add_topic(
        self,
        topic
    ):
    
        if (
            topic
            not in self.data[
                "recent_topics"
            ]
        ):
    
            self.data[
                "recent_topics"
            ].append(
                topic
            )
    
            self.data[
                "recent_topics"
            ] = (
                self.data[
                    "recent_topics"
                ][-20:]
            )
    
            self.save()

    def get_topics(self):

        return self.data[
            "recent_topics"
        ]

    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.data,
                file,
                indent=4
            )

    def detect_topic(
        self,
        user_message
    ):

        text = user_message.lower()

        topic_rules = {

            "project miku":
            "Project Miku Development",

            "vilove":
            "Vilove Development",

            "japanese":
            "Japanese Learning",

            "jlpt":
            "Japanese Learning",

            "pilot":
            "Pilot Career",

            "flying":
            "Pilot Career",

            "python":
            "Python Programming",

            "ai":
            "Artificial Intelligence",

            "machine learning":
            "Artificial Intelligence",

            "anime":
            "Anime",

            "naruto":
            "Anime"
        }

        for keyword, topic in (
            topic_rules.items()
        ):

            if keyword in text:

                self.add_topic(
                    topic
                )