from ninja_extra import ModelConfig, ModelControllerBase, ModelSchemaConfig, api_controller

from ninja_api.models.session import Session
from ninja_api.schemas.session import SessionOutputSchema


@api_controller("/sessions")
class SessionController(ModelControllerBase):
    model_config = ModelConfig(
        model=Session,
        schema_config=ModelSchemaConfig(exclude={"created_at", "messages"}),
        retrieve_schema=SessionOutputSchema,
        async_routes=True,
    )
