import sounddevice as sd
from scipy.io.wavfile import write
import whisper


model = whisper.load_model("small")


def record_audio():

    duration = 7

    print("Listening...")

    audio = sd.rec(
        int(duration * 16000),
        samplerate=16000,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write(
        "recording.wav",
        16000,
        audio
    )

    print("Recording complete.")


def transcribe_audio():

    result = model.transcribe(
        "recording.wav",
        language="en"
    )

    print(
        "\n[WHISPER]",
        result["text"]
    )

    return result["text"].strip()
