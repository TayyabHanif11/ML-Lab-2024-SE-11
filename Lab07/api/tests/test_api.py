from fastapi.testclient import TestClient

from api.main import app

with TestClient(app) as client:

    def test_health():
        assert client.get("/health").json() == {"status": "ok"}

    def test_options():
        assert "Civic" in client.get("/options").json()["model"]

    def test_good_request():
        r = client.post("/predict", json={"model": "Civic", "year": 2016, "km_driven": 60000, "fuel": "Petrol"})
        assert r.status_code == 200
        assert abs(r.json()["estimated_price_lakh"] - 20.01) < 0.05

    def test_bad_model_rejected():
        r = client.post("/predict", json={"model": "Ferrari", "year": 2016, "km_driven": 60000, "fuel": "Petrol"})
        assert r.status_code == 422

    def test_bad_year_rejected():
        r = client.post("/predict", json={"model": "Civic", "year": 1990, "km_driven": 60000, "fuel": "Petrol"})
        assert r.status_code == 422
