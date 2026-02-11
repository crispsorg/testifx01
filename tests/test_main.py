"""Tests for main application."""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_and_get_item():
    """Test creating and retrieving an item."""
    # Create item
    item_data = {"name": "Test Item", "price": 9.99}
    response = client.post("/items/", json=item_data)
    assert response.status_code == 201
    created_item = response.json()
    assert created_item["name"] == item_data["name"]
    assert created_item["price"] == item_data["price"]
    assert "id" in created_item

    # Get item
    item_id = created_item["id"]
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id


def test_get_nonexistent_item():
    """Test getting a nonexistent item."""
    response = client.get("/items/99999")
    assert response.status_code == 404
