import csv
import os

FILE_NAME = "tasks.csv"
HEADERS = ["id", "title", "priority", "due_date", "status"]
VALID_PRIORITIES = ("High", "Medium", "Low")
VALID_STATUSES = ("Pending", "Done")


class Task:
    def __init__(self, task_id, title, priority="Medium", due_date="Today", status="Pending"):
        self.task_id = str(task_id).strip()
        self.title = str(title).strip()
        self.priority = priority if priority in VALID_PRIORITIES else "Medium"
        self.due_date = str(due_date).strip() or "Today"
        self.status = status if status in VALID_STATUSES else "Pending"

    def to_row(self):
        return [self.task_id, self.title, self.priority, self.due_date, self.status]


def ensure_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(HEADERS)


def load_tasks():
    ensure_csv()
    tasks = []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                title = (row.get("title") or "").strip()
                if title:
                    tasks.append(
                        Task(
                            task_id=row.get("id") or "1",
                            title=title,
                            priority=(row.get("priority") or "Medium").strip().capitalize(),
                            due_date=row.get("due_date") or "Today",
                            status=(row.get("status") or "Pending").strip().capitalize(),
                        )
                    )
    except (OSError, csv.Error):
        return []
    return tasks


def save_tasks(tasks):
    ensure_csv()
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        for task in tasks:
            writer.writerow(task.to_row())