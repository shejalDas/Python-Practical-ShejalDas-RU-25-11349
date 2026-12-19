# Helper module for Q2.1
from datetime import datetime

def make_invoice(cart, inventory, discount_rate=0.05, gst_rate=0.18):
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart.items())
    discount = subtotal * discount_rate if subtotal >= 1000 else 0
    taxable = subtotal - discount
    gst = taxable * gst_rate
    return {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "subtotal": subtotal, "discount": discount, "gst": gst,
        "total": taxable + gst
    }
