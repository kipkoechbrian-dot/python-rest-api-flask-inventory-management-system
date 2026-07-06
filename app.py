from flask import Flask, jsonify, request

from inventory_data import inventory
from models import InventoryItem

app = Flask(__name__)


# GET ALL ITEMS
@app.route("/inventory", methods=["GET"])
def get_inventory():

    return jsonify(
        [item.to_dict() for item in inventory]
    )


# GET ONE ITEM
@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):

    item = next(
        (i for i in inventory if i.id == item_id),
        None
    )

    if item:
        return jsonify(item.to_dict())

    return jsonify(
        {"error": "Item not found"}
    ), 404


# CREATE ITEM
@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.json

    new_item = InventoryItem(
        len(inventory) + 1,
        data["product_name"],
        data["brand"],
        data["price"],
        data["stock"]
    )

    inventory.append(new_item)

    return jsonify(
        new_item.to_dict()
    ), 201


# UPDATE ITEM
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):

    item = next(
        (i for i in inventory if i.id == item_id),
        None
    )

    if not item:
        return jsonify(
            {"error": "Item not found"}
        ), 404

    data = request.json

    item.update(
        price=data.get("price"),
        stock=data.get("stock")
    )

    return jsonify(item.to_dict())


# DELETE ITEM
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    item = next(
        (i for i in inventory if i.id == item_id),
        None
    )

    if not item:
        return jsonify(
            {"error": "Item not found"}
        ), 404

    inventory.remove(item)

    return jsonify(
        {"message": "Item deleted"}
    )


if __name__ == "__main__":
    app.run(debug=True)