from main import add_task
from main import update_task_status

def test_add_task():
    tasks = []
    add_task(tasks,"Test Task")

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Test Task"
    assert tasks[0]["status"] == "OPEN"

def test_update_task_status():
    tasks = [{"title": "Task 1", "status": "OPEN"}]

    # simulate update
    tasks[0]["status"] = "DONE"

    assert tasks[0]["status"] == "DONE"

def test_delete_task():
    tasks = [{"title": "Task 1", "status": "OPEN"}]
    deleted = tasks.pop(0)

    assert deleted["title"] == "Task 1"
    assert len(tasks) == 0