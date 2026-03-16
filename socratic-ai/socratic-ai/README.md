# SocraticAI — Multi-Agent Live Vision Tutor

> **A real-time AI tutor that SEES your textbook, HEARS your questions, and TEACHES through conversation — powered by 4 specialized agents communicating via Google's A2A protocol.**

![Architecture](docs/architecture.png)

## What is SocraticAI?

SocraticAI is a next-generation AI tutoring system that breaks the "text box" paradigm. Instead of typing questions, you simply:

1. **Point your camera** at a textbook, whiteboard, or screen
2. **Ask by voice** — "Explain this to me"
3. **Have a conversation** — the AI explains with analogies, then **quizzes you** to check understanding

Behind the scenes, **4 specialized AI agents** collaborate via Google's **Agent-to-Agent (A2A) protocol**:

| Agent | Role | Tech |
|-------|------|------|
| **Tutor Orchestrator** | Sees camera, hears voice, orchestrates teaching | Gemini Live API + ADK |
| **Research Agent** | Looks up facts via Google Search (grounding) | ADK + Google Search + A2A |
| **Quiz Master Agent** | Generates Socratic questions to test understanding | ADK + A2A |
| **Analogy Engine Agent** | Creates real-world analogies for complex concepts | ADK + A2A |

## Tech Stack

- **AI Model**: Gemini 2.0 Flash (Live API for streaming)
- **Framework**: Google Agent Development Kit (ADK)
- **Communication**: A2A Protocol (Agent-to-Agent)
- **Backend**: FastAPI + WebSocket
- **Cloud**: Google Cloud Run
- **Tools**: Google Search (grounding), Custom quiz/analogy tools
- **Frontend**: Web UI with camera + microphone access

## Quick Start (Local Development)

### Prerequisites

- Python 3.11+
- Google Cloud account with Vertex AI enabled
- Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### 1. Clone and setup

```bash
git clone https://github.com/YOUR_USERNAME/socratic-ai.git
cd socratic-ai
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and add your API key:
# GOOGLE_API_KEY=your_key_here
```

### 3. Start the A2A remote agents

```bash
# Terminal 1: Research Agent (port 10001)
python -m agents.research_agent.server

# Terminal 2: Quiz Master Agent (port 10002)
python -m agents.quiz_agent.server

# Terminal 3: Analogy Engine Agent (port 10003)
python -m agents.analogy_agent.server
```

### 4. Start the main tutor (with streaming UI)

```bash
# Terminal 4: Main tutor orchestrator with web UI
adk web app
```

### 5. Open the UI

Navigate to `http://localhost:8000`, select `tutor_orchestrator`, enable camera + microphone, and start learning!

## Deploy to Google Cloud Run

```bash
# Authenticate
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable run.googleapis.com aiplatform.googleapis.com

# Build and deploy
gcloud run deploy socratic-ai \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="GOOGLE_API_KEY=YOUR_KEY,GOOGLE_GENAI_USE_VERTEXAI=FALSE"
```

## Project Structure

```
socratic-ai/
├── app/
│   └── tutor_orchestrator/      # Root agent (Live API + A2A client)
│       ├── __init__.py
│       └── agent.py
├── agents/
│   ├── research_agent/          # A2A remote agent - fact lookup
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   ├── agent_executor.py
│   │   └── server.py
│   ├── quiz_agent/              # A2A remote agent - quiz generation
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   ├── agent_executor.py
│   │   └── server.py
│   └── analogy_agent/           # A2A remote agent - analogy creation
│       ├── __init__.py
│       ├── agent.py
│       ├── agent_executor.py
│       └── server.py
├── .env.example
├── requirements.txt
├── Dockerfile
├── deploy.sh
└── README.md
```

## How A2A Works in This Project

Each remote agent exposes an **Agent Card** at `/.well-known/agent-card.json` describing its capabilities. The Tutor Orchestrator discovers these agents and delegates tasks:

1. Student shows textbook → Tutor **sees** it via Live API
2. Tutor calls **Research Agent** (A2A) → gets verified facts
3. Tutor calls **Analogy Agent** (A2A) → gets perfect analogy
4. Tutor **explains by voice** to student
5. Tutor calls **Quiz Agent** (A2A) → gets Socratic question
6. Tutor **asks student** to verify understanding

## Hackathon Submission

- **Category**: Live Agents
- **Hackathon**: Gemini Live Agent Challenge
- **Technologies**: Gemini Live API, ADK, A2A Protocol, Google Cloud Run, Google Search

## License

MIT License — built for the Gemini Live Agent Challenge 2026
