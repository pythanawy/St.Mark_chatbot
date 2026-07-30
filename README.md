# St. Mark Church — AI Chatbot

A free-to-run chatbot that answers questions about the church using
`knowledge_base.md`. Built by the church programming club.

**The only file most people need to touch is `knowledge_base.md`.**
Open it on GitHub, click the pencil icon, edit, click "Commit changes."
The live bot updates within a minute or two.

## What's in here

| File | What it is | Who edits it |
|---|---|---|
| `knowledge_base.md` | The church's facts, in plain Arabic prose | **The club, weekly** |
| `prompt.py` | The five rules the bot must follow | The club, in Session 2 |
| `ask.py` | The bot in your terminal (Session 2) | — |
| `app.py` | The web backend — same brain, wrapped in a server | Rarely |
| `widget/index.html` | The chat box that goes on the website | Session 4 |
| `learn.py` `llm_test.py` `utf8_demo.py` | Session 2 teaching scripts | — |

`ask.py` and `app.py` both import from `prompt.py`, so the rules you edit in
class are the same rules answering questions on the church website.

> ⚠️ If you comment out a rule during a lab, **put it back before you push.**

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # then paste your key into .env
```

Get a free Groq key at https://console.groq.com — free tier, no credit card.

**`.env` must never be committed.** It's in `.gitignore`. Prove it after any
change by running `git status` — if `.env` appears in the list, stop and ask.

## Running it

Terminal bot:

```bash
python ask.py
```

Web backend:

```bash
uvicorn app:app --reload
```

Then open `widget/index.html` in a browser. Visit http://localhost:8000/ to see
a health check — it reports whether your API key was found and how many
characters it read from the knowledge base.

Without a `GROQ_API_KEY`, the backend returns a clearly-labelled placeholder
answer, so you can demo the full flow before connecting the real model.

## Deploying on Render (free tier)

1. On https://render.com create a **new Web Service** connected to this repo.
2. **Build command:** `pip install -r requirements.txt`
3. **Start command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
4. Under **Environment**, add `GROQ_API_KEY`, `CHURCH_NAME`, `CHURCH_CONTACT`.
   Do not upload a `.env` file.
5. Deploy. Render gives you a URL like `https://church-chatbot.onrender.com`.
6. Set `BACKEND_URL` in `widget/index.html` to that URL + `/chat`.

Render's free tier sleeps after ~15 minutes of no traffic, so the first message
after a quiet period takes ~20–30 seconds while it wakes up. That's expected.

## Before going live

- [ ] Replace every placeholder in `knowledge_base.md` with verified facts
- [ ] Change `allow_origins=["*"]` in `app.py` to the church's real domain
- [ ] Move this repo to a church-owned GitHub organisation
- [ ] Name an owner for the news section, and write it in `HANDOFF.md`
