from fastapi import APIRouter, Depends , status
from sqlalchemy.orm import Session
from app.task import controllers
from app.task.dtos import TaskSchema, TaskResponseSchema
from app.utils.db import get_db
from typing import List


task_routes = APIRouter(prefix="/tasks")


@task_routes.post('/create', response_class=TaskResponseSchema ,  status_code=status.HTTP_201_CREATED)
def create_task(body: TaskSchema , db: Session = Depends(get_db)):
    return controllers.create_task(body, db)

@task_routes.get('/all_tasks',response_class=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db: Session = Depends(get_db)):
    return controllers.get_tasks(db)

@task_routes.get('/{task_id}', status_code=status.HTTP_200_OK)
def get_specified_task(task_id: int , db: Session = Depends(get_db)):
    return controllers.get_specific_task(task_id , db)

@task_routes.put('/update_task/{task_id}', status_code=status.HTTP_201_CREATED)
def update_task(body: TaskSchema, task_id: int, db: Session = Depends(get_db)):
    return controllers.update_task(body , task_id , db)

@task_routes.delete('/delete_task/{task_id}',response_class=None ,  status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    return controllers.delete_task(task_id, db)