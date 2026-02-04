from fastapi import FastAPI
from api.tasks import router as tasks_router

app = FastAPI(title = "Task Tracker API")

app.include_router(tasks_router)