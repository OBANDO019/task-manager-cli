import json
from datetime import datetime
from typing import List
from pathlib import Path

from .task_manager import Task, TaskManager, Priority, Status

class Storage:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

    def save_to_json(self, task_manager: TaskManager, filename: str = "tasks.json"):
        filepath = self.data_dir / filename
        tasks_data = []
        
        for task in task_manager.tasks:
            task_data = {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'priority': task.priority.value,
                'status': task.status.value,
                'created_at': task.created_at.isoformat(),
                'due_date': task.due_date.isoformat() if task.due_date else None,
                'completed_at': task.completed_at.isoformat() if task.completed_at else None
            }
            tasks_data.append(task_data)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                'tasks': tasks_data,
                'next_id': task_manager.next_id
            }, f, indent=2, ensure_ascii=False)

    def load_from_json(self, filename: str = "tasks.json") -> TaskManager:
        filepath = self.data_dir / filename
        
        if not filepath.exists():
            return TaskManager()
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        task_manager = TaskManager()
        task_manager.next_id = data['next_id']
        
        for task_data in data['tasks']:
            task = Task(
                id=task_data['id'],
                title=task_data['title'],
                description=task_data['description'],
                priority=Priority(task_data['priority']),
                status=Status(task_data['status']),
                created_at=datetime.fromisoformat(task_data['created_at']),
                due_date=datetime.fromisoformat(task_data['due_date']) if task_data['due_date'] else None,
                completed_at=datetime.fromisoformat(task_data['completed_at']) if task_data['completed_at'] else None
            )
            task_manager.tasks.append(task)
        
        return task_manager
