import logging
from typing import TYPE_CHECKING

import bcrypt
from ninja.errors import AuthenticationError
from ninja_extra.security import HttpBasicAuth
from ninja_extra.security.http import DecodeError

from config.dotenv import get_settings
from ninja_api.models import Customer
from ninja_api.schemas.customer import (
    AnonymousCustomerSchema,
    AuthenticatedCustomerSchema,
)

if TYPE_CHECKING:
    from django.http import HttpRequest

settings = get_settings()

logger = logging.getLogger("django")


class BasicAuth(HttpBasicAuth):
    def __call__(
        self, request: HttpRequest
    ) -> AuthenticatedCustomerSchema | AnonymousCustomerSchema | None:
        """Authenticate the user using HTTP Basic Auth."""
        headers = request.headers
        auth_value = headers.get(self.header)
        if not auth_value:
            return AnonymousCustomerSchema()

        try:
            username, password = self.decode_authorization(auth_value)
        except DecodeError:
            if settings.DEBUG:
                logger.exception("Failed to decode authorization header.")
            return None
        return self.authenticate(request, username, password)

    def authenticate(
        self,
        request: HttpRequest,  # noqa: ARG002
        username: str,
        password: str,
    ) -> AuthenticatedCustomerSchema:
        """Authenticate the user using HTTP Basic Auth."""
        customer: Customer = Customer.objects.filter(name=username).first()
        if customer is not None and bcrypt.checkpw(
            password.encode("utf-8"),
            customer.password_hash.encode("utf-8"),
        ):
            return AuthenticatedCustomerSchema(name=customer.name)
        raise AuthenticationError(message="Invalid username or password")
