import os

from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///paper.db")


class Base(DeclarativeBase):
    pass
