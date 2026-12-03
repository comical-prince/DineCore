from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from controllers import cart
from utils.db import get_db
from schemas.cart import CartSchema, CartResponseSchema, CartUpdateSchema
from controllers.users import is_authenticated
from typing import List


cart_router = APIRouter(prefix="/api/v1/cart")


@cart_router.post("/add_item", response_model=CartResponseSchema, status_code=status.HTTP_201_CREATED)
def add_item(body: CartSchema, db: Session = Depends(get_db), user=Depends(is_authenticated)):
    return cart.add_item(body, db, user)


@cart_router.get("/view_cart", response_model=List[CartResponseSchema], status_code=status.HTTP_200_OK)
def view_cart(db: Session = Depends(get_db), user=Depends(is_authenticated)):
    return cart.view_cart(db, user)


@cart_router.put("/update_cart", status_code=status.HTTP_200_OK)
def update_cart(body: CartUpdateSchema, db: Session = Depends(get_db), user=Depends(is_authenticated)):
    return cart.update_cart(body, db, user)


@cart_router.delete("/clear_cart", status_code=status.HTTP_204_NO_CONTENT)
def clear_cart(db: Session = Depends(get_db), user=Depends(is_authenticated)):
    return cart.clear_cart(db, user)


@cart_router.post("/cart_checkout", status_code=status.HTTP_201_CREATED)
def cart_checkout(db: Session = Depends(get_db), user=Depends(is_authenticated)):
    return cart.cart_checkout(db, user)
