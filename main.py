from projects import create_project, view_projects
from members import add_member, view_members
from tasks import create_task, move_task, edit_task, delete_task
from board import display_board


def display_menu():
    print("\n" + "=" * 45)
    print("          KANBAN TEAM MANAGER")
    print("=" * 45)
    print("1. Create Project")
    print("2. View Projects")
    print("3. Add Team Member")
    print("4. View Team Members")
    print("5. Create Task")
    print("6. View Kanban Board")
    print("7. Move Task")
    print("8. Edit Task")
    print("9. Delete Task")
    print("10. Save and Exit")
    print("=" * 45)


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_project()
        elif choice == "2":
            view_projects()
        elif choice == "3":
            add_member()
        elif choice == "4":
            view_members()
        elif choice == "5":
            create_task()
        elif choice == "6":
            display_board()
        elif choice == "7":
            move_task()
        elif choice == "8":
            edit_task()
        elif choice == "9":
            delete_task()
        elif choice == "10":
            print("Exiting Kanban Team Manager.")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()