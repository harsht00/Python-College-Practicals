"""Level: Difficult
Task: Calculate a bill with quantity, discount slabs and tax."""

items = int(input("Number of item types: "))
subtotal = 0.0
valid = True
if items <= 0:
    print("Enter a positive item count")
else:
    for i in range(1, items + 1):
        price = float(input(f"Price of item {i}: Rs. "))
        quantity = int(input("Quantity: "))
        if price < 0 or quantity <= 0:
            print("Invalid price or quantity")
            valid = False
            break
        subtotal += price * quantity
    if valid:
        if subtotal >= 5000:
            rate = 0.15
        elif subtotal >= 2500:
            rate = 0.10
        elif subtotal >= 1000:
            rate = 0.05
        else:
            rate = 0
        discount = subtotal * rate
        taxable = subtotal - discount
        tax = taxable * 0.05
        print(f"Subtotal: Rs. {subtotal:.2f}")
        print(f"Discount: Rs. {discount:.2f}")
        print(f"Tax (5%): Rs. {tax:.2f}")
        print(f"Final bill: Rs. {taxable + tax:.2f}")
