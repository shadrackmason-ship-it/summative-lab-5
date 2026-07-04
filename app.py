from flask import Flask, jsonify, request
from inventory import inventory
from api import get_product_by_barcode

app = Flask(__name__)


# -----------------------------
# HOME
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Inventory Management REST API",
        "status": "Running",
        "endpoints": [
            "GET /inventory",
            "GET /inventory/<id>",
            "POST /inventory",
            "PATCH /inventory/<id>",
            "DELETE /inventory/<id>",
            "GET /product/<barcode>"
        ]
    })


# -----------------------------
# GET ALL ITEMS
# -----------------------------
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200


# -----------------------------
# GET ONE ITEM
# -----------------------------
@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item), 200


# -----------------------------
# ADD ITEM
# -----------------------------
@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON data received"}), 400

    required_fields = ["name", "barcode", "price", "stock"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    new_item = {
        "id": max((item["id"] for item in inventory), default=0) + 1,
        "name": data["name"],
        "barcode": data["barcode"],
        "price": data["price"],
        "stock": data["stock"]
    }

    inventory.append(new_item)

    return jsonify({
        "message": "Item added successfully",
        "item": new_item
    }), 201


# -----------------------------
# UPDATE ITEM
# -----------------------------
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON data received"}), 400

    item["name"] = data.get("name", item["name"])
    item["barcode"] = data.get("barcode", item["barcode"])
    item["price"] = data.get("price", item["price"])
    item["stock"] = data.get("stock", item["stock"])

    return jsonify({
        "message": "Item updated successfully",
        "item": item
    }), 200


# -----------------------------
# DELETE ITEM
# -----------------------------
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    inventory.remove(item)

    return jsonify({
        "message": "Item deleted successfully"
    }), 200


# -----------------------------
# OPENFOODFACTS PRODUCT LOOKUP
# -----------------------------
@app.route("/product/<barcode>", methods=["GET"])
def get_product(barcode):

    result = get_product_by_barcode(barcode)

    if result["success"]:
        return jsonify(result), 200

    # External API failed
    if result["message"].startswith("API Error"):
        return jsonify(result), 502

    # Product not found
    return jsonify(result), 404


# -----------------------------
# RUN APPLICATION
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)