from ninja_schema import ModelSchema


class UserInputMessageSchema(ModelSchema):
    content: str


class MessageOutputSchema(ModelSchema):
    content: dict
