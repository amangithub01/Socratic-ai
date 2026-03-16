"""
Research Agent — A2A Executor

Handles incoming A2A tasks, runs the research agent,
and streams results back to the caller.
"""

import json
from typing import AsyncIterable

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.types import TaskState, Part, TextPart, TaskStatus, TaskStatusUpdateEvent

from .agent import research_agent


class ResearchAgentExecutor(AgentExecutor):
    """Executes the research agent for incoming A2A requests."""

    def __init__(self):
        self.runner = Runner(
            agent=research_agent,
            app_name="research_agent_a2a",
            session_service=InMemorySessionService(),
        )

    async def execute(
        self,
        context: RequestContext,
        event_queue: EventQueue,
    ) -> None:
        # Extract the query from the incoming A2A task
        query = context.get_user_input()
        if not query:
            query = "No query provided"

        # Create or get session
        session = await self.runner.session_service.create_session(
            app_name="research_agent_a2a",
            user_id=context.task_id or "default_user",
        )

        # Run the agent
        result_text = ""
        async for event in self.runner.run_async(
            user_id=session.user_id,
            session_id=session.id,
            new_message=query,
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, "text") and part.text:
                            result_text += part.text

        # Send the result back via A2A
        event_queue.enqueue_event(
            TaskStatusUpdateEvent(
                status=TaskStatus(
                    state=TaskState.completed,
                    message=Part(root=TextPart(text=result_text or "No results found.")),
                ),
            )
        )

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        event_queue.enqueue_event(
            TaskStatusUpdateEvent(
                status=TaskStatus(
                    state=TaskState.canceled,
                    message=Part(root=TextPart(text="Task cancelled.")),
                ),
            )
        )
