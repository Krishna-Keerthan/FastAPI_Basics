from fastapi import APIRouter, Depends , status
from sqlalchemy.orm import Session
from app.task import controllers
from app.task.dtos import TaskSchema, TaskResponseSchema
from app.utils.db import get_db
from typing import List
from app.utils.helpers import is_authenticated
from app.user.models import UserModel

task_routes = APIRouter(prefix="/tasks")


@task_routes.post('/create', response_model=TaskResponseSchema ,  status_code=status.HTTP_201_CREATED)
def create_task(body: TaskSchema , db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.create_task(body, db,user)

@task_routes.get('/all_tasks',response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.get_tasks(db,user)

@task_routes.get('/{task_id}',response_model=TaskResponseSchema , status_code=status.HTTP_200_OK)
def get_specified_task(task_id: int , db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.get_specific_task(task_id , db,user)

@task_routes.put('/update_task/{task_id}', status_code=status.HTTP_201_CREATED)
def update_task(body: TaskSchema, task_id: int, db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.update_task(body , task_id , db, user)

@task_routes.delete('/delete_task/{task_id}',response_model=None ,  status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.delete_task(task_id, db, user)