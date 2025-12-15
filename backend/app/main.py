from fastapi import FastAPI
from app.ws.audio_ws import router as ws_router

app = FastAPI(title="Chatbot Backend")

app.include_router(ws_router)

@app.get("/")
async def root():
    return {"message": "Chatbot Backend is running"}

@app.get("/health")
async def health():
    return {"status": "ok"}
