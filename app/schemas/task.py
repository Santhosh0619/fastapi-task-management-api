from pydantic import BaseModel
from datetime import datetime

class TaskCreate(BaseModel):
    title: str
    description: str | None=None
    assigned_to_id: int


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None=None
    assigned_to_id: int
    assigned_by_id: int
    created_at: datetime

    class Config:
        from_attributes=True