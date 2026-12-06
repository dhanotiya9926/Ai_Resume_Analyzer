
from pathlib import Path
from io import BytesIO


def get_auth_token(client):
    client.post(
        "/auth/register",
        json={
            "name": "Matching Test User",
            "email": "matching_test@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "matching_test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def create_resume(client, token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    pdf_path = Path("tests/sample_resume.pdf")

    with open(pdf_path, "rb") as pdf:
        pdf_content = pdf.read()

    response = client.post(
        "/resume/upload",
        headers=headers,
        files={
            "file": (
                "test_resume.pdf",
                BytesIO(pdf_content),
                "application/pdf"
            )
        }
    )

    assert response.status_code == 200, response.json()

    return response.json()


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
                "We are looking for a Python backend developer "
                "with Python, FastAPI, SQLAlchemy, PostgreSQL, "
                "REST API, Docker and Git skills."
            )
        }
    )

    assert response.status_code == 201, response.json()

    return response.json()


def test_matching_without_token(client):
    response = client.post(
        "/matching/analyze",
        params={
            "resume_id": 1,
            "job_id": 1
        }
    )

    assert response.status_code == 401


def test_matching_invalid_resume(client):
    token = get_auth_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.post(
        "/matching/analyze",
        params={
            "resume_id": 999999,
            "job_id": 1
        },
        headers=headers
    )

    assert response.status_code == 404


def test_matching_invalid_job(client):
    token = get_auth_token(client)

    resume_data = create_resume(client, token)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.post(
        "/matching/analyze",
        params={
            "resume_id": resume_data["resume_id"],
            "job_id": 999999
        },
        headers=headers
    )

    assert response.status_code == 404


def test_analysis_history_without_token(client):
    response = client.get("/matching/history")

    assert response.status_code == 401


def test_analysis_history_with_token(client):
    token = get_auth_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/matching/history",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_matching_resume_with_job(client):
    token = get_auth_token(client)

    resume_data = create_resume(client, token)
    job_data = create_job(client, token)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.post(
        "/matching/analyze",
        params={
            "resume_id": resume_data["resume_id"],
            "job_id": job_data["job_id"]
        },
        headers=headers
    )

    assert response.status_code == 200, response.json()

    result = response.json()

    assert "analysis_id" in result
    assert "matching_percentage" in result
    assert "matched_skills" in result
    assert "missing_skills" in result
    assert "ats_score" in result
    assert "suggestions" in result


def test_get_analysis_result(client):
    token = get_auth_token(client)

    resume_data = create_resume(client, token)
    job_data = create_job(client, token)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    analyze_response = client.post(
        "/matching/analyze",
        params={
            "resume_id": resume_data["resume_id"],
            "job_id": job_data["job_id"]
        },
        headers=headers
    )

    assert analyze_response.status_code == 200

    analysis_id = analyze_response.json()["analysis_id"]

    response = client.get(
        f"/matching/result/{analysis_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["analysis_id"] == analysis_id
