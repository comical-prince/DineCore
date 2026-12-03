from fastapi import HTTPException, status, Request, Depends
from pwdlib import PasswordHash
from schemas.users import UserSchema, UserLoginSchema
from sqlalchemy.orm import Session
from models.users import UserModel
from utils.db import get_db
from utils.jwt import create_access_token
from utils.auth import get_current_user

passwordhash = PasswordHash.recommended()


def get_hashed_password(password):
    return passwordhash.hash(password)


def verify_password(plain_password, hashed_password):
    return passwordhash.verify(plain_password, hashed_password)


def register_user(user: UserSchema, db: Session):
    is_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if is_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists..")

    is_email = db.query(UserModel).filter(UserModel.email == user.email).first()
    if is_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already in use..")

    hashedPassword = get_hashed_password(user.password)

    new_user = UserModel(
        name=user.name,
        username=user.username,
        email=user.email,
        hashed_password=hashedPassword
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(body: UserLoginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Username or password")

    if not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Username or password")

    token = create_access_token({"id": user.id, "username": user.username})

    return {
        "access_token": token
    }


def is_authenticated(request: Request, db: Session = Depends(get_db)):
    data = get_current_user(request)

    user_id = data.get("id")
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

    return user


def delete_profile(db: Session, user: UserModel):
    db.delete(user)
    db.commit()

    return {
        "Response": "User deleted successfully.."
    }
