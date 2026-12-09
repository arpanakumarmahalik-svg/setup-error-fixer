from fastapi.testclient import TestClient

from app.main import app


def test_home_returns_200():
    # Check that the app serves its placeholder page.
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
