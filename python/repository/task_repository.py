# Repository Layer - Data access only

import json
import os
from domain.task import Task

DATA_FILE = "data/tasks.json"

# Handles persistence of tasks
class TaskRepository:
    def load_tasks(self):
        if not os.path.exists(DATA_FILE):
            return []
        
        try:
            with open(DATA_FILE,"r") as file:
                data = json.load(file)
                return [Task.from_dict(item) for item in data]
        except json.JSONDecodeError:
            return []

    def save_tasks(self,tasks):
        with open(DATA_FILE, "w") as file:
            json.dump(
                [task.to_dict() for task in tasks],
                file,
                indent=4
            )