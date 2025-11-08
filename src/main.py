import argparse
from datetime import datetime
from .task_manager import TaskManager, Priority, Status
from .storage import Storage

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('-d', '--description', help='Task description', default='')
    add_parser.add_argument('-p', '--priority', choices=['low', 'medium', 'high'], 
                          default='medium', help='Task priority')
    add_parser.add_argument('--due-date', help='Due date (YYYY-MM-DD)')

    list_parser = subparsers.add_parser('list', help='List tasks')
    list_parser.add_argument('--status', choices=['pending', 'in_progress', 'completed'],
                           help='Filter by status')
    list_parser.add_argument('--priority', choices=['low', 'medium', 'high'],
                           help='Filter by priority')

    update_parser = subparsers.add_parser('update', help='Update task status')
    update_parser.add_argument('task_id', type=int, help='Task ID')
    update_parser.add_argument('status', choices=['pending', 'in_progress', 'completed'],
                             help='New status')

    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='Task ID to delete')

    args = parser.parse_args()
    storage = Storage()
    task_manager = storage.load_from_json()

    if args.command == 'add':
        priority_map = {'low': Priority.LOW, 'medium': Priority.MEDIUM, 'high': Priority.HIGH}
        due_date = datetime.strptime(args.due_date, '%Y-%m-%d') if args.due_date else None
        task = task_manager.add_task(args.title, args.description, priority_map[args.priority], due_date)
        print(f"Task added successfully (ID: {task.id})")

    elif args.command == 'list':
        tasks = task_manager.list_tasks()
        if args.status:
            status_map = {'pending': Status.PENDING, 'in_progress': Status.IN_PROGRESS, 'completed': Status.COMPLETED}
            tasks = [t for t in tasks if t.status == status_map[args.status]]
        if args.priority:
            priority_map = {'low': Priority.LOW, 'medium': Priority.MEDIUM, 'high': Priority.HIGH}
            tasks = [t for t in tasks if t.priority == priority_map[args.priority]]
        for task in tasks:
            print(f"{task.id}: {task.title} [{task.status.value}] - Priority: {task.priority.name}")

    elif args.command == 'update':
        status_map = {'pending': Status.PENDING, 'in_progress': Status.IN_PROGRESS, 'completed': Status.COMPLETED}
        if task_manager.update_task_status(args.task_id, status_map[args.status]):
            print(f"Task {args.task_id} updated to {args.status}")
        else:
            print(f"Task {args.task_id} not found")

    elif args.command == 'delete':
        if task_manager.delete_task(args.task_id):
            print(f"Task {args.task_id} deleted")
        else:
            print(f"Task {args.task_id} not found")

    storage.save_to_json(task_manager)

if __name__ == "__main__":
    main()
