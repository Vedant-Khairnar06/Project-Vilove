class PNGRenderer:

    def __init__(self):

        self.current_emotion = "idle"

    def set_emotion(
        self,
        emotion
    ):

        self.current_emotion = emotion

    def get_emotion(self):

        return self.current_emotion