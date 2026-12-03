from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from utils.settings import settings


class Base(DeclarativeBase):
    pass


engine = create_engine(url=settings.DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)


def get_db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
