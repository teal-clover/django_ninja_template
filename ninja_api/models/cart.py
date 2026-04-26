from django.db import models

from ninja_api.models.base import BaseModel


class Cart(BaseModel):
    customer = models.OneToOneField("Customer", on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"Cart of {self.customer.name}"


class CartItem(BaseModel):
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey("Product", on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self) -> str:
        return f"{self.quantity} x {self.product.name} in {self.cart}"
