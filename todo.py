import os
import json

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: tasks.json is empty or corrupted. Starting with an empty task list.")
            return []
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)

def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks):
        status = "✓" if task["done"] else "✗"
        print(f"{i + 1}. [{status}] {task['text']}")

def add_task(tasks):
    text = input("Enter task description: ").strip()
    if text:
        tasks.append({"text": text, "done": False})
        save_tasks(tasks)
        print("Task added.")
    else:
        print("Empty task not added.")

def mark_done(tasks):
    list_tasks(tasks)
    try:
        i = int(input("Enter task number to mark as done: ")) - 1
        if 0 <= i < len(tasks):
            tasks[i]["done"] = True
            save_tasks(tasks)
            print("Task marked as done.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

def delete_task(tasks):
    list_tasks(tasks)
    try:
        i = int(input("Enter task number to delete: ")) - 1
        if 0 <= i < len(tasks):
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"Deleted: {removed['text']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

def menu():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. List tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        if choice == '1':
            list_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    menu()

