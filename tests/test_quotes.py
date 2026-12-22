
from fastapi.testclient import TestClient

from app.main import app

from app.services import quote_service

def test_quote_calculation(monkeypatch):

    def fake_extract(message):

        return {
            "passengers": 4,
            "days": 5,
            "arrival_date": "Nov 10",
            "destinations": ["Kandy", "Ella"],
            "requested_vehicle_type": "Van",
            "special_requests": [],
            "missing_information": []
        }

    def fake_reply(*args, **kwargs):

        return "Your estimated quotation is $475."

    monkeypatch.setattr(
        quote_service,
        "extract_trip_details",
        fake_extract
    )

    monkeypatch.setattr(
        quote_service,
        "generate_whatsapp_reply",
        fake_reply
    )

    with TestClient(app) as client:

        response = client.post(
            "/generate-quote",
            json={
                "agency_id": "ceylon_heritage",
                "tourist_message": "We need a van for five days."
            }
        )

        assert response.status_code == 200

        result = response.json()

        assert result["status"] == "success"

        assert (
            result["price_breakdown"]["total_price"]
            == 475.0
        )

def test_missing_details(monkeypatch):

    def fake_extract(message):

        return {
            "passengers": None,
            "days": None,
            "arrival_date": None,
            "destinations": [],
            "requested_vehicle_type": None,
            "special_requests": [],
            "missing_information": []
        }

    monkeypatch.setattr(
        quote_service,
        "extract_trip_details",
        fake_extract
    )

    with TestClient(app) as client:

        response = client.post(
            "/generate-quote",
            json={
                "agency_id": "ceylon_heritage",
                "tourist_message": "I want a tour."
            }
        )

        assert response.status_code == 200

        result = response.json()

        assert result["status"] == "needs_information"

        assert result["price_breakdown"] is None