def test_create_task(client):
    response = client.post("/tasks", json={"title": "Test Task", "description": "This is a test task."})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["status"] == "OPEN"

def test_list_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list) # Check if the response is a list

def test_get_task_by_id(client):
    create = client.post("/tasks", json={"title": "Task A"})
    task_id = create.json()["id"]

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200

def test_mark_task_done(client):
    create = client.post("/tasks", json={"title": "Task B"})
    task_id = create.json()["id"]

    response = client.put(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["status"] == "DONE"

def test_delete_task(client):
    create = client.post("/tasks", json={"title": "Task C"})
    task_id = create.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Verify the task is deleted
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404