from ninja_extra import (
    ModelConfig,
    ModelControllerBase,
    ModelSchemaConfig,
    api_controller,
)

from ninja_api.models import Product


@api_controller("/products")
class ProductController(ModelControllerBase):
    model_config = ModelConfig(
        model=Product,
        schema_config=ModelSchemaConfig(exclude={"created_at"}),
        async_routes=True,
    )
