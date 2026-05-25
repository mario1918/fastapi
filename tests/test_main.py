from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json() == {
        "message": "Hello Mario. This is the root endpoint dict message"
    }


def test_add():
    resp = client.get("/add/2/3")
    assert resp.status_code == 200
    assert resp.json() == {"total": 5}
