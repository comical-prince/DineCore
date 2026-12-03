from fastapi import Request, HTTPException, status
import jwt
from utils.settings import settings


def get_current_user(request: Request):
    token = request.headers.get("authorization")

    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

    token = token.split(" ")[-1]
    try:
        data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Token")

    return data
