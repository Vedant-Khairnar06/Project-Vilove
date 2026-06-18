import json


class RelationshipManager:

    def __init__(self):

        self.file = (
            "Memory/relationship.json"
        )

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as file:

            self.data = json.load(
                file
            )

    def update_level(
        self,
        affection
    ):

        if affection <= 20:

            level = "Stranger"

        elif affection <= 40:

            level = "Acquaintance"

        elif affection <= 60:

            level = "Friend"

        elif affection <= 80:

            level = "Close Friend"

        else:

            level = "Companion"

        self.data["level"] = level

        self.save()

    def get_level(self):

        return self.data["level"]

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