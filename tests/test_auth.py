
def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser123@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
    assert response.json()["email"] == "testuser123@example.com"


def test_login_user(client):
    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser123@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "testuser123@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_invalid_password(client):
    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser123@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "testuser123@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_register_duplicate_email(client):
    user_data = {
        "name": "Test User",
        "email": "testuser123@example.com",
        "password": "TestPassword123"
    }

    client.post("/auth/register", json=user_data)

    response = client.post("/auth/register", json=user_data)

    assert response.status_code == 409
