from django.db import models

from ninja_api.models.base import BaseModel


class Customer(BaseModel):
    name = models.CharField(max_length=255)
    password_hash = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.name
