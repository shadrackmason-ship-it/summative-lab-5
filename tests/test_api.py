import os
import sys
import copy
import pytest

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app
from inventory import inventory


# Keep a copy of the original inventory
original_inventory = copy.deepcopy(inventory)


@pytest.fixture
def client():
    app.config["TESTING"] = True

    # Reset inventory before each test
    inventory.clear()
    inventory.extend(copy.deepcopy(original_inventory))

    with app.test_client() as client:
        yield client


# ---------------------------------
# HOME ROUTE
# ---------------------------------
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "Running"


# ---------------------------------
# GET ALL INVENTORY
# ---------------------------------
def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data, list)
    assert len(data) >= 1


# ---------------------------------
# GET SINGLE ITEM
# ---------------------------------
def test_get_single_item(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == 1


# ---------------------------------
# GET INVALID ITEM
# ---------------------------------
def test_get_invalid_item(client):
    response = client.get("/inventory/999")

    assert response.status_code == 404


# ---------------------------------
# ADD ITEM
# ---------------------------------
def test_add_item(client):

    new_item = {
        "name": "Sugar",
        "barcode": "123456789",
        "price": 180,
        "stock": 40
    }

    response = client.post("/inventory", json=new_item)

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Item added successfully"
    assert data["item"]["name"] == "Sugar"


# ---------------------------------
# UPDATE ITEM
# ---------------------------------
def test_update_item(client):

    updated_item = {
        "price": 250,
        "stock": 60
    }

    response = client.patch("/inventory/1", json=updated_item)

    assert response.status_code == 200

    data = response.get_json()

    assert data["item"]["price"] == 250
    assert data["item"]["stock"] == 60


# ---------------------------------
# DELETE ITEM
# ---------------------------------
def test_delete_item(client):

    response = client.delete("/inventory/2")

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Item deleted successfully"


# ---------------------------------
# DELETE INVALID ITEM
# ---------------------------------
def test_delete_invalid_item(client):

    response = client.delete("/inventory/999")

    assert response.status_code == 404