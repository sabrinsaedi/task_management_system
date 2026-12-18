import json
import os
from task import Task


class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = {}
        self.load_tasks()

    def load_tasks(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data:
                task = Task.from_dict(item)
                self.tasks[task.task_id] = task

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Error: Could not load task data.")

    def save_tasks(self):
        data = [
            task.to_dict()
            for task in self.tasks.values()
        ]

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def add_task(self, task):
        if task.task_id in self.tasks:
            print("Error: Task ID already exists.")
            return

        self.tasks[task.task_id] = task
        self.save_tasks()
        print("Task added successfully!")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        for task in self.tasks.values():
            print(task)

    def search_task(self, task_id):
        task = self.tasks.get(task_id)

        if task:
            print(task)
        else:
            print("Task not found.")

    def update_task(self, task_id, title, description, priority):
        task = self.tasks.get(task_id)

        if not task:
            print("Task not found.")
            return

        task.title = title
        task.description = description
        task.priority = priority

        self.save_tasks()
        print("Task updated successfully!")

    def delete_task(self, task_id):
        if task_id not in self.tasks:
            print("Task not found.")
            return

        del self.tasks[task_id]
        self.save_tasks()
        print("Task deleted successfully!")

    def change_status(self, task_id, status):
        task = self.tasks.get(task_id)

        if not task:
            print("Task not found.")
            return

        task.status = status
        self.save_tasks()
        print("Task status updated successfully!")