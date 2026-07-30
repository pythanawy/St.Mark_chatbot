"""
Session 2 — Step 2: the smallest possible API call.

Setup:            pip install -r requirements.txt
Then:             python llm_test.py

Before running, make sure you have a .env file in this folder containing:

    GROQ_API_KEY=gsk_your_key_here

No quotes around the key. No spaces around the = sign.
"""

import os
import sys

from dotenv import load_dotenv
from groq import Groq

# The model to use. If you get a "model_decommissioned" error, check
# https://console.groq.com/docs/models for the current list and swap this.
MODEL = "llama-3.3-70b-versatile"

# ---------------------------------------------------------------
# Read .env and pick up the key
# ---------------------------------------------------------------
load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print("No GROQ_API_KEY found.")
    print()
    print("Check three things:")
    print("  1. There is a file called .env in THIS folder (not env, not .env.txt)")
    print("  2. It contains a line like:  GROQ_API_KEY=gsk_...")
    print("  3. There are no quotes and no spaces around the = sign")
    sys.exit(1)

client = Groq(api_key=api_key)

# ---------------------------------------------------------------
# One request: a system prompt, a user message, and a temperature
# ---------------------------------------------------------------
response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "أنت مساعد ودود. اجب بإيجاز."},
        {"role": "user", "content": "من هو مار مرقس الرسول؟"},
    ],
    temperature=0.3,
)

print(response.choices[0].message.content)


# ===============================================================
# NOW POKE AT IT. Change one thing at a time and run it again.
#
#   1. Change the system prompt to:
#          "أجب دائماً بالعامية المصرية وبروح الدعابة"
#      Same model, same code, completely different bot.
#
#   2. Set temperature=1.5 and run three times. Three answers.
#      Then set temperature=0.0 and run three times. One answer.
#
#   3. Change the user message to ask about OUR church:
#          "امتى القداس عندنا؟"
#      It will either refuse, or invent a time that sounds perfectly
#      reasonable. That is the problem ask.py solves.
# ===============================================================
