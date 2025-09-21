from utils.storage import load_data, save_data

class Project:
    def __init__(self, title, description="", due_date="", user_id=None):
        self.id = self.get_next_id()
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id

    @staticmethod
    def get_next_id():
        projects = load_data("projects.json")
        if not projects:
            return 1
        return max(proj["id"] for proj in projects) + 1

    def save(self):
        projects = load_data("projects.json")
        projects.append({
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": self.user_id
        })
        save_data("projects.json", projects)

    @classmethod
    def all(cls):
        return load_data("projects.json")

    def __repr__(self):
        return f"Project(id={self.id}, title='{self.title}', user_id={self.user_id})"
