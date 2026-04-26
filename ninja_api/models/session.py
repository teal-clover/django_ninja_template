from django.db import models

from ninja_api.models.base import BaseModel


class Session(BaseModel):
    title = models.CharField(max_length=255)
