from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app
import models

client = TestClient(app)

def test_register_success_mock():
    with patch("services.auth_service.AuthService.register_user") as mock_reg:
        mock_reg.return_value = models.User(id=1, username="anna", hashed_password="hashed_secret")

        response = client.post("/register/", json={"username": "anna", "password": "Secret123!"})
        assert response.status_code == 200
        assert response.json() == {"id": 1, "username": "anna"}

def test_register_duplicate_mock():
    with patch("services.auth_service.AuthService.register_user") as mock_reg:
        mock_reg.side_effect = ValueError("Пользователь с таким именем уже существует")

        response = client.post("/register/", json={"username": "anna", "password": "Secret123!"})
        assert response.status_code == 400

def test_register_weak_password():
    weak_passwords = [
        "123",
        "secretpassword",
        "Secret123",
        "12345678!",
    ]
    for pwd in weak_passwords:
        response = client.post("/register/", json={"username": "anna", "password": pwd})
        assert response.status_code == 422

def test_login_mock():
    with patch("services.auth_service.AuthService.authenticate_user") as mock_auth:
        # Успешный вход
        mock_auth.return_value = "fake-jwt-token-123"
        ok_res = client.post("/login/", data={"username": "anna", "password": "Secret123!"})
        assert ok_res.status_code == 200
        assert ok_res.json() == {"access_token": "fake-jwt-token-123", "token_type": "bearer"}

        # Неверный пароль
        mock_auth.return_value = None
        bad_res = client.post("/login/", data={"username": "anna", "password": "WrongPassword1!"})
        assert bad_res.status_code == 401
