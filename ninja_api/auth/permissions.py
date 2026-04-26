from __future__ import annotations

from typing import TYPE_CHECKING, override

from ninja_extra.permissions import BasePermission

from ninja_api.schemas.customer import AuthenticatedCustomerSchema

if TYPE_CHECKING:
    from django.http import HttpRequest
    from ninja_extra.controllers.base import ControllerBase


class IsAuthenticatedCustomer(BasePermission):
    """Allows access only to authenticated users."""

    @override
    def has_permission(
        self,
        request: HttpRequest,
        controller: ControllerBase,
    ) -> bool:
        """Check if the user is authenticated."""
        return isinstance(request.auth, AuthenticatedCustomerSchema)
