import unittest
import json
from apps import app, cars


@unittest.fixture
def client():
    """Set up a test client and reset car data before each test."""
    app.config["TESTING"] = True

    # Reset cars list to original state before each test
    cars.clear()
    cars.extend([
        {"id": 1, "make": "Toyota", "model": "Camry", "year": 2022, "color": "Silver", "price": 26000},
        {"id": 2, "make": "Honda", "model": "Civic", "year": 2023, "color": "Blue", "price": 24000},
        {"id": 3, "make": "Ford", "model": "Mustang", "year": 2021, "color": "Red", "price": 38000},
        {"id": 4, "make": "Chevrolet", "model": "Corvette", "year": 2023, "color": "Yellow", "price": 65000},
        {"id": 5, "make": "BMW", "model": "M3", "year": 2022, "color": "Black", "price": 72000},
    ])

    with app.test_client() as client:
        yield client


# ── Health check ──────────────────────────────────────────────
class TestIndex:
    def test_index_returns_200(self, client):
        res = client.get("/")
        assert res.status_code == 200

    def test_index_message(self, client):
        data = json.loads(res := client.get("/")).get_json()
        assert "message" in data
        assert "Cars API" in data["message"]

    def test_index_lists_endpoints(self, client):
        data = client.get("/").get_json()
        assert "endpoints" in data
        assert len(data["endpoints"]) > 0


# ── GET /cars ─────────────────────────────────────────────────
class TestGetAllCars:
    def test_returns_200(self, client):
        res = client.get("/cars")
        assert res.status_code == 200

    def test_returns_all_cars(self, client):
        data = client.get("/cars").get_json()
        assert data["count"] == 5
        assert len(data["cars"]) == 5

    def test_filter_by_make(self, client):
        data = client.get("/cars?make=Toyota").get_json()
        assert data["count"] == 1
        assert data["cars"][0]["make"] == "Toyota"

    def test_filter_by_make_case_insensitive(self, client):
        data = client.get("/cars?make=toyota").get_json()
        assert data["count"] == 1

    def test_filter_no_match_returns_empty(self, client):
        data = client.get("/cars?make=Ferrari").get_json()
        assert data["count"] == 0
        assert data["cars"] == []


# ── GET /cars/<id> ────────────────────────────────────────────
class TestGetCarById:
    def test_get_existing_car(self, client):
        res = client.get("/cars/1")
        assert res.status_code == 200
        data = res.get_json()
        assert data["id"] == 1
        assert data["make"] == "Toyota"

    def test_get_another_car(self, client):
        data = client.get("/cars/3").get_json()
        assert data["model"] == "Mustang"

    def test_get_nonexistent_car_returns_404(self, client):
        res = client.get("/cars/999")
        assert res.status_code == 404

    def test_404_contains_error_message(self, client):
        data = client.get("/cars/999").get_json()
        assert "error" in data


# ── POST /cars ────────────────────────────────────────────────
class TestAddCar:
    valid_car = {
        "make": "Tesla",
        "model": "Model 3",
        "year": 2024,
        "color": "White",
        "price": 42000,
    }

    def test_add_car_returns_201(self, client):
        res = client.post("/cars", json=self.valid_car)
        assert res.status_code == 201

    def test_add_car_returns_new_car(self, client):
        data = client.post("/cars", json=self.valid_car).get_json()
        assert data["make"] == "Tesla"
        assert data["model"] == "Model 3"
        assert "id" in data

    def test_add_car_increments_count(self, client):
        client.post("/cars", json=self.valid_car)
        data = client.get("/cars").get_json()
        assert data["count"] == 6

    def test_add_car_missing_field_returns_400(self, client):
        incomplete = {"make": "Tesla", "model": "Model S"}
        res = client.post("/cars", json=incomplete)
        assert res.status_code == 400

    def test_add_car_missing_field_error_message(self, client):
        incomplete = {"make": "Tesla"}
        data = client.post("/cars", json=incomplete).get_json()
        assert "error" in data
        assert "Missing fields" in data["error"]


# ── PUT /cars/<id> ────────────────────────────────────────────
class TestUpdateCar:
    def test_update_existing_car_returns_200(self, client):
        res = client.put("/cars/1", json={"color": "Gold"})
        assert res.status_code == 200

    def test_update_changes_field(self, client):
        client.put("/cars/1", json={"color": "Gold"})
        data = client.get("/cars/1").get_json()
        assert data["color"] == "Gold"

    def test_update_multiple_fields(self, client):
        client.put("/cars/2", json={"price": 27000, "year": 2024})
        data = client.get("/cars/2").get_json()
        assert data["price"] == 27000
        assert data["year"] == 2024

    def test_update_preserves_other_fields(self, client):
        client.put("/cars/1", json={"color": "Gold"})
        data = client.get("/cars/1").get_json()
        assert data["make"] == "Toyota"  # unchanged

    def test_update_nonexistent_car_returns_404(self, client):
        res = client.put("/cars/999", json={"color": "Pink"})
        assert res.status_code == 404


# ── DELETE /cars/<id> ─────────────────────────────────────────
class TestDeleteCar:
    def test_delete_existing_car_returns_200(self, client):
        res = client.delete("/cars/1")
        assert res.status_code == 200

    def test_delete_removes_car(self, client):
        client.delete("/cars/1")
        res = client.get("/cars/1")
        assert res.status_code == 404

    def test_delete_reduces_count(self, client):
        client.delete("/cars/1")
        data = client.get("/cars").get_json()
        assert data["count"] == 4

    def test_delete_success_message(self, client):
        data = client.delete("/cars/1").get_json()
        assert "message" in data
        assert "deleted" in data["message"].lower()

    def test_delete_nonexistent_car_returns_404(self, client):
        res = client.delete("/cars/999")
        assert res.status_code == 404
