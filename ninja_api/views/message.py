from typing import TYPE_CHECKING

from agents import Agent, Runner
from django.http import HttpRequest, StreamingHttpResponse
from ninja_extra import ModelConfig, ModelControllerBase, ModelSchemaConfig, api_controller, route
from openai.types.responses import ResponseTextDeltaEvent

from ninja_api.external_services.agent_session import DjangoSession
from ninja_api.models.message import Message
from ninja_api.schemas.message import MessageOutputSchema, UserInputMessageSchema

if TYPE_CHECKING:
    from collections.abc import AsyncIterable


@api_controller("/messages")
class MessageController(ModelControllerBase):
    model_config = ModelConfig(
        model=Message,
        schema_config=ModelSchemaConfig(exclude={"created_at", "session"}),
        # https://github.com/eadwinCode/django-ninja-extra/issues/267
        retrieve_schema=MessageOutputSchema,
    )

    @route.post("/chat/{session_id}", response=None)
    async def message_agent(
        self,
        request: HttpRequest,  # noqa: ARG002
        message: UserInputMessageSchema,
        session_id: str,
    ) -> StreamingHttpResponse:
        """Start chatting with the agent."""

        async def event_stream() -> AsyncIterable[bytes]:
            agent = Agent(
                name="Assistant",
                instructions=(
                    "You are an agent meant to assist users"
                    " with buying products from an online store."
                ),
            )
            result = Runner.run_streamed(
                agent, input=message.content, session=DjangoSession(str(session_id))
            )
            async for event in result.stream_events():
                if event.type == "raw_response_event" and isinstance(
                    event.data, ResponseTextDeltaEvent
                ):
                    yield event.data.delta.encode()

        response = StreamingHttpResponse(event_stream(), content_type="text/event-stream")
        response["Cache-Control"] = "no-cache"
        return response
