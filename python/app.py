from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from api.tasks import router as tasks_router
from database.base import Base
from database.session import SessionLocal, engine
import database.models

# Create FastAPI App
app = FastAPI(title = "Task Tracker API")

# Create Tables (if not exist)
Base.metadata.create_all(bind=engine)


# Include Routers
app.include_router(tasks_router)