import pytest
import allure
from playwright.sync_api import APIRequestContext

BASE_URL = "https://jsonplaceholder" + ".typicode.com"

@allure.feature("API: Работа с постами")
@allure.title("GET: Получение одного поста по ID")
def test_get_single_post(api_request_context: APIRequestContext):
    response = api_request_context.get(f"{BASE_URL}/posts/1")
    assert response.status == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data

@allure.feature("API: Работа с постами")
@allure.title("GET (Негативный): Запрос несуществующего поста возвращает 404")
def test_get_post_not_found(api_request_context: APIRequestContext):
    response = api_request_context.get(f"{BASE_URL}/posts/999999")
    assert response.status == 404
    assert response.json() == {}

@allure.feature("API: Работа с постами")
@allure.title("POST: Создание нового поста")
def test_create_new_post(api_request_context: APIRequestContext):
    payload = {
        "title": "BCNR33 Nismo build",
        "body": "RB26DETT twin turbo",
        "userId": 1
    }
    response = api_request_context.post(f"{BASE_URL}/posts", data=payload)
    assert response.status == 201
    data = response.json()
    assert data["title"] == "BCNR33 Nismo build"
    assert "id" in data

@allure.feature("API: Работа с постами")
@allure.title("DELETE: Удаление поста")
def test_delete_post(api_request_context: APIRequestContext):
    response = api_request_context.delete(f"{BASE_URL}/posts/1")
    assert response.status == 200

@allure.feature("API: Работа с постами")
@allure.title("PUT: Полное обновление поста")
def test_update_post(api_request_context: APIRequestContext):
    payload = {
        "id": 1,
        "title": "Updated Skyline R33",
        "body": "Stage 2 tune",
        "userId": 1
    }
    response = api_request_context.put(f"{BASE_URL}/posts/1", data=payload)
    assert response.status == 200
    data = response.json()
    assert data["title"] == "Updated Skyline R33"

@allure.feature("API: Работа с постами")
@allure.title("GET: Фильтрация постов по userId=1")
def test_get_posts_by_user(api_request_context: APIRequestContext):
    response = api_request_context.get(f"{BASE_URL}/posts?userId=1")
    assert response.status == 200
    data = response.json()
    assert len(data) == 10
    assert data[0]["userId"] == 1

@allure.feature("API: Работа с постами")
@allure.title("GET (Параметризация): Проверка постов пользователя ID={user_id}")
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_posts_multiple_users(api_request_context: APIRequestContext, user_id: int):
    response = api_request_context.get(f"{BASE_URL}/posts?userId={user_id}")
    assert response.status == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)

@allure.feature("API: Работа с постами")
@allure.title("GET (Headers): Запрос с кастомным Bearer-токеном и заголовками")
def test_get_post_with_auth_headers(api_request_context: APIRequestContext):
    custom_headers = {
        "Authorization": "Bearer fake_qa_portfolio_token_2026",
        "Accept": "application/json"
    }
    response = api_request_context.get(f"{BASE_URL}/posts/1", headers=custom_headers)
    assert response.status == 200
    assert "application/json" in response.headers.get("content-type", "")
    assert response.json()["id"] == 1
