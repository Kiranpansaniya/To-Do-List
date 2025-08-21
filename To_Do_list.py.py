#Level-2
#Task-1 To-Do List Application
import json
import os

FILENAME = "todo.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    for idx, task in enumerate(tasks):
        status = "✔" if task["done"] else "✘"
        print(f"{idx+1}. {task['task']} [{status}]")

def add_task(tasks):
    task_name = input("Enter task: ")
    tasks.append({"task": task_name, "done": False})

def mark_done(tasks):
    show_tasks(tasks)
    idx = int(input("Enter task number to mark as done: ")) - 1
    if 0 <= idx < len(tasks):
        tasks[idx]["done"] = True
    else:
        print("Invalid task number")

def delete_task(tasks):
    show_tasks(tasks)
    idx = int(input("Enter task number to delete: ")) - 1
    if 0 <= idx < len(tasks):
        tasks.pop(idx)
    else:
        print("Invalid task number")

tasks = load_tasks()

while True:
    print("\n1. View\n2. Add\n3. Mark Done\n4. Delete\n5. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        show_tasks(tasks)
    elif choice == "2":
        add_task(tasks)
    elif choice == "3":
        mark_done(tasks)
    elif choice == "4":
        delete_task(tasks)
    elif choice == "5":
        save_tasks(tasks)
        break
    else:
        print("Invalid choice")
