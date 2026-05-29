from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

# MongoDB connection
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["ecommerce"]
products_collection = db["products"]
cart_collection = db["cart"]

# ------------------ TEST ROUTE ------------------
@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({"message": "Python backend working!"})

# ------------------ PRODUCTS ------------------

# Add product
@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.json
    product = {
        "name": data["name"],
        "price": data["price"],
        "image": data["image"]
    }
    result = products_collection.insert_one(product)
    return jsonify({"message": "Product added", "id": str(result.inserted_id)})

# Get all products
@app.route('/api/products', methods=['GET'])
def get_products():
    products = []
    for p in products_collection.find():
        p["_id"] = str(p["_id"])
        products.append(p)
    return jsonify(products)

# ------------------ CART ------------------

# Add to cart
@app.route('/api/cart', methods=['POST'])
def add_to_cart():
    data = request.json
    cart_item = {
        "productId": data["productId"],
        "quantity": data["quantity"]
    }
    cart_collection.insert_one(cart_item)
    return jsonify({"message": "Added to cart"})

# Get cart items
@app.route('/api/cart', methods=['GET'])
def get_cart():
    items = []
    for item in cart_collection.find():
        item["_id"] = str(item["_id"])
        items.append(item)
    return jsonify(items)

# ------------------ RUN SERVER ------------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)