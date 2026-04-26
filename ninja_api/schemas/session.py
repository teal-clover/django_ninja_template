from uuid import UUID  # noqa: TC003

from ninja_schema import ModelSchema

from ninja_api.schemas.message import MessageOutputSchema  # noqa: TC001


class SessionOutputSchema(ModelSchema):
    id: UUID
    title: str
    messages: list[MessageOutputSchema]
