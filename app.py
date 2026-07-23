"""
Church AI Chatbot — skeleton backend
-------------------------------------
What this file does, in plain terms:

1. It reads knowledge_base.md (our church facts) from disk every time someone asks a question.
2. It builds an instruction for the AI: "here are our facts, only answer using them."
3. It sends that + the visitor's question to a free LLM API (Groq).
4. It sends the AI's answer back to whoever asked (the website widget, or later, WhatsApp).

You should not need to change this file often. The file the club edits weekly is
knowledge_base.md, not this one.
"""

import os
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Set this as an environment variable on Render (never commit real keys to GitHub).
# Get a free key at https://console.groq.com
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

# Free, fast, good-quality model on Groq. Swap this string if Groq renames/retires a model.
GROQ_MODEL = "llama-3.3-70b-versatile"

KNOWLEDGE_BASE_PATH = os.path.join(os.path.dirname(__file__), "knowledge_base.md")

CHURCH_NAME = os.environ.get("CHURCH_NAME", "[Church Name]")
CHURCH_CONTACT = os.environ.get("CHURCH_CONTACT", "[church phone/email]")

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------

app = FastAPI(title="Church AI Chatbot")

# Allow the website widget (and, during testing, anything) to call this API.
# Once live, you can restrict allow_origins to just the church website's domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


def load_knowledge_base() -> str:
    """Reads the church facts file fresh on every request.

    Reading it fresh (instead of once at startup) means that when someone edits
    knowledge_base.md on GitHub and Render redeploys, the very next question
    already gets the updated facts — no extra step needed.
    """
    try:
        with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "(No knowledge base file found. Please contact the church office.)"


def build_system_prompt(knowledge_base_text: str) -> str:
    return f"""You are the official AI assistant for {CHURCH_NAME}.

Answer questions ONLY using the information provided below. Be warm, respectful,
and concise.

If the answer is not contained in the information below, say clearly that you
don't have that information, and direct the person to contact the church at
{CHURCH_CONTACT}. Do not guess or make up details such as times, dates, or names.

--- CHURCH INFORMATION ---
{knowledge_base_text}
--- END OF CHURCH INFORMATION ---
"""


def ask_llm(system_prompt: str, user_message: str) -> str:
    if not GROQ_API_KEY:
        # This placeholder lets you demo the whole flow (website -> backend -> reply)
        # before you've created a Groq account / added the real key.
        return (
            "(Placeholder answer — no GROQ_API_KEY is set yet.) "
            "Once the API key is added, I'll answer using our real church information. "
            f"You asked: \"{user_message}\""
        )

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        "temperature": 0.3,
        "max_tokens": 500,
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail=f"LLM request failed ({response.status_code}): {response.text}",
        )

    data = response.json()
    return data["choices"][0]["message"]["content"].strip()


@app.get("/")
def health_check():
    """Simple page so you can confirm the server is alive by visiting its URL."""
    return {"status": "ok", "message": f"{CHURCH_NAME} chatbot backend is running."}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    knowledge_base_text = load_knowledge_base()
    system_prompt = build_system_prompt(knowledge_base_text)
    reply = ask_llm(system_prompt, request.message.strip())

    return ChatResponse(reply=reply)
