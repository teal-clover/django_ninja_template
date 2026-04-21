from ninja_extra import ModelConfig, ModelControllerBase, api_controller, ModelSchemaConfig

from ninja_api.models import Customer


@api_controller("/customers")
class CustomerController(ModelControllerBase):
    model_config = ModelConfig(
        model=Customer,
        schema_config=ModelSchemaConfig(exclude={"created_at", "updated_at"}),
        async_routes=True
    )
