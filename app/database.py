from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

try:
    from sqlalchemy.orm import DeclarativeBase
except ImportError:
    from sqlalchemy.orm import declarative_base

    class Base(declarative_base()):
        pass
else:
    class Base(DeclarativeBase):
        pass


DATABASE_URL = "sqlite:///./banco.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_database() -> Generator:
    database = SessionLocal()
    try:
        yield database
    finally:
        database.close()