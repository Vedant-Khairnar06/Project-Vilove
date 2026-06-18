import random
import time
import threading

from TTS.text_to_speech import speak


class IdleManager:

    def __init__(
        self,
        brain,
        avatar
    ):

        self.brain = brain

        self.avatar = avatar

        self.running = False

        self.idle_messages = [

            "Master, don't forget to drink water.",

            "I wonder what you're working on today.",

            "Hehe, I'm still here.",

            "You seem busy today.",

            "Remember to take breaks while studying.",

            "I hope you're having a good day."
        ]

    def start(self):

        self.running = True

        threading.Thread(
            target=self.idle_loop,
            daemon=True
        ).start()

    def idle_loop(self):

        while self.running:

            print("Idle thread running...")

            wait_time = random.randint(
                10,
                20
            )

            time.sleep(
                wait_time
            )

            if (
                self.avatar.get_status().lower()
                != "idle"
            ):
                continue

            message = random.choice(
                self.idle_messages
            )

            print(
                "\n[IDLE]",
                message
            )

            self.avatar.set_emotion(
                "thinking"
            )
            print("Abt to speak")
            speak(
                message,
                self.avatar
            )
            print("Spoke")

            self.avatar.set_emotion(
                "idle"
            )