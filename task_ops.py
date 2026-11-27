from storage import Task, save_tasks


def next_id(tasks):
    numeric_ids = []
    for t in tasks:
        if str(t.task_id).isdigit():
            numeric_ids.append(int(t.task_id))
    return (max(numeric_ids) + 1) if numeric_ids else 1


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return

    priority = input("Priority (High/Medium/Low) [Medium]: ").strip().capitalize()
    if not priority:
        priority = "Medium"
    elif priority not in ("High", "Medium", "Low"):
        print("Invalid priority. Defaulting to Medium.")
        priority = "Medium"

    due_date = input("Due date [Today]: ").strip() or "Today"
    task = Task(next_id(tasks), title, priority, due_date, "Pending")
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added Task #{task.task_id}: {task.title}")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\nID  | Priority | Status  | Due Date   | Title")
    print("-" * 58)
    for t in tasks:
        print(f"{t.task_id:<3} | {t.priority:<8} | {t.status:<7} | {t.due_date:<10} | {t.title}")


def search_tasks(tasks):
    if not tasks:
        print("No tasks available to search.")
        return

    keyword = input("Enter title keyword, priority, or status: ").strip().lower()
    if not keyword:
        print("Error: Search keyword cannot be empty.")
        return

    matches = [
        t for t in tasks
        if keyword in t.title.lower()
        or keyword in t.priority.lower()
        or keyword in t.status.lower()
    ]
    if not matches:
        print("No matching tasks found.")
        return

    print(f"\nFound {len(matches)} matching task(s):")
    view_tasks(matches)