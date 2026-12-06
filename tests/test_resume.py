
from io import BytesIO
from pathlib import Path


def get_auth_token(client):
    client.post(
        "/auth/register",
        json={
            "name": "Resume Test User",
            "email": "resume_test@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "resume_test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def get_sample_pdf():
    pdf_path = Path("tests/sample_resume.pdf")

    with open(pdf_path, "rb") as pdf:
        return pdf.read()


def test_upload_resume(client):
    token = get_auth_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    pdf_content = get_sample_pdf()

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

    assert response.status_code == 200


def test_get_my_resumes(client):
    token = get_auth_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/resume/user/my-resumes",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_upload_resume_without_token(client):
    pdf_content = get_sample_pdf()

    response = client.post(
        "/resume/upload",
        files={
            "file": (
                "test_resume.pdf",
                BytesIO(pdf_content),
                "application/pdf"
            )
        }
    )

    assert response.status_code == 401
