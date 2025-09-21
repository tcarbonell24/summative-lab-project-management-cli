Project Management CLI Tool

Overview:
This is a simple Python command-line tool to manage users, projects, and tasks. You can create users, assign projects to them, add tasks to projects, mark tasks as done, and see all your data. Everything is saved locally using JSON files.

Features:
- Add and manage users
- Create projects for users
- Add tasks to projects
- Mark tasks as complete
- View lists of users, projects, and tasks
- View everything together in one list
- Filter projects by user or tasks by project

Requirements:
- Python 3.13 or higher
- PrettyTable library (for nice tables in the terminal)

Installation:
1. Make sure Python is installed
2. Install dependencies with:
   pip install -r requirements.txt

How to use:
Run python main.py followed by a command. You can also see help with:
   python main.py --help

Commands:
- Add a user:
   python main.py add-user --name "Alex" --email "alex@example.com"

- Add a project for a user:
   python main.py add-project --user "Alex" --title "CLI Tool" --description "Some description" --due_date "YYYY-MM-DD"

- Add a task to a project:
   python main.py add-task --project "CLI Tool" --title "Implement add-task"

- List all users:
   python main.py list-users

- List all projects (optional: filter by user):
   python main.py list-projects
   python main.py list-projects --user "Alex"

- List all tasks (optional: filter by project):
   python main.py list-tasks
   python main.py list-tasks --project "CLI Tool"

- Mark a task complete:
   python main.py complete-task --id 1

- See everything together (users, projects, tasks):
   python main.py list-all

Testing:
You can run unit tests with:
   python -m pytest

Notes:
- IDs for users, projects, and tasks increase automatically
- Projects show the user name, tasks show the project title
- All data is saved in JSON files in the data folder
