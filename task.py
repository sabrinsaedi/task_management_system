class Task:
    def __init__(self, task_id, title, description, priority, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["task_id"],
            data["title"],
            data["description"],
            data["priority"],
            data["status"]
        )

    def __str__(self):
        return (
            f"ID: {self.task_id} | "
            f"Title: {self.title} | "
            f"Priority: {self.priority} | "
            f"Status: {self.status}"
        )