"""Day 1: CLI chat with DeepSeek API."""

import os
import sys

import requests
from dotenv import load_dotenv

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-chat"


def get_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("Error: DEEPSEEK_API_KEY not set. Copy .env.example to .env and add your key.")
        sys.exit(1)
    return api_key


def chat(messages: list[dict], api_key: str) -> str:
    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": MODEL,
            "messages": messages,
        },
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def main() -> None:
    api_key = get_api_key()
    messages: list[dict] = []

    print("DeepSeek Chat (type 'exit' or 'quit' to leave)\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("Bye.")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            reply = chat(messages, api_key)
        except requests.HTTPError as e:
            print(f"API error: {e.response.status_code} {e.response.text}")
            messages.pop()
            continue
        except requests.RequestException as e:
            print(f"Network error: {e}")
            messages.pop()
            continue

        messages.append({"role": "assistant", "content": reply})
        print(f"\nAssistant: {reply}\n")


if __name__ == "__main__":
    main()
