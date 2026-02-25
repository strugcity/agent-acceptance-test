import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routes import items as items_module


@pytest.fixture(autouse=True)
def _reset_storage() -> None:
    """Reset in-memory storage before each test."""
    items_module._items.clear()
    items_module._next_id = 1


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


class TestCreateItem:
    """Tests for POST /items endpoint."""

    def test_create_item_success(self, client: TestClient) -> None:
        """POST /items with valid data returns 201 and the created item."""
        payload = {"name": "Widget", "quantity": 5}

        response = client.post("/items", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data == {"id": 1, "name": "Widget", "quantity": 5}

    def test_create_item_auto_increments_id(self, client: TestClient) -> None:
        """Each created item receives an incrementing integer ID."""
        client.post("/items", json={"name": "First", "quantity": 1})
        response = client.post("/items", json={"name": "Second", "quantity": 2})

        assert response.status_code == 201
        assert response.json()["id"] == 2

    def test_create_item_zero_quantity_returns_422(
        self, client: TestClient
    ) -> None:
        """Quantity of 0 fails Pydantic validation with 422."""
        response = client.post("/items", json={"name": "Bad", "quantity": 0})

        assert response.status_code == 422

    def test_create_item_negative_quantity_returns_422(
        self, client: TestClient
    ) -> None:
        """Negative quantity fails Pydantic validation with 422."""
        response = client.post("/items", json={"name": "Bad", "quantity": -3})

        assert response.status_code == 422

    def test_create_item_missing_name_returns_422(
        self, client: TestClient
    ) -> None:
        """Missing required field 'name' returns 422."""
        response = client.post("/items", json={"quantity": 1})

        assert response.status_code == 422

    def test_create_item_missing_quantity_returns_422(
        self, client: TestClient
    ) -> None:
        """Missing required field 'quantity' returns 422."""
        response = client.post("/items", json={"name": "NoQty"})

        assert response.status_code == 422

    def test_response_matches_envelope(self, client: TestClient) -> None:
        """Response body contains id, name, and quantity keys."""
        response = client.post("/items", json={"name": "Test", "quantity": 10})

        data = response.json()
        assert set(data.keys()) == {"id", "name", "quantity"}
