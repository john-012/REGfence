from fastapi.testclient import TestClient

from demo_app.app import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_user_only_gets_own_tenant_documents():
    response = client.get(
        "/documents/search",
        params={"q": "demo note"},
        headers={"X-User": "alice"},
    )

    assert response.status_code == 200
    results = response.json()["results"]

    assert [document["id"] for document in results] == ["alpha-note"]
    assert "beta" not in str(results).lower()


def test_unknown_user_is_rejected():
    response = client.get(
        "/documents/search",
        params={"q": "demo note"},
        headers={"X-User": "mallory"},
    )

    assert response.status_code == 401
