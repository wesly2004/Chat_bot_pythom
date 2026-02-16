import os
import requests


class GroqService:
    BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY no está definida")

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def ask(self, message):
        payload = {
            "model": "meta-llama/llama-3-8b-instruct",
            "messages": [{"role": "user", "content": message}],
            "max_tokens": 300,
        }

        r = requests.post(self.BASE_URL, headers=self.headers, json=payload)
        print("STATUS:", r.status_code)
        print("RAW:", r.text)   # 👈 ESTO ES CLAVE
        r.raise_for_status()

        data = r.json()
        return data["choices"][0]["message"]["content"]
