from tasks import load_tasks
from members import load_members


def get_member_name(member_id, members):
    for m in members:
        if m["member_id"] == member_id:
            return m["name"]
    return member_id


def display_board():
    tasks = load_tasks()
    members = load_members()

    todo = []
    in_progress = []
    done = []

    for t in tasks:
        if t["status"] == "To Do":
            todo.append(t)
        elif t["status"] == "In Progress":
            in_progress.append(t)
        elif t["status"] == "Done":
            done.append(t)

    print("\n" + "=" * 60)
    print("                  KANBAN BOARD")
    print("=" * 60)

    print("\nTO DO:")
    if len(todo) == 0:
        print("  (empty)")
    for t in todo:
        name = get_member_name(t["assigned_to"], members)
        print(" ", t["task_id"], "-", t["title"], "(" + name + ")")

    print("\nIN PROGRESS:")
    if len(in_progress) == 0:
        print("  (empty)")
    for t in in_progress:
        name = get_member_name(t["assigned_to"], members)
        print(" ", t["task_id"], "-", t["title"], "(" + name + ")")

    print("\nDONE:")
    if len(done) == 0:
        print("  (empty)")
    for t in done:
        name = get_member_name(t["assigned_to"], members)
        print(" ", t["task_id"], "-", t["title"], "(" + name + ")")

    print("\n" + "-" * 60)
    print("Total Tasks:", len(tasks))
    print("=" * 60)
