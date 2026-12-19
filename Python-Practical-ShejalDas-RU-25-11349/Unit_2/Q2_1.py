# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 2 | Question: 2.1
# Retail inventory and billing system using a custom module
import math
from datetime import datetime
from billing_utils import make_invoice

inventory = {
    "P01": {"name": "Notebook", "price": 80.0, "stock": 20, "category": "Stationery"},
    "P02": {"name": "Pen", "price": 20.0, "stock": 50, "category": "Stationery"},
    "P03": {"name": "Bottle", "price": 250.0, "stock": 15, "category": "Accessories"},
    "P04": {"name": "Bag", "price": 900.0, "stock": 8, "category": "Accessories"}
}
cart = {}
promotional_items = {"P01", "P03"}

print("Available products:")
for code, item in inventory.items():
    print(code, item["name"], "Rs.", item["price"], "Stock:", item["stock"])

while True:
    code = input("Enter product code (done to finish): ").upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid product code.")
        continue
    qty = int(input("Quantity: "))
    if qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid quantity or insufficient stock.")
        continue
    cart[code] = cart.get(code, 0) + qty
    inventory[code]["stock"] -= qty

categories = {inventory[c]["category"] for c in cart}
promoted = set(cart) & promotional_items
invoice = make_invoice(cart, inventory)
print("\nINVOICE", invoice["time"])
for code, qty in cart.items():
    item = inventory[code]
    print(item["name"], "x", qty)
print("Unique categories:", categories)
print("Promotional products purchased:", promoted)
print(f"Subtotal: Rs.{invoice['subtotal']:.2f}")
print(f"Discount: Rs.{invoice['discount']:.2f}")
print(f"GST: Rs.{invoice['gst']:.2f}")
print(f"Grand total: Rs.{invoice['total']:.2f}")
