from storage import load_tasks
from task_ops import add_task, view_tasks, search_tasks
from task_actions import mark_done, delete_task, show_summary


def print_menu():
    print("\n==============================")
    print("      DAILY TASK MANAGER      ")
    print("==============================")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Search Tasks")
    print("4. Mark Task as Done")
    print("5. Delete Task")
    print("6. Daily Progress Summary")
    print("7. Exit")


def main():
    tasks = load_tasks()
    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            search_tasks(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            show_summary(tasks)
        elif choice == "7":
            print("All changes are saved in tasks.csv. Exiting.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()