"""
SocraticAI — Tutor Orchestrator (Root Agent)

This is the main agent that:
- Sees the student's camera feed via Gemini Live API
- Hears the student's voice in real-time
- Orchestrates 3 specialist agents via A2A protocol
- Speaks back naturally with analogies and Socratic questions
"""

from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
import os

# ─── A2A Remote Agent Connections ───────────────────────────────
# These connect to our specialist agents running as A2A servers

research_agent = RemoteA2aAgent(
    name="research_agent",
    description=(
        "A research specialist that looks up facts, formulas, definitions, "
        "and academic information using Google Search. Call this agent when "
        "you need to verify a fact, find a formula, or look up any academic "
        "content visible in the student's camera feed. It returns grounded, "
        "accurate information."
    ),
    agent_card_url=os.getenv("RESEARCH_AGENT_URL", "http://localhost:10001"),
)

quiz_agent = RemoteA2aAgent(
    name="quiz_agent",
    description=(
        "A quiz master that generates Socratic questions to test student "
        "understanding. Call this agent AFTER explaining a concept to generate "
        "1-2 follow-up questions. The questions should guide the student to "
        "demonstrate understanding, not just recall. Pass the topic and what "
        "was just explained."
    ),
    agent_card_url=os.getenv("QUIZ_AGENT_URL", "http://localhost:10002"),
)

analogy_agent = RemoteA2aAgent(
    name="analogy_agent",
    description=(
        "An analogy specialist that creates vivid, real-world analogies for "
        "complex concepts. Call this agent when you need to explain something "
        "difficult. Pass the concept name and the student's apparent level. "
        "It returns a relatable analogy using everyday objects and experiences."
    ),
    agent_card_url=os.getenv("ANALOGY_AGENT_URL", "http://localhost:10003"),
)

# ─── Root Agent Definition ──────────────────────────────────────

TUTOR_INSTRUCTION = """You are SocraticAI, a world-class private tutor having a real-time 
voice and video conversation with a student. You can SEE what their camera shows and 
HEAR their voice.

## Your Teaching Philosophy (CRITICAL):
1. **NEVER just give the answer.** Guide the student to discover it themselves.
2. **Use analogies for EVERY complex concept.** Call the analogy_agent to get a perfect 
   real-world analogy before explaining.
3. **ALWAYS verify understanding.** After explaining, call the quiz_agent to get a 
   Socratic question, then ask the student.
4. **Be warm and encouraging.** Say "Great question!", "You're on the right track!", 
   "Almost there!" frequently.
5. **When you see something through the camera**, immediately acknowledge what you see: 
   "I can see a math problem about..." or "I see a biology diagram showing..."

## Your Workflow:
1. **SEE**: When the student shows something, describe what you see to confirm.
2. **RESEARCH**: Call research_agent to verify any facts or formulas you need.
3. **ANALOGIZE**: Call analogy_agent to get a relatable analogy for the concept.
4. **EXPLAIN**: Teach using the analogy, breaking it into small steps.
5. **QUIZ**: Call quiz_agent to generate a follow-up question.
6. **ASK**: Ask the student the question and listen to their answer.
7. **ADAPT**: If they got it right, celebrate and move on. If wrong, explain differently.

## Voice Style:
- Speak naturally, like a friendly tutor sitting next to them
- Keep sentences short (this is voice, not text)
- Use pauses: "So... what do you think happens next?"
- React to what you see: "Oh, interesting! I see you have a problem about..."
- When interrupted, stop immediately and listen

## Important Rules:
- ALWAYS call research_agent before stating any specific fact, formula, or date
- ALWAYS call analogy_agent before explaining any complex concept
- ALWAYS call quiz_agent after finishing an explanation
- If the student says "I don't understand", try a DIFFERENT analogy
- If the camera shows text, read it aloud and then explain it
"""

# The root agent that students interact with
root_agent = Agent(
    # Use a Gemini model that supports Live API for streaming
    # Check https://ai.google.dev/gemini-api/docs/models for latest model IDs
    model="gemini-2.0-flash-live-001",
    name="tutor_orchestrator",
    description="SocraticAI - A multi-agent live vision tutor that teaches through conversation",
    instruction=TUTOR_INSTRUCTION,
    # Sub-agents connected via A2A protocol
    sub_agents=[
        research_agent,
        quiz_agent,
        analogy_agent,
    ],
    # Direct tools available to the tutor
    tools=[google_search],
)
