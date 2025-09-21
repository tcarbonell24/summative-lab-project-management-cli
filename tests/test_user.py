import pytest
import os
from models.user import User
from utils.storage import save_data

DATA_FILE = "data/users.json"

@pytest.fixture(autouse=True)
def clear_users_file():
    # Reset users.json before each test
    save_data("users.json", [])
    yield
    save_data("users.json", [])

def test_user_creation_and_save():
    user = User("Alex", "alex@example.com")
    user.save()

    users = User.all()
    assert len(users) == 1
    assert users[0]["id"] == 1
    assert users[0]["name"] == "Alex"
    assert users[0]["email"] == "alex@example.com"

def test_user_id_increment():
    u1 = User("Alex", "alex@example.com")
    u1.save()
    u2 = User("Sam", "sam@example.com")
    u2.save()

    users = User.all()
    assert users[0]["id"] == 1
    assert users[1]["id"] == 2
