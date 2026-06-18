import json
import os
from urllib import response
import requests


class MemoryManager:

    def __init__(self):

        self.file = (
            "Memory/life_memories.json"
        )

        if os.path.exists(
            self.file
        ):

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as file:

                self.memories = (
                    json.load(file)
                )

        else:

            self.memories = []

    def add_memory(
        self,
        memory
    ):

        if memory not in self.memories:

            self.memories.append(
                memory
            )

            self.save()

    def get_memories(self):

        return self.memories

    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.memories,
                file,
                indent=4
            )

    def extract_memory(
        self,
        user_message
    ):

        prompt = f"""
        You are a memory extraction system.
        
        Extract ONLY important life events from the user's message.
        
        Rules:
        
        1. Return ONLY valid JSON.
        2. Format:
        
        {{
            "memory": "..."
        }}
        
        3. If no important life event exists:
        
        {{
            "memory": null
        }}
        
        4. Never invent details.
        5. Never roleplay.
        6. Never explain.
        
        User Message:
        {user_message}
        """

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        memory = (
            response.json()["response"]
            .strip()
        )

        return memory
    
    def process_message(
        self,
        user_message
    ):

        memory = self.extract_memory(
            user_message
        )

        if (
            memory
            and memory.upper()
            != "NONE"
        ):

            self.add_memory(
                memory
            )