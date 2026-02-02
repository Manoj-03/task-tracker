# Domain Layer - Task Model
# Domain model representing a task

class Task:
    def __init__(self,title,status = 'OPEN'):
        self.title = title
        self.status = status
    
    def mark_done(self):
        self.status = "DONE"
    
    def to_dict(self):
        return {
            "title": self.title,
            "status": self.status
        }
    
    @staticmethod
    def from_dict(data):
        return Task(
            title = data["title"],
            status = data["status"]
        )
    
"""
    Why this matters:
        - Encapsulates task behavior
        - Business rules live with the entity
        - No JSON, no input(), no printing
"""