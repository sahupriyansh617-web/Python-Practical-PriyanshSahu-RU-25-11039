# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 2 | Question: 2.1
from datetime import datetime
import math
from billing_utils import calculate_discount, generate_invoice

inventory = {
    "P101": {"name": "Notebook", "price": 80.0, "stock": 50, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 60.0, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 550.0, "stock": 20, "category": "Electronics"},
    "P104": {"name": "Water Bottle", "price": 250.0, "stock": 25, "category": "Lifestyle"},
    "P105": {"name": "Headphones", "price": 1200.0, "stock": 15, "category": "Electronics"}
}
cart = []
promotional_items = {"P101", "P103", "P105"}

while True:
    print("\n1.Show inventory 2.Add to cart 3.Invoice 0.Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    elif choice == "1":
        for code, item in inventory.items():
            print(code, item["name"], "Rs.", item["price"], "Stock:", item["stock"], "Category:", item["category"])
    elif choice == "2":
        code = input("Product code: ").upper()
        if code not in inventory:
            print("Product not found.")
            continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0 or qty > inventory[code]["stock"]:
                print("Invalid quantity or insufficient stock.")
                continue
        except ValueError:
            print("Quantity must be an integer.")
            continue
        for index, (item_code, old_qty) in enumerate(cart):
            if item_code == code:
                cart[index] = (code, old_qty + qty)
                break
        else:
            cart.append((code, qty))
        inventory[code]["stock"] -= qty
        print("Added to cart.")
    elif choice == "3":
        if not cart:
            print("Cart is empty.")
            continue
        categories = {inventory[code]["category"] for code, qty in cart}
        purchased_codes = {code for code, qty in cart}
        promo_bought = purchased_codes & promotional_items
        promo_not_bought = promotional_items - purchased_codes
        subtotal = math.fsum(inventory[code]["price"] * qty for code, qty in cart)
        discount_amount = calculate_discount(subtotal, len(categories))
        discount_rate = discount_amount / subtotal if subtotal else 0
        bill = generate_invoice(cart, inventory, discount_rate)
        print("\n========== INVOICE ==========")
        print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        for code, qty in cart:
            print(inventory[code]["name"], "x", qty, "=", inventory[code]["price"] * qty)
        print("Unique categories:", categories)
        print("Promotional items purchased:", promo_bought)
        print("Promotional items not purchased:", promo_not_bought)
        print("Subtotal: Rs.", round(bill["subtotal"], 2))
        print("Discount: Rs.", round(bill["discount"], 2))
        print("GST: Rs.", round(bill["gst"], 2))
        print("Grand Total: Rs.", round(bill["total"], 2))
        print("=============================")
        cart.clear()
    else:
        print("Invalid choice.")
