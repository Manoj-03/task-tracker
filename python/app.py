from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from python.api.tasks import router as tasks_router
from python.database.base import Base
from python.database.session import SessionLocal, engine
from python.database import models

# Create FastAPI App
app = FastAPI(title = "Task Tracker API")

# Create Tables (if not exist)
Base.metadata.create_all(bind=engine)


# Include Routers
app.include_router(tasks_router)