from sqlalchemy import Column, Integer, String
from utils.db import Base


class UserModel(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    hashed_password = Column(String(255), nullable=False)
