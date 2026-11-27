
# Daily Task Manager

## About the Project
Daily Task Manager is a Python-based application developed to help students manage their daily tasks in one place. It makes it easier to organise college assignments, personal work and other responsibilities. Users can add tasks, set priorities, search tasks, mark them as completed and check their daily progress. All task details are saved in a CSV file.

## Objectives
- Make daily task management easier.
- Keep all tasks organised in one place.
- Help users identify high-priority tasks.
- Track completed and pending tasks.
- Store task information for future use.

## Features
- Add new tasks with a title, priority and due date.
- View all saved tasks.
- Search tasks by title, priority or status.
- Mark tasks as completed.
- Delete tasks when they are no longer required.
- View a daily progress summary.
- Check total, completed and pending tasks.
- Automatically save task information in a CSV file.

## Technologies Used
- Python 3
- CSV Module
- OS Module
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Daily-Task-Manager/
│
├── main.py           # Main program and menu
├── storage.py        # Task class and CSV file handling
├── task_ops.py       # Add, view and search tasks
├── task_actions.py   # Complete, delete and summary functions
├── tasks.csv         # Stores task information
└── README.md         # Project documentation
```

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/ekansrohitgit/Daily-Task-Manager.git
```

**2. Open the project folder**

```bash
cd Daily-Task-Manager
```

**3. Run the application**

```bash
python main.py
```

No external libraries are required. The project uses built-in Python modules.

## Application Menu

```text
==============================
      DAILY TASK MANAGER
==============================
1. Add Task
2. View All Tasks
3. Search Tasks
4. Mark Task as Done
5. Delete Task
6. Daily Progress Summary
7. Exit

Choose an option (1-7):
```

## Data Storage

The project uses `tasks.csv` to store task information. Each task contains:

| Field | Description |
|---|---|
| ID | Unique task identification number |
| Title | Name of the task |
| Priority | High, Medium or Low |
| Due Date | Task due date |
| Status | Pending or Done |

The CSV file is automatically created if it does not already exist.

## Team Members and Contributions

This project was developed by a team of four members. Work was divided according to different parts of the application.

| S. No. | Team Member | Enrollment Number | Contribution |
|:---:|---|---|---|
| 1 | **Rohit Kumar** (Team Leader) | S26CSEU0678 | Project planning, main program, menu design, module integration, overall coordination and GitHub management. |
| 2 | **Aryaman Srivastava** | S26CSEU0674 | Task creation, viewing tasks and search functionality. |
| 3 | **Harshit Pandey** | S26CSEU0703 | Marking tasks as completed, deleting tasks and daily progress summary. |
| 4 | **Sparsh Kaushik** | S26CSEU0697 | CSV file handling, loading and saving task data, and Task class implementation. |

All four members contributed to the development and completion of the project.

## What We Learned

During this project, we learned how to use Python functions, classes, modules, loops, conditional statements and file handling. We also understood how to divide a program into different files, store information using CSV and work together as a team.

## Future Scope

In future versions, we would like to improve the application by adding:

- **Edit Tasks:** Allow users to update existing task details.
- **Automatic Reminders:** Notify users about approaching deadlines.
- **Better Date Handling:** Add proper date validation and overdue task detection.
- **Task Sorting:** Arrange tasks according to priority and due date.
- **Graphical Interface:** Make the application easier to use with a GUI.

## Conclusion

Daily Task Manager is a simple project that provides a useful way to organise everyday tasks. Through this project, we applied our Python programming knowledge to build an application with separate modules and CSV-based storage. Working on it also helped us improve our coding and teamwork skills.

---

**Project Name:** Daily Task Manager  
**Programming Language:** Python 3  
**Project Type:** College Team Project
