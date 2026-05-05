"""Test for Health Info API."""
from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

def test_create_and_get_health_info():
    payload = {
        "title": "Test Health Info",
        "summary": "Summary",
        "content": "Content",
        "category": "Nutrition",
        "tags": ["test"],
    }
    response = client.post("/health-info/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]
    info_id = data["id"]
    get_resp = client.get(f"/health-info/{info_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == payload["title"]
