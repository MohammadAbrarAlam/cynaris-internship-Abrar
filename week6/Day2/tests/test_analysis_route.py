from unittest.mock import patch

from app import app
from Vanna_AI.sql_generator import SQLGenerationError


def test_empty_question_is_rejected_as_bad_request():
    with app.test_client() as client:
        response = client.post("/cia/sql-analyst", json={"question": " "})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Please enter a question."


def test_missing_vanna_sql_is_reported_as_upstream_failure():
    with patch(
        "routes.analysis.generate_sql",
        side_effect=SQLGenerationError("Vanna returned no SQL."),
    ), app.test_client() as client:
        response = client.post(
            "/cia/sql-analyst",
            json={"question": "What is the total sales amount?"},
        )

    assert response.status_code == 502
    assert response.get_json()["error"] == "Vanna returned no SQL."
