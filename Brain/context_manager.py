class ContextManager:

    def __init__(self, brain):

        self.brain = brain

    def build_context(self):

        context = ""

        # ------------------
        # PERSONALITY
        # ------------------

        context += (
            self.brain.system_prompt
        )

        # ------------------
        # RELATIONSHIP
        # ------------------

        context += (
            "\n\nRELATIONSHIP LEVEL:\n"
        )

        context += (
            self.brain
            .relationship_manager
            .get_level()
        )

        # ------------------
        # EMOTIONS
        # ------------------

        emotions = (
            self.brain
            .emotion_manager
            .get_emotions()
        )

        context += (
            "\n\nCURRENT EMOTIONS:\n"
        )

        for key, value in emotions.items():

            context += (
                f"{key}: {value}\n"
            )

        # ------------------
        # USER PROFILE
        # ------------------

        context += (
            "\n\nUSER PROFILE:\n"
        )

        for key, value in (
            self.brain
            .user_profile
            .items()
        ):

            context += (
                f"{key}: {value}\n"
            )

        # ------------------
        # LIFE MEMORIES
        # ------------------

        memories = (
            self.brain
            .memory_manager
            .get_memories()
        )

        context += (
            "\n\nIMPORTANT MEMORIES:\n"
        )

        for memory in memories[-10:]:

            context += (
                f"- {memory}\n"
            )

        # ------------------
        # RECENT TOPICS
        # ------------------

        topics = (
            self.brain
            .conversation_manager
            .get_topics()
        )

        context += (
            "\n\nRECENT TOPICS:\n"
        )

        for topic in topics:

            context += (
                f"- {topic}\n"
            )

        return context
