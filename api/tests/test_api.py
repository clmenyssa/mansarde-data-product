from fastapi.testclient import TestClient

from main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_arrondissement_11():
    with TestClient(app) as client:
        response = client.get("/arrondissements/11")
    assert response.status_code == 200
    assert response.json()["median_price_m2"] == 9889


def test_arrondissement_21_does_not_exist():
    with TestClient(app) as client:
        response = client.get("/arrondissements/21")
    assert response.status_code == 422


def test_unknown_sale():
    with TestClient(app) as client:
        response = client.get("/sales/2023-0000001")
    assert response.status_code == 404


def test_estimate_of_a_flat_in_the_11th():
    flat = {"arrondissement": 11, "surface_m2": 45, "rooms": 2}
    with TestClient(app) as client:
        response = client.post("/estimate", json=flat)
    assert response.status_code == 200
    assert response.json()["price_eur"] == 437085


def test_estimate_refuses_a_surface_of_2000_m2():
    flat = {"arrondissement": 11, "surface_m2": 2000, "rooms": 2}
    with TestClient(app) as client:
        response = client.post("/estimate", json=flat)
    assert response.status_code == 422
