from sqlalchemy.orm import Session, sessionmaker, declarative_base
from sqlalchemy import create_engine
from app.core.config import DATABASE_URL

engine=create_engine(DATABASE_URL)

Base=declarative_base()

SessionLocal=sessionmaker(bind=engine, autocommit=False, autoflush=False)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()