from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from utils.db import get_db
from schemas.users import UserSchema, UserResponseSchema, UserLoginSchema
from models.users import UserModel
from controllers import users

user_router = APIRouter(prefix="/api/v1/users")


@user_router.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register_user(user: UserSchema, db: Session = Depends(get_db)):
    return users.register_user(user, db)


@user_router.post("/login", status_code=status.HTTP_200_OK)
def login_user(body: UserLoginSchema, db: Session = Depends(get_db)):
    return users.login_user(body, db)


@user_router.get("/is_auth", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
def is_auth(request: Request, db: Session = Depends(get_db)):
    return users.is_authenticated(request, db)


@user_router.delete("/delete_profile", status_code=status.HTTP_200_OK)
def delete_user(db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    return users.delete_profile(db, user)
