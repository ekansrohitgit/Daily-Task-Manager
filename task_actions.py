from storage import save_tasks


def _prompt_task_id(prompt_text):
    raw_id = input(prompt_text).strip()
    if not raw_id.isdigit():
        print("Error: Please enter a valid numeric Task ID.")
        return None
    return raw_id


def mark_done(tasks):
    if not tasks:
        print("No tasks available.")
        return

    task_id = _prompt_task_id("Enter Task ID to mark Done: ")
    if task_id is None:
        return

    for t in tasks:
        if t.task_id == task_id:
            if t.status == "Done":
                print("Task is already marked as Done.")
                return
            t.status = "Done"
            save_tasks(tasks)
            print(f"Task #{task_id} marked as Done.")
            return

    print(f"Task ID {task_id} not found.")


def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    task_id = _prompt_task_id("Enter Task ID to delete: ")
    if task_id is None:
        return

    for i, t in enumerate(tasks):
        if t.task_id == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"Deleted Task #{removed.task_id}: {removed.title}")
            return

    print(f"Task ID {task_id} not found.")


def show_summary(tasks):
    total = len(tasks)
    done = sum(1 for t in tasks if t.status == "Done")
    pending = total - done
    high_pending = sum(1 for t in tasks if t.status == "Pending" and t.priority == "High")
    completion_pct = (done / total * 100) if total > 0 else 0.0

    print("\n=== DAILY PROGRESS SUMMARY ===")
    print(f"Total Tasks          : {total}")
    print(f"Completed Tasks      : {done}")
    print(f"Pending Tasks        : {pending}")
    print(f"High-Priority Pending: {high_pending}")
    print(f"Completion Rate      : {completion_pct:.1f}%")