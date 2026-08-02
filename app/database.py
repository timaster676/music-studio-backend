import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "marketplace.db")
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

print("DB_URL:", SQLALCHEMY_DATABASE_URL)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
