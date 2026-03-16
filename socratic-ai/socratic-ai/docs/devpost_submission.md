# SocraticAI — Devpost Submission Text
# Copy-paste these sections into your Devpost submission form

## Inspiration

We've all been there — stuck on a homework problem at midnight with no one to ask.
Traditional AI chatbots require you to TYPE your question, COPY the problem, and
READ a wall of text. That's not how real tutoring works.

Real tutoring is a CONVERSATION. A real tutor LOOKS at your textbook, LISTENS to
your confusion, EXPLAINS with analogies, and QUIZZES you to make sure you got it.

SocraticAI brings that experience to life using Gemini's Live API.

## What it does

SocraticAI is a multi-agent AI tutor that you can have a real-time voice and video
conversation with. Simply point your phone camera at a textbook, whiteboard, or
screen — and talk.

The system uses 4 specialized agents communicating via Google's A2A protocol:
- Tutor Orchestrator: Sees your camera, hears your voice, orchestrates teaching
- Research Agent: Verifies facts using Google Search (no hallucination)
- Quiz Master: Generates Socratic questions to test real understanding
- Analogy Engine: Creates brilliant real-world analogies for complex concepts

The tutor NEVER just gives answers. It guides you to discover them yourself.

## How we built it

- Gemini 2.0 Flash Live API for real-time camera + voice streaming
- Google Agent Development Kit (ADK) for all 4 agents
- A2A Protocol for inter-agent communication
- Google Search tool for fact grounding
- FastAPI + WebSocket for the streaming backend
- Deployed on Google Cloud Run

## Challenges we ran into

- Designing prompts that make the AI teach through conversation rather than
  just dumping information
- Coordinating 4 agents so the teaching flow feels natural
- Balancing agent specialization vs generality

## What we learned

- The Gemini Live API is incredibly powerful for natural interactions
- A2A protocol makes multi-agent systems surprisingly clean
- Prompt engineering for Socratic teaching was the real challenge
- ADK's built-in web UI saved days of frontend development

## What's next

- Progress Tracker agent that remembers what each student has learned
- Support for handwriting recognition — student writes, AI checks work
- Multi-language support (Hindi, Spanish, Mandarin)
- Mobile app with offline caching

## Built With

gemini-live-api, google-adk, a2a-protocol, google-cloud-run,
google-search, python, fastapi, websocket
