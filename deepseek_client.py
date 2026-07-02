"""DeepSeek API client."""

import os

import requests
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-chat"


class DeepSeekClient:
    def __init__(self, api_key: str | None = None) -> None:
        load_dotenv()
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError(
                "DEEPSEEK_API_KEY not set. Copy .env.example to .env and add your key."
            )

    def chat(self, messages: list[dict]) -> str:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={"model": MODEL, "messages": messages},
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    def ask(self, question: str, system_prompt: str | None = None) -> str:
        messages: list[dict] = []
        effective_prompt = SYSTEM_PROMPT if system_prompt is None else system_prompt
        if effective_prompt:
            messages.append({"role": "system", "content": effective_prompt})
        messages.append({"role": "user", "content": question})
        return self.chat(messages)

    def ask_with_messages(self, user_message: str, system_prompt: str) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ]
        return self.chat(messages)
