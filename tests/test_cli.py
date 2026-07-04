import os
import sys
from unittest.mock import patch

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from cli import (
    view_all_items,
    view_item,
    add_item,
    update_item,
    delete_item,
    search_product,
)


# -----------------------------
# VIEW ALL ITEMS
# -----------------------------
@patch("cli.requests.get")
def test_view_all_items(mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {
            "id": 1,
            "name": "Sugar",
            "barcode": "123456",
            "price": 180,
            "stock": 20
        }
    ]

    view_all_items()


# -----------------------------
# VIEW SINGLE ITEM
# -----------------------------
@patch("cli.requests.get")
@patch("builtins.input", return_value="1")
def test_view_item(mock_input, mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "id": 1,
        "name": "Sugar",
        "barcode": "123456",
        "price": 180,
        "stock": 20
    }

    view_item()


# -----------------------------
# ADD ITEM
# -----------------------------
@patch("cli.requests.post")
@patch("builtins.input", side_effect=[
    "Sugar",
    "123456",
    "180",
    "20"
])
def test_add_item(mock_input, mock_post):

    mock_post.return_value.json.return_value = {
        "message": "Item added successfully"
    }

    add_item()


# -----------------------------
# UPDATE ITEM
# -----------------------------
@patch("cli.requests.patch")
@patch("builtins.input", side_effect=[
    "1",
    "250",
    "30"
])
def test_update_item(mock_input, mock_patch):

    mock_patch.return_value.json.return_value = {
        "message": "Item updated successfully"
    }

    update_item()


# -----------------------------
# DELETE ITEM
# -----------------------------
@patch("cli.requests.delete")
@patch("builtins.input", return_value="1")
def test_delete_item(mock_input, mock_delete):

    mock_delete.return_value.json.return_value = {
        "message": "Item deleted successfully"
    }

    delete_item()


# -----------------------------
# SEARCH PRODUCT
# -----------------------------
@patch("cli.requests.get")
@patch("builtins.input", return_value="123456789")
def test_search_product(mock_input, mock_get):

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "product": {
            "product_name": "Sugar",
            "brands": "Mumias",
            "ingredients": "Sugar",
            "categories": "Food",
            "image": ""
        }
    }

    search_product()