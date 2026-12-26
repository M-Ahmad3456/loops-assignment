
cart = {}

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add item")
    print("2. View cart")
    print("3. Checkout")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter item price: "))

        cart[name] = price
        print("Item added successfully!")

    elif choice == "2":
        print("\n--- Your Shopping Cart ---")

        total = 0

        for item, price in cart.items():
            print(item, ":", "Rs", price)
            total += price

        print("Total: Rs", total)

    elif choice == "3":
        total = sum(cart.values())

        print("\n--- Checkout ---")
        print("Total amount: Rs", total)

        if total > 5000:
            discount = total * 0.10
            final_total = total - discount

            print("10% Discount: Rs", discount)
            print("Final amount: Rs", final_total)
        else:
            print("No discount applied.")
            print("Final amount: Rs", total)

        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice! Please try again.")

