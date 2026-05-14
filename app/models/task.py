from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.db.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, autoincrement=True, primary_key=True, nullable=False)
    title = Column(String(100), nullable=False)
    description = Column(String(255))
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)