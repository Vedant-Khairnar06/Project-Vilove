from datetime import datetime


def get_date():

    today = datetime.now()

    return (
        "Today's date is "
        + today.strftime("%d %B %Y")
    )