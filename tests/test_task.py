import pytest
from models.task import Task
from utils.storage import save_data

@pytest.fixture(autouse=True)
def clear_tasks_file():
    save_data("tasks.json", [])
    yield
    save_data("tasks.json", [])

def test_task_creation_and_save():
    task = Task("Implement add-task", project_id=1)
    task.save()

    tasks = Task.all()
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Implement add-task"
    assert tasks[0]["status"] == "pending"
    assert tasks[0]["project_id"] == 1

def test_task_id_increment():
    t1 = Task("Implement add-task", project_id=1)
    t1.save()
    t2 = Task("Write tests", project_id=1)
    t2.save()

    tasks = Task.all()
    assert tasks[0]["id"] == 1
    assert tasks[1]["id"] == 2

def test_mark_complete():
    task = Task("Implement add-task", project_id=1)
    task.save()
    task.mark_complete()

    tasks = Task.all()
    assert tasks[0]["status"] == "complete"
