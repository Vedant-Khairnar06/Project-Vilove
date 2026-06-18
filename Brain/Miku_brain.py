import requests
import json
import os
import time

from Emotion.emotion_manager import (
    EmotionManager
)

from Emotion.relationship_manager import (
    RelationshipManager
)

class MikuBrain:

    def __init__(self):

        from Memory.memory_manager import (
        MemoryManager
        )

        from Memory.conversation_manager import (
        ConversationManager
        )

        from Brain.context_manager import (
            ContextManager
        )

        self.memory_manager = (
            MemoryManager()
        )

        self.conversation_manager = (
            ConversationManager()
        )

        self.context_manager = (
            ContextManager(self)
        )

        self.emotion_manager = (
            EmotionManager()
        )

        self.relationship_manager = (
            RelationshipManager()
        )

        self.model = "llama3"

        # Personality

        with open(
            "Personality/miku_personality.txt",
            "r",
            encoding="utf-8"
        ) as file:

            self.system_prompt = file.read()

        # Conversation Memory

        self.memory_file = "Memory/memory.json"

        if os.path.exists(self.memory_file):

            with open(
                self.memory_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.history = json.load(file)

        else:

            self.history = []

        # User Profile

        self.profile_file = "Memory/user_profile.json"

        if os.path.exists(self.profile_file):

            with open(
                self.profile_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.user_profile = json.load(file)

        else:

            self.user_profile = {}

    # --------------------------------------------------
    # MAIN RESPONSE GENERATION
    # --------------------------------------------------

    def generate_response(self, user_message):

        keywords = [
            "favorite",
            "name",
            "age",
            "study",
            "live",
            "sport",
            "anime",
            "game"
        ]

        if any(
            word in user_message.lower()
            for word in keywords
        ):
            self.extract_user_facts(
                user_message
            )

        self.emotion_manager.analyze_message(
            user_message
        )

        self.conversation_manager.detect_topic(
            user_message
        )

        affection = (
            self.emotion_manager
            .get_emotions()
            ["affection"]
        )

        self.relationship_manager.update_level(
            affection
        )


        prompt = (
            self.context_manager
            .build_context()
        )

        # Recent History

        recent_history = self.history[-4:]

        prompt += "\n\nCONVERSATION HISTORY:\n"

        for message in recent_history:

            prompt += f"{message}\n"

        # Current User Message

        prompt += f"\nUser: {user_message}"
        prompt += "\nMiku:"

        print(
            "\nPROMPT LENGTH:",
            len(prompt)
        )

        print(
            "WORDS:",
            len(prompt.split())
        )

        llm_start = time.time()

        try:

            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
            )

            ai_response = response.json()[
                "response"
            ]

        except Exception as error:

            print(
                "\nLLM ERROR:",
                error
            )

            ai_response = (
                "Sorry Master, I encountered an error."
            )

        print(
            "LLM TIME:",
            round(
                time.time() - llm_start,
                2
            ),
            "seconds"
        )

        self.history.append(
            f"User: {user_message}"
        )

        self.history.append(
            f"Miku: {ai_response}"
        )

        # Keep history small

        self.history = self.history[-20:]

        self.save_memory()

        return ai_response

    # --------------------------------------------------
    # SAVE MEMORY
    # --------------------------------------------------

    def save_memory(self):

        with open(
            self.memory_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.history,
                file,
                indent=4,
                ensure_ascii=False
            )

    # --------------------------------------------------
    # SAVE PROFILE
    # --------------------------------------------------

    def save_profile(self):

        with open(
            self.profile_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.user_profile,
                file,
                indent=4,
                ensure_ascii=False
            )

    # --------------------------------------------------
    # FACT EXTRACTION
    # --------------------------------------------------

    def extract_user_facts(
        self,
        user_message
    ):

        extraction_prompt = f"""
You are an information extraction system.

Extract ONLY facts explicitly stated by the user.

Rules:

1. Return ONLY valid JSON.
2. Do not invent fields.
3. Do not include null values.
4. If no facts exist return {{}}.

Message:
{user_message}
"""

        start = time.time()

        try:

            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": self.model,
                    "prompt": extraction_prompt,
                    "stream": False
                }
            )

            response_text = response.json()[
                "response"
            ]

            fact_data = json.loads(
                response_text
            )

            self.user_profile.update(
                fact_data
            )

            self.save_profile()

        except Exception:

            fact_data = {}

        print(
            "Fact Extraction:",
            round(
                time.time() - start,
                2
            ),
            "seconds"
        )

        return fact_data
