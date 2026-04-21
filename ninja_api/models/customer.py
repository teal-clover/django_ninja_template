from django.db import models
from ninja_api.models.base import BaseModel

class Customer(BaseModel):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name