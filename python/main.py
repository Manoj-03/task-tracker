tasks = []

def add_task(title):
    task = {
        "title": title,
        "status": "open"
    }
    tasks.append(task)

def list_tasks():
    if not tasks:
        print("No Tasks Available")
        return

    for index,task in enumerate(tasks,start=1):
        print(f"{index}.{task['title']} [{task['status']}]")

while True:
    print("\n1. Add Task")
    print("2. List Tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input('Enter the task title:')
        add_task(title)
        print("Task Added")
    elif choice == "2":
        list_tasks()
        print("Above are list of tasks")
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid Choice")
