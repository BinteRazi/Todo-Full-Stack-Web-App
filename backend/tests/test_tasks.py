import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from uuid import UUID
import json


def test_create_task(client: TestClient, session: Session):
    # Register and login a user first
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "taskuser@example.com",
            "first_name": "Task",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    user_id = register_response.json()["id"]
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "taskuser@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Create a task
    response = client.post(
        f"/api/users/{user_id}/tasks",
        json={
            "title": "Test Task",
            "description": "Test Description",
            "priority": "medium"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["priority"] == "medium"
    assert "id" in data


def test_get_tasks(client: TestClient, session: Session):
    # Register and login a user first
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "gettaskuser@example.com",
            "first_name": "GetTask",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    user_id = register_response.json()["id"]
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "gettaskuser@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Create a task first
    create_response = client.post(
        f"/api/users/{user_id}/tasks",
        json={
            "title": "Get Test Task",
            "description": "Get Test Description",
            "priority": "high"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    task_id = create_response.json()["id"]
    
    # Get the task
    response = client.get(
        f"/api/users/{user_id}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Get Test Task"
    assert data["description"] == "Get Test Description"
    assert data["priority"] == "high"


def test_update_task(client: TestClient, session: Session):
    # Register and login a user first
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "updatetaskuser@example.com",
            "first_name": "UpdateTask",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    user_id = register_response.json()["id"]
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "updatetaskuser@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Create a task first
    create_response = client.post(
        f"/api/users/{user_id}/tasks",
        json={
            "title": "Original Task",
            "description": "Original Description",
            "priority": "low"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    task_id = create_response.json()["id"]
    
    # Update the task
    response = client.put(
        f"/api/users/{user_id}/tasks/{task_id}",
        json={
            "title": "Updated Task",
            "description": "Updated Description",
            "priority": "high"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["description"] == "Updated Description"
    assert data["priority"] == "high"


def test_delete_task(client: TestClient, session: Session):
    # Register and login a user first
    register_response = client.post(
        "/api/auth/register",
        json={
            "email": "deletetaskuser@example.com",
            "first_name": "DeleteTask",
            "last_name": "User",
            "password": "securepass123"
        }
    )
    
    user_id = register_response.json()["id"]
    
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "deletetaskuser@example.com",
            "password": "securepass123"
        }
    )
    
    token = login_response.json()["access_token"]
    
    # Create a task first
    create_response = client.post(
        f"/api/users/{user_id}/tasks",
        json={
            "title": "Task to Delete",
            "description": "Description to Delete",
            "priority": "medium"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    task_id = create_response.json()["id"]
    
    # Delete the task
    response = client.delete(
        f"/api/users/{user_id}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    
    # Verify the task is deleted by trying to get it
    get_response = client.get(
        f"/api/users/{user_id}/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert get_response.status_code == 404