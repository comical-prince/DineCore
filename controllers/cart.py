from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from schemas.cart import CartSchema, CartResponseSchema, CartUpdateSchema
from models.cart import CartModel
from models.users import UserModel
from models.products import ProductModel
from models.orders import OrderModel, OrderItemModel


def add_item(body: CartSchema, db: Session, user: UserModel):
    product = db.query(ProductModel).filter(ProductModel.id == body.product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found..")

    if not product.is_available:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product is unavailable currently..")

    existing_item = db.query(CartModel).filter(CartModel.user_id == user.id, CartModel.product_id == body.product_id).first()
    if existing_item:
        existing_item.quantity += body.quantity
        db.commit()
        db.refresh(existing_item)
        return CartResponseSchema(
            product_id=product.id,
            product_name=product.product,
            quantity=existing_item.quantity
        )

    new_item = CartModel(
        user_id=user.id,
        product_id=product.id,
        quantity=body.quantity
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return CartResponseSchema(
        product_id=product.id,
        product_name=product.product,
        quantity=new_item.quantity
    )


def view_cart(db: Session, user: UserModel):
    cart = db.query(CartModel, ProductModel).join(ProductModel, CartModel.product_id == ProductModel.id).filter(CartModel.user_id == user.id).all()
    if not cart:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="cart is empty")

    cart_response = []

    for item, product in cart:
        cart_response.append(
            CartResponseSchema(
                product_id=product.id,
                product_name=product.product,
                quantity=item.quantity
            )
        )

    return cart_response


def update_cart(body: CartUpdateSchema, db: Session, user: UserModel):
    cart = db.query(CartModel).filter(CartModel.product_id == body.product_id, CartModel.user_id == user.id).first()
    if not cart:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found in cart..")

    product = db.query(ProductModel).filter(ProductModel.id == cart.product_id).first()

    if body.quantity == 0:
        db.delete(cart)
        db.commit()
        return {"Message": "Product has been removed from the cart.."}

    cart.quantity = body.quantity

    db.commit()
    db.refresh(cart)

    return CartResponseSchema(
        product_id=product.id,
        product_name=product.product,
        quantity=cart.quantity
    )


def clear_cart(db: Session, user: UserModel):
    deleted = db.query(CartModel).filter(CartModel.user_id == user.id).delete()
    if deleted == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="cart is already empty..")

    db.commit()
    return None


def cart_checkout(db: Session, user: UserModel):
    cart_items = db.query(CartModel, ProductModel).join(ProductModel, ProductModel.id == CartModel.product_id).filter(CartModel.user_id == user.id).all()

    if not cart_items:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cart is Empty..")

    total_price = 0
    for cart, product in cart_items:
        if not product.is_available:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"{product.product} is out of stock")
        total_price += cart.quantity * product.price

    order = OrderModel(
        user_id=user.id,
        total_price=total_price
    )

    db.add(order)
    db.flush()

    for cart, product in cart_items:
        order_item = OrderItemModel(
            order_id=order.order_id,
            product_id=product.id,
            quantity=cart.quantity,
            price=product.price
        )

        db.add(order_item)
        db.delete(cart)

    db.commit()

    return {
        "message": "Order placed successfully",
        "order_id": order.order_id,
        "total_price": total_price
    }
