import json

FILE_PATH = "data/projects.json"


def load_projects():
    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_projects(projects):
    with open(FILE_PATH, "w") as file:
        json.dump(projects, file, indent=4)


def generate_project_id(projects):
    if len(projects) == 0:
        return "P001"
    last_id = projects[-1]["project_id"]
    number = int(last_id[1:]) + 1
    return "P" + str(number).zfill(3)


def find_project(project_id):
    project_id = project_id.strip().upper()
    projects = load_projects()
    for p in projects:
        if p["project_id"].upper() == project_id:
            return p
    return None


def create_project():
    projects = load_projects()
    print("\n--- CREATE PROJECT ---")
    name = input("Enter project name: ").strip()
    description = input("Enter project description: ").strip()

    if name == "":
        print("Project name cannot be empty.")
        return

    project_id = generate_project_id(projects)
    new_project = {
        "project_id": project_id,
        "project_name": name,
        "description": description
    }

    projects.append(new_project)
    save_projects(projects)
    print("Project created successfully!")
    print("Project ID:", project_id)


def view_projects():
    projects = load_projects()
    print("\n--- ALL PROJECTS ---")
    if len(projects) == 0:
        print("No projects found.")
        return

    for p in projects:
        print(p["project_id"], "-", p["project_name"], "|", p["description"])
