"""OpenAI Agents SDK session implementation using Django ORM for conversation history storage.

https://github.com/knowsuchagency/openai-django-sessions
"""

from typing import TYPE_CHECKING

from agents.memory.session import SessionABC
from asgiref.sync import sync_to_async
from django.db import transaction

from ninja_api.models.message import Message
from ninja_api.models.session import Session

if TYPE_CHECKING:
    from agents.items import TResponseInputItem


class DjangoSession(SessionABC):
    """Django ORM-powered session backend for OpenAI Agents SDK.

    This session implementation stores conversation history in a Django-managed
    database, supporting any database backend that Django supports (PostgreSQL,
    MySQL, SQLite, etc.).
    """

    def __init__(self, session_id: str) -> None:
        """Initialize a Django session."""
        self.session_id = session_id

    async def get_items(self, limit: int | None = None) -> list[TResponseInputItem]:
        """Retrieve conversation history for this session."""
        queryset = Message.objects.filter(session__id=self.session_id).order_by("created_at", "id")

        if limit is not None:
            # Get most recent N items, then reverse to chronological order
            queryset = queryset.order_by("-created_at", "-id")[:limit]
            items = [msg.content async for msg in queryset]
            return list(reversed(items))

        return [msg.content async for msg in queryset]

    async def add_items(self, items: list[TResponseInputItem]) -> None:
        """Add new items to the conversation history."""
        if not items:
            return

        # Get or create the session record
        session, _ = await Session.objects.aget_or_create(id=self.session_id)

        # Create message records
        messages = [Message(session=session, content=item) for item in items]
        await Message.objects.abulk_create(messages)

    async def pop_item(self) -> TResponseInputItem | None:
        """Remove and return the most recent item from the session."""

        @sync_to_async
        def _atomic_pop() -> TResponseInputItem | None:
            with transaction.atomic():
                msg = (
                    Message.objects.filter(session__id=self.session_id)
                    .order_by("-created_at", "-id")
                    .first()
                )
                if msg is None:
                    return None
                content = msg.content
                msg.delete()
                return content

        return await _atomic_pop()

    async def clear_session(self) -> None:
        """Clear all items for this session.

        This deletes messages first, then the session record to respect
        foreign key constraints.
        """
        # Delete messages first (respects FK constraints)
        await Message.objects.filter(session__id=self.session_id).adelete()
        # Then delete the session
        await Session.objects.filter(id=self.session_id).adelete()
