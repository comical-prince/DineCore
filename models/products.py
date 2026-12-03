from utils.db import Base
from sqlalchemy import Integer, String, Boolean, Float, Column


class ProductModel(Base):
    __tablename__ = "Menu"

    id = Column(Integer, primary_key=True)
    product = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    is_available = Column(Boolean, nullable=False)
