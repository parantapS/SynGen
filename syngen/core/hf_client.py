# syngen/core/hf_client.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()


class HuggingFaceClient:
    def __init__(self, model: str):
        self.model = model
        self.api_token = os.getenv("HF_API_TOKEN")

        if not self.api_token:
            raise RuntimeError("HF_API_TOKEN not found in environment")

        self.endpoint = f"https://api-inference.huggingface.co/models/{model}"
        self.headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json",
        }

    def generate(self, prompt: str, temperature: float = 0.7) -> dict:
        payload = {
            "inputs": prompt,
            "parameters": {
                "temperature": temperature,
            },
        }

        response = requests.post(
            self.endpoint,
            headers=self.headers,
            json=payload,
            timeout=60,
        )

        response.raise_for_status()
        return response.json()