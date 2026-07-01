"""Day 1 CLI chat; Day 3 uses system prompt from prompts.py."""

import sys

import requests

from deepseek_client import DeepSeekClient
from prompts import SYSTEM_PROMPT


def main() -> None:
    try:
        client = DeepSeekClient()
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    messages: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]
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
            reply = client.chat(messages)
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
