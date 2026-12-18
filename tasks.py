import json
from projects import load_projects, find_project
from members import load_members, find_member

FILE_PATH = "data/tasks.json"


def load_tasks():
    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)


def generate_task_id(tasks):
    if len(tasks) == 0:
        return "T001"
    last_id = tasks[-1]["task_id"]
    number = int(last_id[1:]) + 1
    return "T" + str(number).zfill(3)


def find_task(tasks, task_id):
    task_id = task_id.strip().upper()
    for t in tasks:
        if t["task_id"].upper() == task_id:
            return t
    return None


def create_task():
    projects = load_projects()
    if len(projects) == 0:
        print("Create a project first.")
        return

    members = load_members()
    if len(members) == 0:
        print("Add a team member first.")
        return

    print("\n--- CREATE TASK ---")
    for p in projects:
        print(p["project_id"], "-", p["project_name"])
    project_id = input("Enter Project ID: ").strip().upper()
    if find_project(project_id) is None:
        print("Project ID not found.")
        return

    title = input("Enter task title: ").strip()
    if title == "":
        print("Task title cannot be empty.")
        return
    description = input("Enter task description: ").strip()

    for m in members:
        print(m["member_id"], "-", m["name"])
    assigned_to = input("Assign to Member ID: ").strip().upper()
    if find_member(assigned_to) is None:
        print("Member ID not found.")
        return

    tasks = load_tasks()
    task_id = generate_task_id(tasks)

    new_task = {
        "task_id": task_id,
        "project_id": project_id,
        "title": title,
        "description": description,
        "assigned_to": assigned_to,
        "status": "To Do"
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task created!")
    print("Task ID:", task_id)


def move_task():
    tasks = load_tasks()
    if len(tasks) == 0:
        print("No tasks found.")
        return

    print("\n--- MOVE TASK ---")
    for t in tasks:
        print(t["task_id"], "-", t["title"], "|", t["status"])

    task_id = input("Enter Task ID to move: ").strip().upper()
    task = find_task(tasks, task_id)
    if task is None:
        print("Task ID not found.")
        return

    print("1. To Do")
    print("2. In Progress")
    print("3. Done")
    status_choice = input("Enter new status number: ").strip()

    if status_choice == "1":
        task["status"] = "To Do"
    elif status_choice == "2":
        task["status"] = "In Progress"
    elif status_choice == "3":
        task["status"] = "Done"
    else:
        print("Invalid status choice.")
        return

    save_tasks(tasks)
    print("Task moved to", task["status"])


def edit_task():
    tasks = load_tasks()
    if len(tasks) == 0:
        print("No tasks found.")
        return

    print("\n--- EDIT TASK ---")
    for t in tasks:
        print(t["task_id"], "-", t["title"], "|", t["assigned_to"])

    task_id = input("Enter Task ID to edit: ").strip().upper()
    task = find_task(tasks, task_id)
    if task is None:
        print("Task ID not found.")
        return

    print("Press Enter to keep current value.")
    new_title = input("New title (" + task["title"] + "): ").strip()
    if new_title != "":
        task["title"] = new_title

    new_desc = input("New description (" + task["description"] + "): ").strip()
    if new_desc != "":
        task["description"] = new_desc

    new_member = input("New Member ID (" + task["assigned_to"] + "): ").strip().upper()
    if new_member != "":
        if find_member(new_member) is not None:
            task["assigned_to"] = new_member
        else:
            print("Member ID not found. Keeping old member.")

    save_tasks(tasks)
    print("Task updated.")


def delete_task():
    tasks = load_tasks()
    if len(tasks) == 0:
        print("No tasks found.")
        return

    print("\n--- DELETE TASK ---")
    for t in tasks:
        print(t["task_id"], "-", t["title"], "|", t["status"])

    task_id = input("Enter Task ID to delete: ").strip().upper()
    task = find_task(tasks, task_id)
    if task is None:
        print("Task ID not found.")
        return

    confirm = input("Delete this task? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print("Task deleted.")
    else:
        print("Cancelled.")
