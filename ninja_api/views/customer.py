from __future__ import annotations

from typing import TYPE_CHECKING

from ninja_extra import (
    ModelConfig,
    ModelControllerBase,
    ModelSchemaConfig,
    api_controller,
    route,
)

from ninja_api.auth.permissions import IsAuthenticatedCustomer
from ninja_api.models import Customer
from ninja_api.schemas.customer import CustomerSchema

if TYPE_CHECKING:
    from django.http import HttpRequest


@api_controller("/customers")
class CustomerController(ModelControllerBase):
    model_config = ModelConfig(
        model=Customer,
        schema_config=ModelSchemaConfig(
            exclude={"created_at", "updated_at", "password_hash"},
        ),
        async_routes=True,
        allowed_routes={"find_one", "update", "delete", "patch"},
    )

    @route.get("/me", response=CustomerSchema, permissions=[IsAuthenticatedCustomer])
    async def get_me(self, request: HttpRequest) -> CustomerSchema:
        """Endpoint to retrieve the authenticated customer's details."""
        return await Customer.objects.filter(name=request.auth.name).afirst()
