import json
from ibm_devops_capstone.app import app

def test_home():
    client = app.test_client()
    res = client.get('/')
    data = json.loads(res.data)
    assert res.status_code == 200
    assert "message" in data

def test_health():
    client = app.test_client()
    res = client.get('/health')
    data = json.loads(res.data)
    assert res.status_code == 200
    assert data["status"] == "UP"
