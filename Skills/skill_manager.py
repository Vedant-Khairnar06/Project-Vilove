from Skills.time_skills import get_time
from Skills.date_skill import get_date
from Skills.search_skill import google_search


class SkillManager:

    def execute(self, user_input):

        text = user_input.lower().strip()

        # -------------------------
        # TIME SKILL
        # -------------------------

        if (
            "time" in text
            or "current time" in text
            or "what time" in text
        ):

            return (
                True,
                get_time()
            )

        # -------------------------
        # DATE SKILL
        # -------------------------

        if (
            "date" in text
            or "today" in text
            or "day" in text
        ):

            return (
                True,
                get_date()
            )

        # -------------------------
        # SEARCH SKILL
        # -------------------------

        if text.startswith(
            ("search", "google")
        ):

            query = text

            query = query.replace(
                "search",
                ""
            )

            query = query.replace(
                "google",
                ""
            )

            query = query.strip()

            if query:

                return (
                    True,
                    google_search(
                        query
                    )
                )

        return (
            False,
            None
        )
