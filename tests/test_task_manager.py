import unittest
from src.task_manager import TaskManager, Priority, Status

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task(self):
        task = self.manager.add_task("Test task", "desc", Priority.HIGH)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(len(self.manager.tasks), 1)

    def test_update_status(self):
        task = self.manager.add_task("Test")
        self.manager.update_task_status(task.id, Status.COMPLETED)
        self.assertEqual(task.status, Status.COMPLETED)

if __name__ == '__main__':
    unittest.main()
