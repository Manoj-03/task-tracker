# Repository Layer - Data access only

from sqlalchemy.orm import Session
from python.database.models import Task
class TaskRepository:
    def create(self,db: Session, title:str): # creates a new task and saves it to the database, takes a database session and a title for the task as parameters
        task = Task(title=title)
        db.add(task)
        db.commit()
        db.refresh(task)
        return task
    
    def get_all(self,db: Session): # retrieves all tasks from the database, takes a database session as a parameter and returns a list of Task objects
        return db.query(Task).all()
    
    def get_by_id(self,db: Session, task_id: int): # retrieves a task by ID from the database, takes a database session and task ID as parameters and returns a Task object if found, otherwise returns None
        return db.query(Task).filter(Task.id == task_id).first()
    
    def update(self, db: Session, task: Task, new_status: str): # update the status
        task.status = new_status
        db.commit()
        db.refresh(task)
        return task

    def delete(self,db: Session, task: Task):
        db.delete(task)
        db.commit()
        