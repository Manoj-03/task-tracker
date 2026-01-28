import json
import os

DATA_FILE = "data/tasks.json"

def get_non_empty_input(prompt):
   # Repeatedly ask for input until the user provides a non-empty value.
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Try again")

def get_menu_choice():
    # Get and validate the user's menu choice. Returns None if the choice is invalid.
    choice = input("Choose an option ").strip()
    if choice not in {"1","2","3","4","5"}:
        print("Invalid choice. Please select valid option ")
        return None
    return choice

def add_task(tasks,title):
    # Add a new task with default status OPEN.
    task = {
        "title": title,
        "status": "OPEN"
    }
    tasks.append(task)
    save_tasks(tasks)

def list_tasks(tasks):
    # Display all tasks in a numbered list.
    if not tasks:
        print("No Tasks Available")
        return

    for index,task in enumerate(tasks,start=1):
        print(f"{index}.{task['title']} [{task['status']}]")

def update_task_status(tasks):
    # Mark a selected task as DONE.
    if not tasks:
        print("No tasks to update")
        return
    
    list_tasks(tasks)

    try:
        index = int(input("Enter task number to mark as DONE: "))
        if index < 1 or index > len(tasks):
            print("Invalid task number")
            return
    except ValueError:
        print("Please enter a valid number ")
        return
    
    tasks[index-1]["status"] = "DONE"
    save_tasks(tasks)
    print("Task marked as DONE")

def delete_task(tasks):
    # Delete a selected task from the list.
    if not tasks:
        print("No tasks to delete")
        return
    
    list_tasks(tasks)

    try:
        index = int(input("Enter task number to DELETE: "))
        if index < 1 or index > len(tasks):
            print("Invalid task number")
            return
    except ValueError:
        print("Please enter a valid number")
        return
    
    deleted = tasks.pop(index-1)
    save_tasks(tasks)
    print(f"Deleted task: {deleted['title']}")

def load_tasks():
    # Load tasks from a JSON file.
    # Returns an empty list if the file does not exist or is empty.
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE,"r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        # File exists but is corrupted or empty
        return []

def save_tasks(tasks):
    # Save tasks to a JSON file.
    with open(DATA_FILE,"w") as file:
        json.dump(tasks,file,indent = 4)

# Load tasks from file when the program starts, Each task is a dictionary with title and status
tasks = load_tasks()

# Main application loop
if __name__ == "__main__":
    while True:
        print("\n1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as DONE")
        print("4. Delete Task")
        print("5. Exit")

        choice = get_menu_choice()
        if choice is None:
            continue

        if choice == "1":
            title = get_non_empty_input('Enter the task title:')
            add_task(tasks,title)
            print("Task Added")
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            update_task_status(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid Choice")