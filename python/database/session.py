# This file is responsible for creating a database session, which is used to interact with the database. 
# It uses SQLAlchemy to create a session factory, which can be used to create sessions that are connected to the database.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./data/tasks.db" # the URL of the database we want to connect to. In this case, we are using a SQLite database located at ./tasks.db

engine = create_engine(DATABASE_URL,connect_args={"check_same_thread": False}) # creates a new SQLAlchemy engine instance, which is used to connect to the database.

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # creates a new session factory, which can be used to create sessions that are connected to the database.

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()