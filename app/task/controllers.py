from fastapi import Depends, HTTPException

from sqlalchemy.orm import Session

from app.task.models import TaskModel
from app.task.dtos import TaskSchema


from app.utils.db import get_db

def create_task(body: TaskSchema, db: Session ):
    data = body.model_dump()
    new_task = TaskModel(
        title = data["title"],
        description = data["description"],
        is_completed = data["is_completed"]
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)


    return {
        "status" : "Task Created Successfully...",
        "data": new_task
    }


def get_tasks(db: Session):
    tasks = db.query(TaskModel).all()

    return {
        "status": "All Tasks",
        "data": tasks
    }

def get_specific_task( task_id: int , db: Session):
    Specified_task = db.query(TaskModel).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    
    return {
        "status": f"Task {task_id} fetched successfully.",
        "data": Specified_task
    }

def update_task(body: TaskSchema, task_id: int, db: Session):
    Specified_task = db.query(TaskModel).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    

    body = body.model_dump()
    for field , value in body:
        setattr(body, field , value)

    db.add(Specified_task)
    db.commit()
    db.refresh(Specified_task)


    return {
        "status": f"Task {task_id} has been updated successfully.",
        "data": Specified_task
    }


def delete_task(task_id: int, db: Session):
    Specified_task = db.query(TaskModel).get(task_id)
    if not Specified_task:
        raise HTTPException(404, detail="Task not Found")
    
    db.delete(Specified_task)
    db.commit()

    return None