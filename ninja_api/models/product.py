from django.db import models

from ninja_api.models.base import BaseModel


class Product(BaseModel):
    name = models.CharField(max_length=255)
