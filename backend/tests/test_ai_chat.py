import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session


def test_ai_chat(client: TestClient, session: Session):
    # Register and login a user first
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "aiuser@example.com",
            "first_name": "AI",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "aiuser@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Test AI chat endpoint
    response = client.post(
        "/api/ai/chat",
        json={
            "message": "Hello, how are you?"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "action_performed" in data
    assert "task_ids_affected" in data
    assert "Hello" in data["response"] or "hello" in data["response"]