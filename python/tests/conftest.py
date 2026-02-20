# this file is used to set up the testing environment for the FastAPI application. 
# It creates a test database, overrides the database dependency, and provides a test client for making requests to the API during tests.

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker

from python.app import app
from python.database.base import Base
from python.database.session import get_db

# Create a test database in RAM
SQLALCHEMY_DATABASE_URL = "sqlite://" 

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False},poolclass=StaticPool)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override the get_db dependency to use the test database
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)