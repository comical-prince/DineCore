from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from utils.db import Base


class CartModel(Base):
    __tablename__ = "Cart"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("Users.id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("Menu.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, nullable=False)

    __table_args__ = (UniqueConstraint("user_id", "product_id", name="user_product_unique"),)
