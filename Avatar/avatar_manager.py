from Avatar.avatar_engine import (
    AvatarEngine
)


class AvatarManager:

    def __init__(self):

        self.engine = (
            AvatarEngine()
        )

    def set_emotion(
        self,
        emotion
    ):

        self.engine.set_emotion(
            emotion
        )

        print(
            f"[Avatar] {emotion}"
        )

    def get_emotion(self):

        return (
            self.engine.get_emotion()
        )

    def set_status(
        self,
        status
    ):

        self.engine.set_status(
            status
        )

    def get_status(self):

        return (
            self.engine.get_status()
        )