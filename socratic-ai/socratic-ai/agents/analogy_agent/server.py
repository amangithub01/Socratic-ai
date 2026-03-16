"""Analogy Engine Agent — A2A Server"""

import os
import uvicorn
from dotenv import load_dotenv

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.types import AgentCard, AgentSkill, AgentCapabilities

from .agent_executor import AnalogyAgentExecutor

load_dotenv()

PORT = int(os.getenv("ANALOGY_AGENT_PORT", "10003"))

agent_card = AgentCard(
    name="Analogy Engine Agent",
    description=(
        "A specialist that creates vivid, real-world analogies for complex "
        "academic concepts. Makes difficult ideas instantly understandable "
        "using everyday experiences."
    ),
    url=f"http://localhost:{PORT}",
    version="1.0.0",
    skills=[
        AgentSkill(
            id="create_analogy",
            name="Create Analogy",
            description="Generate a real-world analogy for a complex concept",
            tags=["analogy", "explanation", "teaching"],
            examples=[
                "Create an analogy for recursion in programming",
                "Explain photosynthesis using a real-world analogy",
                "Make an analogy for how TCP/IP works",
            ],
        ),
    ],
    capabilities=AgentCapabilities(streaming=False),
    default_input_modes=["text"],
    default_output_modes=["text"],
)


def create_app():
    executor = AnalogyAgentExecutor()
    request_handler = DefaultRequestHandler(agent_executor=executor, task_store=None)
    app = A2AStarletteApplication(agent_card=agent_card, http_handler=request_handler)
    return app.build()


def main():
    print(f"💡 Analogy Engine Agent starting on port {PORT}...")
    print(f"📋 Agent Card: http://localhost:{PORT}/.well-known/agent-card.json")
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()
