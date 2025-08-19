from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data storage (in-memory)
suppliers = {}
inventory = {}
orders = {}

# Home Page
@app.route('/')
def index():
    return render_template("index.html")

# Suppliers Page
@app.route('/suppliers', methods=["GET", "POST"])
def suppliers_page():
    if request.method == "POST":
        supplier_id = request.form["supplier_id"]
        name = request.form["name"]
        contact = request.form["contact"]
        suppliers[supplier_id] = {"name": name, "contact": contact}
        return redirect(url_for("suppliers_page"))
    return render_template("suppliers.html", suppliers=suppliers)

# Inventory Page
@app.route('/inventory', methods=["GET", "POST"])
def inventory_page():
    if request.method == "POST":
        product_id = request.form["product_id"]
        name = request.form["name"]
        quantity = int(request.form["quantity"])
        supplier_id = request.form["supplier_id"]

        if supplier_id not in suppliers:
            return "Supplier not found! Add supplier first."

        inventory[product_id] = {
            "name": name,
            "quantity": quantity,
            "supplier_id": supplier_id
        }
        return redirect(url_for("inventory_page"))

    return render_template("inventory.html", inventory=inventory, suppliers=suppliers)

# Orders Page
@app.route('/orders', methods=["GET", "POST"])
def orders_page():
    if request.method == "POST":
        order_id = request.form["order_id"]
        product_id = request.form["product_id"]
        quantity = int(request.form["quantity"])

        if product_id not in inventory:
            return "Product not found in inventory."

        if inventory[product_id]["quantity"] >= quantity:
            inventory[product_id]["quantity"] -= quantity
            orders[order_id] = {"product_id": product_id, "quantity": quantity}
        else:
            return "Not enough stock to fulfill the order."

        return redirect(url_for("orders_page"))

    return render_template("orders.html", orders=orders, inventory=inventory)

if __name__ == '__main__':
    app.run(debug=True)
