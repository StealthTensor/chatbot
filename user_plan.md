---

# plan.md

**Project:** Jarvis-like Low-Latency Personal AI Chatbot
**Goal:** Phone + Laptop accessible assistant with infinite indexed memory, RAG, proactive behavior, and ultra-low latency
**Non-Goals (for now):** Full autonomy, privacy hardening, model training from scratch

---

## PHASE 0 — Ground Rules (DO NOT SKIP)

**Why:** Prevent scope creep and “AI hype wandering”.

### Rules

* One phase = one deliverable
* No feature jumping
* No UI polish before backend stability
* Latency is a **first-class metric**, not an afterthought

### Core Decisions (Locked)

* **LLM:** Gemini 2.0 Flash (native audio)
* **Backend:** FastAPI + WebSockets
* **Orchestration:** LangGraph
* **Memory:** Mem0 + ChromaDB
* **RAG input folder:** `HIPPOCAMPUS/`
* **Frontend:**

  * Web → Next.js + Tailwind
  * Mobile → React Native (later)

---

## PHASE 1 — Repo & Skeleton (Foundation)

**Objective:** Create a repo that enforces architecture discipline.

### Deliverables

* Clean monorepo
* No AI logic yet
* WebSocket server runs and accepts dummy messages

### Folder Structure (FINAL TARGET)

```
jarvis/
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI entry
│   │   ├── ws/
│   │   │   └── audio_ws.py    # WebSocket audio stream
│   │   ├── router/
│   │   │   └── request.py     # Fast vs Deep routing
│   │   ├── agents/
│   │   │   └── graph.py       # LangGraph logic
│   │   ├── memory/
│   │   │   ├── mem0.py
│   │   │   └── vector.py
│   │   ├── rag/
│   │   │   ├── hippocampus.py
│   │   │   └── ingest.py
│   │   ├── tools/
│   │   │   └── registry.py
│   │   └── config.py
│   └── requirements.txt
│
├── frontend/
│   ├── web/                   # Next.js
│   └── mobile/                # React Native
│
├── HIPPOCAMPUS/               # User-inserted files
│
├── plan.md
├── task.md
└── README.md
```

**Exit Condition:**

* `ws://localhost` accepts & echoes messages

---

## PHASE 2 — FastAPI Gateway + WebSocket Audio Pipe

**Objective:** Build the **spinal cord** of the system.

### What Gets Built

* Persistent WebSocket
* Binary audio chunk handling
* Request Router (Fast vs Deep)

### Key Logic

* WebSocket stays open **always**
* Backend does **no STT**
* Audio bytes are forwarded directly

### Router Contract

```text
If: casual chat → Gemini direct
If: tool / memory / RAG → LangGraph
```

**Exit Condition**

* WebSocket streams data end-to-end without drops
* Latency < 100ms backend overhead

---

## PHASE 3 — Gemini 2.0 Native Audio Integration (LOW LATENCY CORE)

**Objective:** Achieve *phone-call-like* interaction.

### What You Implement

* Gemini native audio streaming
* Duplex audio (input/output)
* Immediate filler responses

### Critical Rule

❌ NO Whisper
❌ NO intermediate STT
✅ Raw audio → Gemini → raw audio

### Latency Hack (MANDATORY)

* Gemini speaks *while* tools execute
* Never let silence exceed ~300ms

(Your doc explicitly defines this flow )

**Exit Condition**

* You speak → bot responds in under 500ms

---

## PHASE 4 — LangGraph Orchestrator (Reasoning Loop)

**Objective:** Make the assistant **think**, not just answer.

### What Lives Here

* Agent state
* Tool execution
* Conditional loops

### Example Flow

```
User asks → Gemini triggers tool
→ LangGraph checks memory
→ Executes tool
→ If missing info → asks follow-up
→ Final answer returned to Gemini
```

### Why LangGraph

* Linear chains are insufficient
* You need loops + retries

**Exit Condition**

* At least one multi-step tool flow works

---

## PHASE 5 — Memory System (Hippocampus Online)

**Objective:** Infinite indexed memory without slowing chat.

### Memory Layers

1. **Mem0** — semantic memory logic
2. **ChromaDB** — vector storage
3. **HIPPOCAMPUS/** — raw user files

### Rules

* Memory writes are **async**
* Retrieval is **scoped + ranked**
* No full-history injection (ever)

### What Mem0 Does

* Extract facts
* Update user profile
* Store long-term preferences

**Exit Condition**

* Assistant remembers past facts across restarts

---

## PHASE 6 — RAG Pipeline (Real Knowledge)

**Objective:** Make file-based intelligence real.

### Pipeline

```
HIPPOCAMPUS/
→ Docling
→ Clean Markdown
→ ChromaDB
→ Retrieved only when relevant
```

### Constraints

* Max chunks per query
* Time-bounded retrieval
* No RAG unless confidence threshold met

**Exit Condition**

* Ask questions answered only from your files

---

## PHASE 7 — Frontend (Minimal, Fast, Replaceable)

**Objective:** Usable, not pretty.

### Web (First)

* Mic button
* Push-to-talk
* Streaming audio playback
* Latency indicator (debug)

### Mobile (Later)

* Same protocol
* Same backend
* No logic duplication

**Exit Condition**

* Phone + laptop talk to same brain

---

## PHASE 8 — Proactive Triggers (Jarvis-Like Behavior)

**Objective:** Make it feel alive.

### Trigger Types

* Time-based
* Context-based
* Memory-based
* File-change-based

### Examples

* “You usually study at 8pm”
* “Exam tomorrow reminder”
* “New file added to HIPPOCAMPUS”

**Exit Condition**

* Assistant speaks without being asked

---

## PHASE 9 — Latency Destruction & Hardening

**Objective:** Ruthless optimization.

### Actions

* Remove unused features
* Profile every call
* Cache memory lookups
* Parallelize tool execution

### Target

* End-to-end response < 700ms

---

## PHASE 10 — Stabilization (No New Features)

**Objective:** Make it boring and reliable.

* Logging
* Failure recovery
* Graceful degradation

---

## Final Rule (Non-Negotiable)

If a feature:

* increases latency
* breaks architecture boundaries
* bypasses memory discipline

**It does not get merged.**