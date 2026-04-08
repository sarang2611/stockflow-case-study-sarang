# Part 3: Low Stock Alert API

from flask import Flask, jsonify

app = Flask(__name__)

# Mock data (assumption)
products = [
    {"id": 1, "name": "Widget A", "sku": "WID-001", "threshold": 20}
]

inventory = [
    {"product_id": 1, "warehouse_id": 101, "quantity": 5}
]

suppliers = [
    {"id": 1, "name": "Supplier Corp", "contact_email": "orders@supplier.com"}
]


@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    alerts = []

    for inv in inventory:
        product = next((p for p in products if p["id"] == inv["product_id"]), None)

        if product and inv["quantity"] < product["threshold"]:
            alerts.append({
                "product_id": product["id"],
                "product_name": product["name"],
                "sku": product["sku"],
                "warehouse_id": inv["warehouse_id"],
                "warehouse_name": "Main Warehouse",
                "current_stock": inv["quantity"],
                "threshold": product["threshold"],
                "days_until_stockout": 10,
                "supplier": suppliers[0]
            })

    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    })


if __name__ == "__main__":
    app.run(debug=True)