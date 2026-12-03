from sqlalchemy import Integer, Float, Column, ForeignKey
from utils.db import Base


class OrderModel(Base):
    __tablename__ = "Orders"

    order_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("Users.id", ondelete="CASCADE"), nullable=False)
    total_price = Column(Float, nullable=False)


class OrderItemModel(Base):
    __tablename__ = "OrderItems"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("Orders.order_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("Menu.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
