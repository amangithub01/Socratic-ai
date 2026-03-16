"""Analogy Engine Agent — A2A Executor"""

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.types import TaskState, Part, TextPart, TaskStatus, TaskStatusUpdateEvent

from .agent import analogy_agent


class AnalogyAgentExecutor(AgentExecutor):
    """Executes the analogy agent for incoming A2A requests."""

    def __init__(self):
        self.runner = Runner(
            agent=analogy_agent,
            app_name="analogy_agent_a2a",
            session_service=InMemorySessionService(),
        )

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        query = context.get_user_input() or "Create an analogy for a general concept"

        session = await self.runner.session_service.create_session(
            app_name="analogy_agent_a2a",
            user_id=context.task_id or "default_user",
        )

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

        event_queue.enqueue_event(
            TaskStatusUpdateEvent(
                status=TaskStatus(
                    state=TaskState.completed,
                    message=Part(root=TextPart(text=result_text or "Could not generate analogy.")),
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
