from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user, admin_only
from app.schemas.task import TaskCreate, TaskResponse
from app.models.task import Task
from app.models.user import User

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db), current_admin: User = Depends(admin_only)):

    user = db.query(User).filter(User.id == task.assigned_to_id).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    new_task = Task(
        title=task.title,
        description=task.description,
        assigned_to_id=task.assigned_to_id,
        assigned_by_id=current_admin.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get("/", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):

    tasks = db.query(Task).filter(Task.assigned_to_id == current_user.id).all()

    return tasks


@router.put("/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task(task_id: int, task_data: TaskCreate, db: Session = Depends(get_db), current_admin: User = Depends(admin_only)):

    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    user = db.query(User).filter(User.id == task_data.assigned_to_id).first()

    if user is None:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )

    task.title = task_data.title
    task.description = task_data.description
    task.assigned_to_id = task_data.assigned_to_id
    task.assigned_by_id = current_admin.id

    db.commit()
    db.refresh(task)

    return task


@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: int, db: Session = Depends(get_db), current_admin: User = Depends(admin_only)):

    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )


    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}


@router.get("/admin", response_model=list[TaskResponse])
def admin_get_task(db:Session=Depends(get_db), current_admin:User=Depends(admin_only)):

    tasks=db.query(Task).all()

    return tasks