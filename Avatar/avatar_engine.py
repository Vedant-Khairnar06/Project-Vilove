from Avatar.Renders.png_renderer import (
    PNGRenderer
)


class AvatarEngine:

    def __init__(self):

        self.renderer = (
            PNGRenderer()
        )

        self.current_status = (
            "Idle"
        )

    def set_emotion(
        self,
        emotion
    ):

        self.renderer.set_emotion(
            emotion
        )

    def get_emotion(self):

        return (
            self.renderer.get_emotion()
        )

    def set_status(
        self,
        status
    ):

        self.current_status = status

    def get_status(self):

        return self.current_status