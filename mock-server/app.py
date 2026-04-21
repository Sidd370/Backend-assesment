from flask import Flask, jsonify, request
from faker import Faker

app = Flask(__name__)
fake = Faker()

customers = []

# Generate fake customers
for i in range(30):
    customers.append({
        "customer_id": str(i),
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "address": fake.address(),
        "date_of_birth": "1995-01-01",
        "account_balance": 1000.50,
        "created_at": "2024-01-01T00:00:00"
    })

@app.route("/api/customers", methods=["GET"])
def get_customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    start = (page - 1) * limit
    end = start + limit

    return jsonify({
        "data": customers[start:end],
        "total": len(customers),
        "page": page,
        "limit": limit
    })

@app.route("/api/customers/<id>", methods=["GET"])
def get_customer(id):
    for c in customers:
        if c["customer_id"] == id:
            return jsonify(c)
    return {"error": "Not found"}, 404

@app.route("/api/health", methods=["GET"])
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)