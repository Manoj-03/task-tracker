# Service Layer - business logic
# Contains business logic for managing tasks

from python.repository.task_repository import TaskRepository

class TaskService:
    def __init__(self,repository):
        self.repository = repository
    
    # CREATE
    def add_task(self,db,title):
        return self.repository.create(db,title)

    # READ
    def get_all_tasks(self,db):
        return self.repository.get_all(db)
    
    # READ BY ID
    def list_task_by_id(self,db,task_id: int):
        task = self.repository.get_by_id(db,task_id)
        if not task:
            raise ValueError("Task not found")
        return task
    
    # UPDATE (mark as DONE)
    def mark_task_done(self,db,task_id: int):
        task = self.repository.get_by_id(db,task_id)
        if not task:
            raise ValueError("Task not found")
        
        return self.repository.update(db,task,"DONE")
    
    # DELETE
    def delete_task(self,db,task_id: int):
        task = self.repository.get_by_id(db,task_id)
        if not task:
            raise ValueError("Task not found")
        self.repository.delete(db,task)