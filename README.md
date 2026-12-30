# chatbot

The starting skeleton for a voice assistant, from an early experiment. There is no AI in it yet: the server only sends back what you send it.

## What works

- **Server:** a small FastAPI app with a status page at `/health`.
- **WebSocket:** `/ws/audio` keeps a connection open, takes a text message and answers `Server received: ...`. Despite its name it can't handle audio yet.

## What is only planned

- The files for the agent, the memory, the document search and the tools hold one comment each and no code.
- The web page is the unchanged Next.js starter page.
- [`user_plan.md`](user_plan.md) is the full plan in ten phases, and [`plan.md`](plan.md) shows how far it got.

## Run it

```bash
git clone https://github.com/StealthTensor/chatbot.git
cd chatbot/backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

Then open `http://localhost:8000/health`. To try the WebSocket, run this in a second terminal, in the same folder and with the same `venv` active:

```bash
python -m websockets ws://localhost:8000/ws/audio
```

Type a line and press Enter, and the server sends it back.

## What is where

| Folder | What it holds |
|---|---|
| [`backend/app/main.py`](backend/app/main.py) | The server |
| [`backend/app/ws`](backend/app/ws) | The WebSocket |
| [`frontend/web`](frontend/web) | The Next.js starter page |
