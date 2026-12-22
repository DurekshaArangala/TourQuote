
from fastapi.testclient import TestClient

from app.main import app
from app.services import qa_service

def test_southern_coast_only_uses_its_own_policies(
    monkeypatch
):

    captured = {}

    def fake_answer_question(
        agency_name,
        agency_context,
        question
    ):

        captured["agency_name"] = agency_name
        captured["agency_context"] = agency_context

        return "Test answer."

    monkeypatch.setattr(
        qa_service,
        "answer_question",
        fake_answer_question
    )

    with TestClient(app) as client:

        response = client.post(
            "/quote-qa/",
            json={
                "agency_id": "southern_coast",
                "question": "What is included?"
            }
        )

        assert response.status_code == 200

        assert (
            captured["agency_name"]
            == "Southern Coast Tours"
        )

        assert (
            "driver charges"
            in captured["agency_context"]
        )

        assert (
            "English-speaking chauffeur-guide"
            not in captured["agency_context"]
        )