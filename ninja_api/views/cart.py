from ninja_extra import (
    ModelConfig,
    ModelControllerBase,
    ModelSchemaConfig,
    api_controller,
)

from ninja_api.models import Cart


@api_controller("/carts")
class CartController(ModelControllerBase):
    model_config = ModelConfig(
        model=Cart,
        schema_config=ModelSchemaConfig(exclude={"created_at", "updated_at"}),
        async_routes=True,
    )
