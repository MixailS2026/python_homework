import uuid


class TestProjectsAPI:

    # ================= [POST] /api-v2/projects =================

    def test_create_project_positive(self, api_client):
        """Позитивный: создание проекта с обязательным полем title"""
        title = f"New Project {uuid.uuid4().hex[:8]}"
        response = api_client.create_project({"title": title})

        assert response.status_code == 201
        body = response.json()
        assert "id" in body
        assert isinstance(body["id"], str)

        # Очистка после теста
        api_client.update_project(body["id"], {"deleted": True})

    def test_create_project_negative_empty_title(self, api_client):
        """Негативный: попытка создания проекта без обязательного поля title"""
        response = api_client.create_project({})

        assert response.status_code == 400


    # ================= [GET] /api-v2/projects/{id} =================

    def test_get_project_positive(self, api_client, created_project_id):
        # Позитивный: получение существующего проекта по ID
        response = api_client.get_project(created_project_id)
        assert response.status_code == 200

        body = response.json()
        assert body["id"] == created_project_id
        assert "title" in body

    def test_get_project_negative_non_existent_id(self, api_client):
        # Негативный: запрос проекта с несуществующим UUID
        fake_id = str(uuid.uuid4())
        response = api_client.get_project(fake_id)
        assert response.status_code == 404

    # ================= [PUT] /api-v2/projects/{id} =================

    def test_update_project_positive(self, api_client, created_project_id):
        # Позитивный: изменение названия существующего проекта
        new_title = f"Updated Title {uuid.uuid4().hex[:8]}"
        response = api_client.update_project(created_project_id, {"title": new_title})
        assert response.status_code == 200
        assert response.json()["id"] == created_project_id

        # Дополнительная проверка через GET, что данные реально обновились
        get_response = api_client.get_project(created_project_id)
        assert get_response.status_code == 200
        assert get_response.json()["title"] == new_title

    def test_update_project_negative_invalid_id(self, api_client):
        # Негативный: попытка обновления несуществующего проекта
        fake_id = str(uuid.uuid4())
        response = api_client.update_project(fake_id, {"title": "Valid Title"})
        assert response.status_code == 404
