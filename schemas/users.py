from pydantic import BaseModel, EmailStr


class UserSchema(BaseModel):
    name: str
    username: str
    email: EmailStr
    password: str


class UserResponseSchema(BaseModel):
    id: int
    username: str
    name: str
    email: EmailStr


class UserLoginSchema(BaseModel):
    username: str
    password: str
