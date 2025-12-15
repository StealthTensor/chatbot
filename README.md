# Chatbot Monorepo

## Overview
This is a monorepo for a chatbot application with a FastAPI backend and a Next.js frontend.

## Structure
- `backend/`: FastAPI application
    - `app/ws/`: WebSocket handlers
- `frontend/`: Frontend applications
    - `web/`: Next.js web app
    - `mobile/`: React Native mobile app (placeholder)
- `HIPPOCAMPUS/`: User data directory

## Getting Started

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. `uvicorn app.main:app --reload`

### Frontend
1. `cd frontend/web`
2. `npm install`
3. `npm run dev`
