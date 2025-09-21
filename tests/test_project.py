import pytest
from models.project import Project
from utils.storage import save_data

@pytest.fixture(autouse=True)
def clear_projects_file():
    save_data("projects.json", [])
    yield
    save_data("projects.json", [])

def test_project_creation_and_save():
    project = Project("CLI Tool", user_id=1)
    project.save()

    projects = Project.all()
    assert len(projects) == 1
    assert projects[0]["id"] == 1
    assert projects[0]["title"] == "CLI Tool"
    assert projects[0]["user_id"] == 1

def test_project_id_increment():
    p1 = Project("CLI Tool", user_id=1)
    p1.save()
    p2 = Project("Website", user_id=2)
    p2.save()

    projects = Project.all()
    assert projects[0]["id"] == 1
    assert projects[1]["id"] == 2
