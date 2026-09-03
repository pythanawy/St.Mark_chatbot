"""
Church AI Chatbot — the backend that runs on the website.

In plain terms, for every question that arrives:

  1. Read knowledge_base.md (our church facts) fresh from disk.
  2. Glue it under the five rules from prompt.py to make a system prompt.
  3. Send that plus the visitor's question to Groq.
  4. Send the answer back to whoever asked — the website widget, or WhatsApp.

Steps 1 and 2 are exactly what ask.py does in the terminal. Same rules, same
knowledge base, same behaviour — this file just wraps it in a web server.

The file the club edits weekly is knowledge_base.md, not this one.
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from pydantic import BaseModel

from prompt import CHURCH_NAME, build_system_prompt, load_knowledge_base

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Locally this reads the .env file. On Render there is no .env — you set the
# variables in the dashboard instead, and load_dotenv() simply does nothing.
load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

# Free and fast on Groq. If you get a "model_decommissioned" error, check
# https://console.groq.com/docs/models and swap this string.
GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

# Low on purpose: for church facts we want boring and repeatable, not creative.
TEMPERATURE = 0.2

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------

app = FastAPI(title="Church AI Chatbot")

# During testing this allows any page to call the API. Before going live,
# replace ["*"] with the church website's real domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pythanawy.github.io"],,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


def ask_llm(system_prompt: str, user_message: str) -> str:
    if client is None:
        # Lets you demo the whole flow (page -> backend -> reply) before anyone
        # has created a Groq account.
        return (
            "(اجابة مؤقتة — لسه مفيش GROQ_API_KEY متظبط.) "
            f'سألت: "{user_message}"'
        )

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=TEMPERATURE,
            max_tokens=500,
        )
    except Exception as error:
        raise HTTPException(status_code=502, detail=f"LLM request failed: {error}")

    return response.choices[0].message.content.strip()


@app.get("/")
def health_check():
    """Visit the service URL in a browser to confirm it's alive."""
    return {
        "status": "ok",
        "church": CHURCH_NAME,
        "model": GROQ_MODEL,
        "api_key_set": client is not None,
        "knowledge_base_chars": len(load_knowledge_base()),
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = (request.message or "").strip()
    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    if len(message) > 1000:
        raise HTTPException(status_code=400, detail="Message is too long.")

    reply = ask_llm(build_system_prompt(), message)
    return ChatResponse(reply=reply)
