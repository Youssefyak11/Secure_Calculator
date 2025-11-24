from fastapi.testclient import TestClient


def test_register_user(client: TestClient):
    resp = client.post(
        "/users/register",
        json={
            "username": "alice",
            "email": "alice@example.com",
            "password": "supersecret",
        },
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["username"] == "alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data


def test_login_user_success(client: TestClient):
    resp = client.post(
        "/users/login",
        json={
            "username": "alice",
            "password": "supersecret",
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["message"] == "Login successful"
    assert data["username"] == "alice"
    assert "user_id" in data


def test_login_user_invalid_password(client: TestClient):
    resp = client.post(
        "/users/login",
        json={
            "username": "alice",
            "password": "wrongpassword",
        },
    )
    assert resp.status_code == 401
