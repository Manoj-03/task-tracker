from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from python.database.base import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,nullable=False)
    status = Column(String,default="OPEN")
    created_at = Column(DateTime,default=datetime.utcnow)