# scheduler.py

import argparse       # For handling command-line arguments
import json           # For reading/writing tasks
import os             # For checking file existence

# File where we'll store tasks
TASK_FILE = "storage.json"

# Load tasks from file
def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

# Add a task
def add_task(task_name, task_time):
    tasks = load_tasks()
    new_id = 1 if not tasks else tasks[-1]["id"] + 1

    task = {
        "id": new_id,
        "task": task_name,
        "time": task_time,
        "notified": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task '{task_name}' scheduled for {task_time} (ID: {new_id})")

# List all tasks
def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("📭 No tasks found.")
    else:
        print("📝 Task List:")
        for task in tasks:
            print(f"[{task['id']}] {task['task']} at {task['time']} (Notified: {task['notified']})")

# Delete a task
def delete_task(task_id):
    tasks = load_tasks()
    updated = [task for task in tasks if task["id"] != task_id]

    if len(updated) == len(tasks):
        print(f"⚠️ No task found with ID {task_id}")
    else:
        save_tasks(updated)
        print(f"🗑️ Task ID {task_id} deleted.")

# Argument parsing
def main():
    parser = argparse.ArgumentParser(description="Task Scheduler CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add task
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--task", required=True)
    add_parser.add_argument("--time", required=True)

    # List tasks
    subparsers.add_parser("list")

    # Delete task
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("--id", type=int, required=True)

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.task, args.time)
    elif args.command == "list":
        list_tasks()
    elif args.command == "delete":
        delete_task(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
