from app.db.database import Base
from sqlalchemy import Column, String, Integer

class User(Base):
    __tablename__="users"

    id= Column(Integer,autoincrement=True, primary_key=True, nullable=False)
    name=Column(String(50),nullable=False)
    email=Column(String(100),unique=True,nullable=False)
    password=Column(String(255),nullable=False)
    role=Column(String(20), nullable=False, default="user")