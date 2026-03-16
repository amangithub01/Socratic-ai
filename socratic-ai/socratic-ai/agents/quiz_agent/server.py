"""Quiz Master Agent — A2A Server"""

import os
import uvicorn
from dotenv import load_dotenv

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.types import AgentCard, AgentSkill, AgentCapabilities

from .agent_executor import QuizAgentExecutor

load_dotenv()

PORT = int(os.getenv("QUIZ_AGENT_PORT", "10002"))

agent_card = AgentCard(
    name="Quiz Master Agent",
    description=(
        "A Socratic quiz master that generates understanding-testing questions. "
        "It creates questions that verify true comprehension, not just recall."
    ),
    url=f"http://localhost:{PORT}",
    version="1.0.0",
    skills=[
        AgentSkill(
            id="generate_quiz",
            name="Generate Socratic Question",
            description="Generate a thought-provoking question to test understanding of a concept",
            tags=["quiz", "socratic", "testing"],
            examples=[
                "Generate a question about photosynthesis that tests real understanding",
                "Create a quiz question about Newton's laws that requires application",
                "Make a question about recursion that tests if the student truly gets it",
            ],
        ),
    ],
    capabilities=AgentCapabilities(streaming=False),
    default_input_modes=["text"],
    default_output_modes=["text"],
)


def create_app():
    executor = QuizAgentExecutor()
    request_handler = DefaultRequestHandler(agent_executor=executor, task_store=None)
    app = A2AStarletteApplication(agent_card=agent_card, http_handler=request_handler)
    return app.build()


def main():
    print(f"🧠 Quiz Master Agent starting on port {PORT}...")
    print(f"📋 Agent Card: http://localhost:{PORT}/.well-known/agent-card.json")
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()
