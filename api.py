import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"


def get_product_by_barcode(barcode):
    url = f"{BASE_URL}/{barcode}.json"

    headers = {
        "User-Agent": "InventoryManagementSystem/1.0 (Student Flask Project)",
        "Accept": "application/json"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if data.get("status") != 1:
            return {
                "success": False,
                "message": "Product not found."
            }

        product = data.get("product", {})

        return {
            "success": True,
            "product": {
                "product_name": product.get("product_name", "Unknown"),
                "brands": product.get("brands", "Unknown"),
                "ingredients": product.get("ingredients_text", "Not available"),
                "categories": product.get("categories", "Unknown"),
                "image": product.get("image_url", "")
            }
        }

    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "message": f"API Error: {e}"
        }