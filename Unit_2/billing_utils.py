# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 2 | Question: 2.1 helper module
def calculate_discount(amount, category_count):
    rate = 0.10 if amount >= 5000 else 0.05 if amount >= 2000 else 0
    if category_count >= 3:
        rate += 0.02
    return amount * rate

def calculate_gst(amount, rate=0.18):
    return amount * rate

def generate_invoice(cart, inventory, discount_rate=0.0, gst_rate=0.18):
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart.items())
    discount = subtotal * discount_rate
    taxable = subtotal - discount
    gst = calculate_gst(taxable, gst_rate)
    return {"subtotal": subtotal, "discount": discount, "gst": gst, "total": taxable + gst}
