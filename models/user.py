from utils.storage import load_data, save_data
import os
import json

class User:
    def __init__(self, name, email):
        self.id = self.get_next_id()
        self.name = name
        self.email = email

    @staticmethod
    def get_next_id():
        users = load_data("users.json")
        if not users:
            return 1
        return max(user["id"] for user in users) + 1

    def save(self):
        users = load_data("users.json")
        users.append({
            "id": self.id,
            "name": self.name,
            "email": self.email
        })
        save_data("users.json", users)

    @classmethod
    def all(cls):
        return load_data("users.json")

    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"
