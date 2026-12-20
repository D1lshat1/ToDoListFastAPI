from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.task import Task
from app.schemas.task import CreateTask, TaskUpdate, TaskOut

router = APIRouter()

@router.post("/", response_model=TaskOut, status_code=201)
async def create_task(data: CreateTask, db: Session = Depends(get_db)):
    task = Task(**data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@router.get("/get_all", response_model=List[TaskOut])
async def get_all_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()

@router.get("/{task_id}", response_model=TaskOut)
async def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    tasks = db.get(Task, task_id)
    if not tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks

@router.delete("/delete_all", status_code=200)
async def delete_all_tasks(db: Session = Depends(get_db)):
    db.query(Task).delete()
    db.commit()


@router.delete("/delete/{task_id}")
async def del_task_by_id(task_id: int, db: Session = Depends(get_db)):
    deleted = db.query(Task).filter(Task.id == task_id).delete()
    db.commit()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return deleted

@router.put("/update/{task_id}", response_model=TaskOut)
def update_task_id(task_id: int, task_data: TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    updates = task_data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task



