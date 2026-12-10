import pytest
from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

def test_default_returns():
    #connect test
    response=client.get("/api/simulate")
    assert response.status_code==200

def test_m_out():
    response = client.get("/api/simulate", params={"m": 10})
    assert response.status_code == 422

def test_dt_invalid():
    response = client.get("/api/simulate", params={"dt": 0.03})
    assert response.status_code == 422 

def test_dt_one_ok():
    response=client.get("/api/simulate", params={"dt": 1.0})
    assert response.status_code==200

def test_api():
    response=client.get("/api/simulate", params={"dt": 0.1})
    data=response.json()

    assert data["euler"]["warning"]

