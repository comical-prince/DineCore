from sqlalchemy.orm import Session
from models.products import ProductModel


def get_menu(db: Session):
    menu = db.query(ProductModel).all()
    return menu
