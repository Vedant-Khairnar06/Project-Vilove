from datetime import datetime


def get_time():

    current_time = datetime.now()

    return (
        "The current time is "
        + current_time.strftime("%I:%M %p")
    )