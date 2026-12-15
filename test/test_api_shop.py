from playwright.sync_api import APIRequestContext


def test_get_single_post(api_request_context: APIRequestContext):
    response = api_request_context.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data


def test_get_post_not_found(api_request_context: APIRequestContext):
    response = api_request_context.get("https://jsonplaceholder.typicode.com/posts/999999")
    assert response.status == 404

def test_create_new_post(api_request_context: APIRequestContext):
    payload = {
        "title": "BCNR33 Nismo build",
        "body": "RB26DETT twin turbo",
        "userId": 1
    }
    
    response = api_request_context.post("https://jsonplaceholder.typicode.com/posts", data=payload)
    
    assert response.status == 201
    data = response.json()
    assert data["title"] == "BCNR33 Nismo build"
    assert "id" in data

def test_delete_post(api_request_context: APIRequestContext):
    response = api_request_context.delete("https://jsonplaceholder.typicode.com/posts/1")

    assert response.status == 200

def test_update_post(api_request_context: APIRequestContext):
    payload = {
    "id": 1,
    "title": "Updated Skyline R33",
    "body": "Stage 2 tune",
    "userId": 1
}
    response = api_request_context.put("https://jsonplaceholder.typicode.com/posts/1" ,data=payload)
    assert response.status == 200
    data = response.json()
    assert data["title"] == "Updated Skyline R33"

def test_get_posts_by_user(api_request_context: APIRequestContext):
    response = api_request_context.get("https://jsonplaceholder.typicode.com/posts?userId=1")
    assert response.status == 200
    data = response.json()
    assert len(data) == 10
    assert data[0]["userId"] == 1

import pytest

@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_posts_multiple_users(api_request_context, user_id):
    response = api_request_context.get(f"https://jsonplaceholder.typicode.com/posts?userId={user_id}")
    assert response.status == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)

def test_get_non_existent_post_returns_404(api_request_context):
    base_url = "https://jsonplaceholder.typicode.com/posts/99999"
    response = api_request_context.get(f"{base_url}/posts/99999")
    assert response.status == 404
    assert response.json() == {}
