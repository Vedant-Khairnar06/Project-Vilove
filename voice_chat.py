import threading
import time

from Brain.Miku_brain import MikuBrain

from Voice.speech_to_text import (
    record_audio,
    transcribe_audio
)

from Actions.action_manager import (
    ActionManager
)

from Skills.skill_manager import (
    SkillManager
)

from TTS.text_to_speech import speak

from Avatar.avatar_manager import (
    AvatarManager
)

from Idle.idle_manager import (
    IdleManager
)

from UI.miku_window import (
    MikuWindow
)


# ----------------------------------
# CREATE SYSTEMS
# ----------------------------------

brain = MikuBrain()

actions = ActionManager()

skills = SkillManager()

avatar = AvatarManager()

idle_manager = IdleManager(
    brain,
    avatar
)



idle_manager.start()

# ----------------------------------
# VOICE ASSISTANT LOOP
# ----------------------------------

def talk_to_vilove():

    # --------------------------
    # LISTENING
    # --------------------------

    avatar.set_emotion(
        "idle"
    )

    avatar.set_status(
        "Listening"
    )

    print(
        "\nSpeak to Miku...\n"
    )

    record_audio()

    user_input = transcribe_audio()

    if not user_input.strip():

        avatar.set_status(
            "Idle"
        )

        return

    print(
        "\nYou Said:",
        user_input
    )

    # --------------------------
    # THINKING
    # --------------------------

    avatar.set_emotion(
        "thinking"
    )

    avatar.set_status(
        "Thinking"
    )

    action_found = False
    skill_found = False

    action_found, response = (
        actions.execute(
            user_input
        )
    )

    if not action_found:

        skill_found, response = (
            skills.execute(
                user_input
            )
        )

    if (
        not action_found
        and not skill_found
    ):

        response = (
            brain.generate_response(
                user_input
            )
        )

    avatar.set_emotion(
        "happy"
    )

    avatar.set_status(
        "Speaking"
    )

    print(
        "\nMiku:",
        response
    )

    speak(
        response,
        avatar
    )

    avatar.set_emotion(
        "idle"
    )

    avatar.set_status(
        "Idle"
    )

window = MikuWindow(
    avatar,
    talk_to_vilove
)

def voice_loop():

    while True:

        if (
            avatar.get_status().lower()
            == "speaking"
        ):
            time.sleep(0.5)
            continue

        # --------------------------
        # LISTENING
        # --------------------------

        avatar.set_emotion(
            "idle"
        )

        avatar.set_status(
            "Listening"
        )

        print(
            "\nSpeak to Miku...\n"
        )

        record_audio()

        user_input = transcribe_audio()

        if not user_input.strip():

            continue

        print(
            "\nYou Said:",
            user_input
        )

        # --------------------------
        # THINKING
        # --------------------------

        avatar.set_emotion(
            "thinking"
        )

        avatar.set_status(
            "Thinking"
        )

        action_found = False
        skill_found = False

        # --------------------------
        # ACTIONS
        # --------------------------

        action_found, response = (
            actions.execute(
                user_input
            )
        )

        # --------------------------
        # SKILLS
        # --------------------------

        if not action_found:

            skill_found, response = (
                skills.execute(
                    user_input
                )
            )

        # --------------------------
        # BRAIN
        # --------------------------

        if (
            not action_found
            and not skill_found
        ):

            response = (
                brain.generate_response(
                    user_input
                )
            )

        # --------------------------
        # RESPONSE READY
        # --------------------------

        avatar.set_emotion(
            "happy"
        )

        avatar.set_status(
            "Speaking"
        )

        print(
            "\nMiku:",
            response
        )

        speak(
            response,
            avatar
        )

        # --------------------------
        # IDLE
        # --------------------------

        avatar.set_emotion(
            "idle"
        )

        avatar.set_status(
            "Idle"
        )


# ----------------------------------
# START VOICE THREAD
# ----------------------------------

#threading.Thread(
#    target=voice_loop,
#    daemon=True
#).start()


# ----------------------------------
# TKINTER MAIN THREAD
# ----------------------------------

window.run()
