import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from uuid import uuid4
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_user_crud():
    email = f"test-{uuid4().hex}@example.com"
    user_data = {
        "first_name": "Test",
        "last_name": "User",
        "email": email,
        "password": "TestPass123!"
    }

    # Create
    response = client.post("/users/register", json=user_data)
    assert response.status_code == 200
    user_id = response.json()["id"]

    # Read one
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["email"] == email

    # Read all
    response = client.get("/users")
    assert response.status_code == 200
    assert any(user["id"] == user_id for user in response.json())

    # Update
    updated_data = {
        "first_name": "Updated",
        "last_name": "User",
        "email": f"updated-{uuid4().hex}@example.com"
    }
    response = client.put(f"/users/{user_id}", json=updated_data)
    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"

    # Delete
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200

    # Confirm deletion
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 404