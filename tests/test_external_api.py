import os
import sys
import requests
from unittest.mock import patch

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from api import get_product_by_barcode


# ---------------------------------
# SUCCESSFUL API RESPONSE
# ---------------------------------
@patch("api.requests.get")
def test_get_product_success(mock_get):

    mock_response = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "ingredients_text": "Filtered water, almonds",
            "categories": "Plant-based drinks",
            "image_url": "https://example.com/image.jpg"
        }
    }

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = mock_response
    mock_get.return_value.raise_for_status.return_value = None

    result = get_product_by_barcode("737628064502")

    assert result["success"] is True
    assert result["product"]["product_name"] == "Organic Almond Milk"
    assert result["product"]["brands"] == "Silk"


# ---------------------------------
# PRODUCT NOT FOUND
# ---------------------------------
@patch("api.requests.get")
def test_product_not_found(mock_get):

    mock_response = {
        "status": 0
    }

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = mock_response
    mock_get.return_value.raise_for_status.return_value = None

    result = get_product_by_barcode("000000000000")

    assert result["success"] is False
    assert result["message"] == "Product not found."


# ---------------------------------
# API CONNECTION ERROR
# ---------------------------------
@patch("api.requests.get")
def test_api_connection_error(mock_get):

    mock_get.side_effect = requests.exceptions.RequestException(
        "Connection failed"
    )

    result = get_product_by_barcode("123456789")

    assert result["success"] is False
    assert "API Error" in result["message"]