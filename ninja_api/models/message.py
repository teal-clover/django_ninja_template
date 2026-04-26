from django.db import models

from ninja_api.models.base import BaseModel


class Message(BaseModel):
    content = models.JSONField()
    session = models.ForeignKey("Session", on_delete=models.CASCADE, related_name="messages")
