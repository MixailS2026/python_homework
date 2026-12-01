import os
import uuid
import pytest
from dotenv import load_dotenv
from projects_api import ProjectsAPI

load_dotenv()


@pytest.fixture(scope="session")
def api_client() -> ProjectsAPI:
    base_url = os.getenv("BASE_URL", "https://yougile.com/api-v2")
    token = os.getenv("API_TOKEN")
    if not token:
        pytest.fail("Не задан API_TOKEN в переменных окружения или файле .env")
    return ProjectsAPI(base_url=base_url, token=token)


@pytest.fixture
def created_project_id(api_client):
    title = f"Test Project {uuid.uuid4().hex[:8]}"
    response = api_client.create_project({"title": title})
    assert response.status_code == 201
    project_id = response.json()["id"]

    yield project_id

    api_client.update_project(project_id, {"deleted": True})
