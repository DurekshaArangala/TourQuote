
from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint():

    with TestClient(app) as client:

        response = client.get("/health")

        assert response.status_code == 200

        assert response.json()["status"] == "healthy"

def test_get_agencies():

    with TestClient(app) as client:

        response = client.get("/agencies/")

        assert response.status_code == 200

        data = response.json()

        assert len(data) == 2

def test_invalid_agency():

    with TestClient(app) as client:

        response = client.get(
            "/agencies/invalid_agency"
        )

        assert response.status_code == 404