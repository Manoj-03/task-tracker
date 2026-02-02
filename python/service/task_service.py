# Service Layer - business logic
# Contains business logic for managing tasks

from domain.task import Task

class TaskService:
    def __init__(self,repository):
        self.repository = repository
        self.tasks = self.repository.load_tasks()
    
    def add_task(self,title):
        task = Task(title)
        self.tasks.append(task)
        self.repository.save_tasks(self.tasks)
    
    def list_tasks(self):
        return self.tasks
    
    def mark_task_done(self,index):
        if index < 0 or index >= len(self.tasks):
            raise ValueError("Invalid Task Number")
        
        self.tasks[index].mark_done()
        self.repository.save_tasks(self.tasks)
    
    def delete_task(self,index):
        if index < 0 or index >= len(self.tasks):
            raise ValueError("Invalid Task Index")
        
        deleted = self.tasks.pop(index)
        self.repository.save_tasks(self.tasks)
        return deleted