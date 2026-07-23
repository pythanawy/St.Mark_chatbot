# Church AI Chatbot — Skeleton

A minimal, free-to-run chatbot backend that answers questions using
`knowledge_base.md`. Built for Session 1 as the pre-built skeleton to demo —
the club will edit `knowledge_base.md`, not this code.

## What's in here

- `app.py` — the FastAPI backend (the "brain plumbing")
- `knowledge_base.md` — placeholder church facts (**the club edits this weekly**)
- `widget/index.html` — a simple test chat page for the website widget
- `requirements.txt` — Python dependencies
- `.env.example` — template for the environment variables you'll set on Render

## Running it locally (to test before deploying)

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Then open `widget/index.html` directly in a browser (it points at
`http://localhost:8000/chat` by default) and try asking it something.

Without a `GROQ_API_KEY` set, it returns a clearly-labeled placeholder answer
so you can demo the full flow (type a question → see a reply come back) before
connecting the real AI.

## Getting a free Groq API key

1. Go to https://console.groq.com and sign up (free, no credit card needed for
   the free tier).
2. Create an API key.
3. Set it as the `GROQ_API_KEY` environment variable (locally in a `.env` file
   you don't commit, or on Render — see below).

## Deploying on Render (free tier)

1. Push this folder to the church's GitHub repository.
2. On https://render.com, create a **new Web Service**, connect it to that repo.
3. Set:
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
4. Under **Environment**, add the variables from `.env.example`:
   - `GROQ_API_KEY`
   - `CHURCH_NAME`
   - `CHURCH_CONTACT`
5. Deploy. Render gives you a URL like `https://church-chatbot.onrender.com`.
6. Update `BACKEND_URL` in `widget/index.html` (or the copy embedded on the
   real website) to point at that URL + `/chat`.

Render's free tier spins the service down after ~15 minutes of no traffic, so
the very first message after a quiet period may take ~20–30 seconds to reply
while it wakes back up. That's expected and fine for a church-scale project.

## The only file the club needs to touch: `knowledge_base.md`

On GitHub: open the file → click the pencil (edit) icon → make changes →
scroll down → "Commit changes." Render automatically redeploys, and the bot
reflects the update within a minute or two.
