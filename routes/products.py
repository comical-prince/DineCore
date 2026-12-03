from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from utils.db import get_db
from controllers import products


menu_router = APIRouter(prefix="/api/v1")


@menu_router.get("/menu", status_code=status.HTTP_200_OK)
def get_menu(db: Session = Depends(get_db)):
    return products.get_menu(db)
