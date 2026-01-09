import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from src.models.user import User


def test_register_user(client: TestClient, session: Session):
    # Test user registration
    response = client.post(
        "/api/auth/register",
        json={
            "email": "test@example.com",
            "first_name": "Test",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["first_name"] == "Test"
    assert "id" in data


def test_login_user(client: TestClient, session: Session):
    # First register a user
    client.post(
        "/api/auth/register",
        json={
            "email": "login@example.com",
            "first_name": "Login",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    # Then try to login
    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@example.com",
            "password": "securepass123"
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_get_current_user(client: TestClient, session: Session):
    # Register and login a user first
    client.post(
        "/api/auth/register",
        json={
            "email": "me@example.com",
            "first_name": "Current",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "me@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Get current user with token
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "me@example.com"
    assert data["first_name"] == "Current"