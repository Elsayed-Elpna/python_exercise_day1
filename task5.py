cart = {}

def add_item():
    name = input("Item name: ").strip().lower()
    if name in cart:
        print("Item already in cart! Use 'Update quantity' instead.")
        return
    try:
        price = int(input("price "))
        quantity = int(input("quant "))
        if price <= 0 or quantity <= 0:
            print("add positive numbers.")
            return
        cart[name] = {"price": price, "quantity": quantity}
    except ValueError:
        print("add right things pls")

def remove_item():
    name = input(" name to remove ").strip().lower()
    if name in cart:
        del cart[name]
    else:
        print("not found ")

def view_cart():
    subtotal = 0
    for name, info in cart.items():
        total = info["price"] * info["quantity"]
        subtotal += total
        print("item quant price total ")
        print(f"{name} {info['quantity']} {info['price']} {total}")

    discount = 0
    if subtotal > 100:
        discount = subtotal * 0.1
        print(f"discount: {discount} (10% off)")
    total_price = subtotal - discount
    print(f"total: {total_price}")

def update_quantity():
    name = input("enter quant").strip().lower()
    if name in cart:
        try:
            new_qty = int(input("enter new quant "))
            if new_qty <= 0:
                print("+0 pls")
                return
            cart[name]["quantity"] = new_qty
        except ValueError:
            print("Invalid number.")
    else:
        print("not found")

while True:

    print("1. Add item")
    print("2. Remove item")
    print("3. Update quantity")
    print("4. View cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        remove_item()
    elif choice == "3":
        update_quantity()
    elif choice == "4":
        view_cart()
    elif choice == "5":
        pass
    elif choice == "6":
        print("bye")
        break
    else:
        print("wrong value")