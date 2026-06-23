from fastapi import FastAPI
from app.utils.db import Base ,engine
from app.task.models import TaskModel
from app.task.routers import task_routes
from app.user.routers import user_routes
Base.metadata.create_all(engine)

app = FastAPI(title="Task Management Application.")


app.include_router(task_routes)
app.include_router(user_routes)