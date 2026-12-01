import requests


class ProjectsAPI:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        self.endpoint = f"{self.base_url}/projects"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

    def create_project(self, payload: dict) -> requests.Response:
        """[POST] /api-v2/projects - Создание проекта"""
        return requests.post(self.endpoint, json=payload, headers=self.headers)

    def get_project(self, project_id: str) -> requests.Response:
        """[GET] /api-v2/projects/{id} - Получение проекта по ID"""
        url = f"{self.endpoint}/{project_id}"
        return requests.get(url, headers=self.headers)

    def update_project(self, project_id: str, payload: dict) -> requests.Response:
        """[PUT] /api-v2/projects/{id} - Изменение проекта по ID"""
        url = f"{self.endpoint}/{project_id}"
        return requests.put(url, json=payload, headers=self.headers)
