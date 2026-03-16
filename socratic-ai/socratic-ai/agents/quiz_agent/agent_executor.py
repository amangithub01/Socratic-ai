"""Quiz Master Agent — A2A Executor"""

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.types import TaskState, Part, TextPart, TaskStatus, TaskStatusUpdateEvent

from .agent import quiz_agent


class QuizAgentExecutor(AgentExecutor):
    """Executes the quiz agent for incoming A2A requests."""

    def __init__(self):
        self.runner = Runner(
            agent=quiz_agent,
            app_name="quiz_agent_a2a",
            session_service=InMemorySessionService(),
        )

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        query = context.get_user_input() or "Generate a general knowledge question"

        session = await self.runner.session_service.create_session(
            app_name="quiz_agent_a2a",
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
                    message=Part(root=TextPart(text=result_text or "Could not generate question.")),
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
