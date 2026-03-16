"""
Research Agent — A2A Server

Exposes the research agent as an A2A-compatible server
with an Agent Card for discovery.
"""

import os
import uvicorn
from dotenv import load_dotenv

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.types import AgentCard, AgentSkill, AgentCapabilities

from .agent_executor import ResearchAgentExecutor

load_dotenv()

PORT = int(os.getenv("RESEARCH_AGENT_PORT", "10001"))

# ─── Agent Card (A2A Discovery) ────────────────────────────────
# This is like a "business card" for the agent — tells other agents
# what this agent can do and how to reach it.

agent_card = AgentCard(
    name="Research Agent",
    description=(
        "A research specialist that looks up accurate facts, formulas, "
        "definitions, and academic content using Google Search for grounding."
    ),
    url=f"http://localhost:{PORT}",
    version="1.0.0",
    skills=[
        AgentSkill(
            id="fact_lookup",
            name="Fact Lookup",
            description="Look up academic facts, formulas, and definitions with Google Search",
            tags=["research", "facts", "academic"],
            examples=[
                "What is the formula for the area of a circle?",
                "Who discovered penicillin and when?",
                "What is Newton's second law of motion?",
            ],
        ),
    ],
    capabilities=AgentCapabilities(streaming=False),
    default_input_modes=["text"],
    default_output_modes=["text"],
)


def create_app():
    """Create and return the A2A server application."""
    executor = ResearchAgentExecutor()
    request_handler = DefaultRequestHandler(
        agent_executor=executor,
        task_store=None,
    )
    app = A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler,
    )
    return app.build()


def main():
    """Start the Research Agent A2A server."""
    print(f"🔬 Research Agent starting on port {PORT}...")
    print(f"📋 Agent Card: http://localhost:{PORT}/.well-known/agent-card.json")
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()
