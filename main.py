import argparse
from prettytable import PrettyTable
from models.user import User
from models.project import Project
from models.task import Task


def add_user(args):
    user = User(args.name, args.email)
    user.save()
    print(f"User '{args.name}' added with ID {user.id}.")

def add_project(args):
    # Find user by name
    users = User.all()
    user = next((u for u in users if u["name"] == args.user), None)
    if not user:
        print(f"User '{args.user}' not found.")
        return

    project = Project(args.title, description=args.description, due_date=args.due_date, user_id=user["id"])
    project.save()
    print(f"Project '{args.title}' added for user '{args.user}' with ID {project.id}.")

def add_task(args):
    # Find project by title
    projects = Project.all()
    project = next((p for p in projects if p["title"] == args.project), None)
    if not project:
        print(f"Project '{args.project}' not found.")
        return

    task = Task(args.title, project_id=project["id"])
    task.save()
    print(f"Task '{args.title}' added to project '{args.project}' with ID {task.id}.")

def list_users(args):
    users = User.all()
    table = PrettyTable()
    table.field_names = ["ID", "Name", "Email"]
    for u in users:
        table.add_row([u["id"], u["name"], u["email"]])
    print(table)

def list_projects(args):
    projects = Project.all()
    users = User.all()
    table = PrettyTable()
    table.field_names = ["ID", "Title", "User", "Description", "Due Date"]

    for proj in projects:
        user = next((u for u in users if u["id"] == proj["user_id"]), {"name": "Unknown"})
        if args.user and args.user != user["name"]:
            continue
        table.add_row([proj["id"], proj["title"], user["name"], proj.get("description", ""), proj.get("due_date", "")])

    print(table)

def list_tasks(args):
    tasks = Task.all()
    projects = Project.all()
    table = PrettyTable()
    table.field_names = ["ID", "Title", "Status", "Project"]

    for task in tasks:
        project = next((p for p in projects if p["id"] == task["project_id"]), {"title": "Unknown"})
        if args.project and args.project != project["title"]:
            continue
        table.add_row([task["id"], task["title"], task["status"], project["title"]])

    print(table)

def complete_task(args):
    tasks = Task.all()
    task_obj = None
    for t in tasks:
        if t["id"] == args.id:
            task_obj = Task(t["title"], project_id=t["project_id"])
            task_obj.id = t["id"]  # keep the same ID
            break

    if not task_obj:
        print(f"Task with ID {args.id} not found.")
        return

    task_obj.mark_complete()
    print(f"Task '{task_obj.title}' marked as complete.")

def list_all(args):
    users = User.all()
    projects = Project.all()
    tasks = Task.all()

    print("\n=== Users ===")
    user_table = PrettyTable()
    user_table.field_names = ["ID", "Name", "Email"]
    for u in users:
        user_table.add_row([u["id"], u["name"], u["email"]])
    print(user_table)

    print("\n=== Projects ===")
    project_table = PrettyTable()
    project_table.field_names = ["ID", "Title", "User", "Description", "Due Date"]
    for proj in projects:
        user = next((u for u in users if u["id"] == proj["user_id"]), {"name": "Unknown"})
        project_table.add_row([proj["id"], proj["title"], user["name"], proj.get("description", ""), proj.get("due_date", "")])
    print(project_table)

    print("\n=== Tasks ===")
    task_table = PrettyTable()
    task_table.field_names = ["ID", "Title", "Status", "Project"]
    for task in tasks:
        project = next((p for p in projects if p["id"] == task["project_id"]), {"title": "Unknown"})
        task_table.add_row([task["id"], task["title"], task["status"], project["title"]])
    print(task_table)


def main():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add user
    parser_add_user = subparsers.add_parser("add-user")
    parser_add_user.add_argument("--name", required=True)
    parser_add_user.add_argument("--email", required=True)
    parser_add_user.set_defaults(func=add_user)

    # Add project
    parser_add_project = subparsers.add_parser("add-project")
    parser_add_project.add_argument("--user", required=True)
    parser_add_project.add_argument("--title", required=True)
    parser_add_project.add_argument("--description", default="")
    parser_add_project.add_argument("--due_date", default="")
    parser_add_project.set_defaults(func=add_project)

    # Add task
    parser_add_task = subparsers.add_parser("add-task")
    parser_add_task.add_argument("--project", required=True)
    parser_add_task.add_argument("--title", required=True)
    parser_add_task.set_defaults(func=add_task)

    # List users
    parser_list_users = subparsers.add_parser("list-users")
    parser_list_users.set_defaults(func=list_users)

    # List projects
    parser_list_projects = subparsers.add_parser("list-projects")
    parser_list_projects.add_argument("--user", default=None)
    parser_list_projects.set_defaults(func=list_projects)

    # List tasks
    parser_list_tasks = subparsers.add_parser("list-tasks")
    parser_list_tasks.add_argument("--project", default=None)
    parser_list_tasks.set_defaults(func=list_tasks)

    # Complete task
    parser_complete_task = subparsers.add_parser("complete-task")
    parser_complete_task.add_argument("--id", type=int, required=True)
    parser_complete_task.set_defaults(func=complete_task)

    # List everything
    parser_list_all = subparsers.add_parser("list-all")
    parser_list_all.set_defaults(func=list_all)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
