import pyttsx3
import threading
import time


# ----------------------------------
# TALKING ANIMATION
# ----------------------------------

def animate_talking(
    avatar,
    stop_event
):

    while not stop_event.is_set():

        avatar.set_emotion(
            "talking"
        )

        time.sleep(
            0.15
        )

        if stop_event.is_set():

            break

        avatar.set_emotion(
            "talking2"
        )

        time.sleep(
            0.15
        )


# ----------------------------------
# SPEAK FUNCTION
# ----------------------------------

def speak(
    text,
    avatar=None
):
    
    avatar.set_status(
        "Speaking"
    )

    print(
        "TTS:",
        text
    )

    # Create a fresh engine each time

    engine = pyttsx3.init()

    voices = engine.getProperty(
        "voices"
    )

    engine.setProperty(
        "voice",
        voices[2].id
    )

    engine.setProperty(
        "rate",
        160
    )

    engine.setProperty(
        "volume",
        1.0
    )

    stop_event = (
        threading.Event()
    )

    animation_thread = None

    # Start mouth animation

    if avatar:

        animation_thread = (
            threading.Thread(
                target=animate_talking,
                args=(
                    avatar,
                    stop_event
                ),
                daemon=True
            )
        )

        animation_thread.start()

    try:

        engine.say(
            text
        )

        engine.runAndWait()

    except Exception as error:

        print(
            "TTS ERROR:",
            error
        )

    finally:

        engine.stop()

    # Stop mouth animation

    stop_event.set()

    if animation_thread:

        animation_thread.join()

    # Return to idle

    if avatar:

        avatar.set_emotion(
            "idle"
        )

    avatar.set_status(
        "Idle"
    )