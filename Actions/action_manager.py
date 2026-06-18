import os

from Actions.app_registry import APPS


class ActionManager:

    def execute(self, user_input):

        text = user_input.lower()

        for app in APPS.values():

            for keyword in app[
                "keywords"
            ]:

                if keyword in text:

                    os.system(
                        app["command"]
                    )

                    return (
                        True,
                        app["response"]
                    )

        return (
            False,
            None
        )