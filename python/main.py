from python.repository.task_repository import TaskRepository
from python.service.task_service import TaskService

def get_non_empty_input(prompt):
   # Repeatedly ask for input until the user provides a non-empty value.
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Try again")

def get_menu_choice():
    # Get and validate the user's menu choice. Returns None if the choice is invalid.
    choice = input("Choose an option: ").strip()
    if choice not in {"1","2","3","4","5"}:
        print("Invalid choice. Please select valid option ")
        return None
    return choice

repo = TaskRepository()
service = TaskService(repo)

# Main application loop

while True:
    print("\n1. Add Task")
    print("2. List Tasks")
    print("3. Mark Task as DONE")
    print("4. Delete Task")
    print("5. Exit")

    choice = get_menu_choice()
    if choice is None:
        continue

    try:
        if choice == "1":
            title = get_non_empty_input("Enter Task Titile: ")
            service.add_task(title)
        
        elif choice == "2":
            tasks = service.list_tasks()
            if not tasks:
                print("No Tasks Available")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.title} [{task.status}]")
        
        elif choice == "3":
            index = int(input("Enter Task Number: ")) - 1
            service.mark_task_done(index)
            print("Task marked as DONE")
        
        elif choice == "4":
            index = int(input("Enter Task Number: ")) - 1
            deleted = service.delete_task(index)
            print(f"Deleted Task: {deleted.title}")
        
        elif choice == "5":
            print("Exiting....")
            break
    
    except ValueError as e:
        print(e)