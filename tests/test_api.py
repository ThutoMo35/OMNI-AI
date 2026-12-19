from fastapi.testclient import TestClient

from omnibrain.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_status_endpoint():
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["project"] == "Omnibrain AI"


def test_create_and_retrieve_problem():
    payload = {
        "title": "Investigate antimicrobial resistance",
        "description": "Assess evidence and research gaps in a defined pathogen system.",
        "domain": "biology",
    }
    created = client.post("/api/v1/problems", json=payload)
    assert created.status_code == 201
    record = created.json()
    assert record["status"] == "submitted"
    assert len(record["research_plan"]["stages"]) >= 3

    fetched = client.get(f"/api/v1/problems/{record['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == record["id"]


def test_unknown_problem_returns_404():
    response = client.get("/api/v1/problems/not-a-real-id")
    assert response.status_code == 404
