from ninja import ModelSchema, Schema

from ninja_api.models import Customer


class CustomerSchema(ModelSchema):
    class Meta:
        model = Customer
        fields = ("name", "created_at")


class AuthenticatedCustomerSchema(Schema):
    name: str


class AnonymousCustomerSchema(Schema):
    pass
