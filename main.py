from fastapi import FastAPI
from utils.db import Base, engine
from models.users import UserModel
from models.products import ProductModel
from models.cart import CartModel
from models.orders import OrderModel, OrderItemModel
from routes.users import user_router
from routes.products import menu_router
from routes.cart import cart_router

Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(menu_router)
app.include_router(cart_router)


@app.get("/")
def home():
    return {
        "Msg": "API is working"
    }
