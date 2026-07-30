"""
Session 2 — the church bot, in your terminal.

Run it with:      python ask.py
Quit with:        اكتب "خروج" أو اضغط Enter على سطر فاضي

This is the same brain as the website bot. app.py is this file plus a web
server around it — both import the rules from prompt.py.
"""

import os
import sys

from dotenv import load_dotenv
from groq import Groq

from prompt import RULES, build_system_prompt

MODEL = "llama-3.3-70b-versatile"

# Low on purpose. For church facts we want boring and repeatable, not creative.
# Try changing this to 1.4 during the lab and asking the same question 5 times.
TEMPERATURE = 0.2

# ---------------------------------------------------------------
# Build the system prompt: the five rules + the whole knowledge base.
# Open prompt.py to see (and, during the lab, break) the rules.
# ---------------------------------------------------------------
SYSTEM_PROMPT = build_system_prompt()

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print("No GROQ_API_KEY found.")
    print()
    print("Check three things:")
    print("  1. There is a file called .env in THIS folder (not env, not .env.txt)")
    print("  2. It contains a line like:  GROQ_API_KEY=gsk_...")
    print("  3. No quotes, and no spaces around the = sign")
    sys.exit(1)

client = Groq(api_key=api_key)


def ask(question):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        temperature=TEMPERATURE,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print("=" * 55)
    print("  بوت الكنيسة — اسأل أي حاجة")
    print(f"  rules active: {len(RULES)}   temperature: {TEMPERATURE}")
    print(f"  knowledge base: {len(SYSTEM_PROMPT)} chars in the prompt")
    print("  للخروج: اكتب 'خروج' أو اضغط Enter")
    print("=" * 55)

    while True:
        try:
            question = input("\nاسألني: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if question in ("", "خروج", "exit", "quit"):
            break

        try:
            print()
            print(ask(question))
        except Exception as error:
            print(f"Something went wrong: {error}")
