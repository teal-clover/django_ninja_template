from __future__ import annotations

from typing import TYPE_CHECKING

from agents import set_default_openai_key
from ninja import Router

from config.dotenv import get_settings

if TYPE_CHECKING:
    from django.http import HttpRequest

router = Router()

settings = get_settings()
set_default_openai_key(settings.OPENAI_API_KEY)


@router.get("/ping")
def ping(request: HttpRequest) -> str:  # noqa: ARG001
    """Health check endpoint."""
    return "pong"
