from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app
import auth
import models

client = TestClient(app)

def mock_current_user():
    return models.User(id=1, username="test_admin", hashed_password="fake")

def test_get_products_mock():
    with patch("services.product_service.ProductService.get_filtered_products") as mock_filter:
        mock_filter.return_value = [
            {
                "id": 1,
                "name": "Тонер с центеллой",
                "brand": "SKIN1004",
                "price": 1450,
                "picture": "toner.jpg",
                "skin_type": "sensitive",
                "cruelty_free": True,
                "country": "Korea"
            }
        ]

        response = client.get("/products/?skin_type=sensitive&country=Korea&budget=1500")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["brand"] == "SKIN1004"

def test_create_product_mock():
    app.dependency_overrides[auth.get_current_user] = mock_current_user

    with patch("services.product_service.ProductService.create_product") as mock_create:
        mock_create.return_value = {
            "id": 10,
            "name": "Крем с церамидами",
            "brand": "Don't Touch My Skin",
            "price": 1890,
            "picture": None,
            "skin_type": "dry",
            "cruelty_free": True,
            "country": "Russia"
        }

        response = client.post("/products/", json={
            "name": "Крем с церамидами",
            "brand": "Don't Touch My Skin",
            "price": 1890,
            "skin_type": "dry",
            "cruelty_free": True,
            "country": "Russia"
        })
        assert response.status_code == 200
        assert response.json()["id"] == 10

    app.dependency_overrides.clear()

def test_create_product_unauthorized():
    response = client.post("/products/", json={
        "name": "Крем", "brand": "Test", "price": 500,
        "skin_type": "dry", "cruelty_free": False, "country": "Russia"
    })
    assert response.status_code == 401
