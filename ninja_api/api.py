from ninja_extra import NinjaExtraAPI

from ninja_api.auth.auth import BasicAuth
from ninja_api.views.cart import CartController
from ninja_api.views.customer import CustomerController
from ninja_api.views.message import MessageController
from ninja_api.views.product import ProductController
from ninja_api.views.session import SessionController
from ninja_api.views.system import router as system_router

api = NinjaExtraAPI(auth=BasicAuth())

api.add_router("/system/", system_router)
api.register_controllers(CustomerController)
api.register_controllers(CartController)
api.register_controllers(ProductController)
api.register_controllers(MessageController)
api.register_controllers(SessionController)
