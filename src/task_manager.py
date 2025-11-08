from datetime import datetime, timedelta
from typing import List, Optional
from dataclasses import dataclass
from enum import Enum

class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3

class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

@dataclass
class Task:
    id: int
    title: str
    description: str
    priority: Priority
    status: Status
    created_at: datetime
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None

class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "", 
                 priority: Priority = Priority.MEDIUM,
                 due_date: Optional[datetime] = None) -> Task:
        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            priority=priority,
            status=Status.PENDING,
            created_at=datetime.now(),
            due_date=due_date
        )
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task_status(self, task_id: int, status: Status) -> bool:
        task = self.get_task(task_id)
        if task:
            task.status = status
            if status == Status.COMPLETED:
                task.completed_at = datetime.now()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def list_tasks(self, status: Optional[Status] = None) -> List[Task]:
        if status:
            return [task for task in self.tasks if task.status == status]
        return self.tasks

    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        return [task for task in self.tasks if task.priority == priority]

    def get_overdue_tasks(self) -> List[Task]:
        now = datetime.now()
        return [task for task in self.tasks 
                if task.due_date and task.due_date < now and task.status != Status.COMPLETED]
