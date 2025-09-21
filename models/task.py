from utils.storage import load_data, save_data

class Task:
    def __init__(self, title, status="pending", project_id=None):
        self.id = self.get_next_id()
        self.title = title
        self.status = status
        self.project_id = project_id

    @staticmethod
    def get_next_id():
        tasks = load_data("tasks.json")
        if not tasks:
            return 1
        return max(task["id"] for task in tasks) + 1

    def mark_complete(self):
        self.status = "complete"
        self.update()

    def save(self):
        """Add a new task to JSON"""
        tasks = load_data("tasks.json")
        tasks.append({
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project_id
        })
        save_data("tasks.json", tasks)

    def update(self):
        """Update existing task in JSON"""
        tasks = load_data("tasks.json")
        for t in tasks:
            if t["id"] == self.id:
                t["status"] = self.status
                t["title"] = self.title
                t["project_id"] = self.project_id
        save_data("tasks.json", tasks)

    @classmethod
    def all(cls):
        return load_data("tasks.json")

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"
