
def get_auth_token(client):
    client.post(
        "/auth/register",
        json={
            "name": "Job Test User",
            "email": "job_test@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "job_test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def create_job(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.post(
        "/job/create",
        headers=headers,
        json={
            "title": "Python Backend Developer",
            "company": "Test Company",
            "description": (
                "We are looking for a Python developer "
                "with FastAPI, SQLAlchemy and PostgreSQL skills."
            )
        }
    )

    assert response.status_code == 201, response.json()

    job_data = response.json()

    assert "job_id" in job_data, job_data

    return response


def test_create_job(client):
    token = get_auth_token(client)

    response = create_job(client, token)

    assert response.status_code == 201
    assert response.json()["job_id"] is not None


def test_get_my_jobs(client):
    token = get_auth_token(client)

    create_job(client, token)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/job/user/my-jobs",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


def test_get_job_by_id(client):
    token = get_auth_token(client)

    create_response = create_job(client, token)

    job_data = create_response.json()
    job_id = job_data["job_id"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        f"/job/{job_id}",
        headers=headers
    )

    assert response.status_code == 200


def test_delete_job(client):
    token = get_auth_token(client)

    create_response = create_job(client, token)

    job_data = create_response.json()
    job_id = job_data["job_id"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.delete(
        f"/job/{job_id}",
        headers=headers
    )

    assert response.status_code == 200


def test_create_job_without_token(client):
    response = client.post(
        "/job/create",
        json={
            "title": "Python Developer",
            "company": "Test Company",
            "description": (
                "Looking for Python developer with FastAPI skills."
            )
        }
    )

    assert response.status_code == 401
