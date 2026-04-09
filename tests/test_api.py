from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_employee():
    res = client.get("/employees/1")
    assert res.status_code == 200
    assert res.json()["name"] == "sunil"

def test_get_salary():
    res = client.get("/employees/1/salary")
    assert res.status_code == 200
    assert res.json()["net_salary"] == 8000