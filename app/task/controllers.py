from fastapi import Depends, HTTPException

from sqlalchemy.orm import Session

from app.task.models import TaskModel
from app.task.dtos import TaskSchema

from app.user.models import UserModel


def create_task(body: TaskSchema, db: Session, user: UserModel):
    data = body.model_dump()
    new_task = TaskModel(
        title = data["title"],
        description = data["description"],
        is_completed = data["is_completed"],
        user_id = user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)


    return new_task


def get_tasks(db: Session, user: UserModel):
    tasks = db.query(TaskModel).filter(user.id == TaskModel.id)

    return tasks

def get_specific_task( task_id: int , db: Session, user: UserModel):
    Specified_task = db.query(TaskModel).filter(user.id == TaskModel.id).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    
    return Specified_task

def update_task(body: TaskSchema, task_id: int, db: Session, user: UserModel):
    Specified_task = db.query(TaskModel).filter(user.id == TaskModel.id).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    

    body = body.model_dump()
    for field , value in body:
        setattr(body, field , value)

    db.add(Specified_task)
    db.commit()
    db.refresh(Specified_task)


    return Specified_task


def delete_task(task_id: int, db: Session, user: UserModel):
    Specified_task = db.query(TaskModel).filter(user.id == TaskModel.id).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    
    db.delete(Specified_task)
    db.commit()

    return None