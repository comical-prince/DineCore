import jwt
from datetime import datetime, timedelta, timezone
from utils.settings import settings


def create_access_token(data):
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.EXP_TIME)
    data["exp"] = exp_time

    token = jwt.encode(data, settings.SECRET_KEY, settings.ALGORITHM)

    return token
