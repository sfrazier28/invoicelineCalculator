def get_price():
    while True:
        try:
            price_input = input("Enter price: ").strip()
            price = float(price_input)

            if price < 0:
                print("Price cannot be negative. Try again.")
                continue

            return price

        except ValueError:
            print("Invalid price. Please enter a valid number (example: 9.99).")


def get_quantity():
    while True:
        try:
            quantity_input = input("Enter quantity: ").strip()
            quantity = int(quantity_input)

            if quantity < 0:
                print("Quantity cannot be negative. Try again.")
                continue

            return quantity

        except ValueError:
            print("Invalid quantity. Please enter a whole number (example: 3).")


# Main program loop
while True:
    price = get_price()
    quantity = get_quantity()

    total = price * quantity

    print("\n----- Line Item -----")
    print(f"Price:    ${price:.2f}")
    print(f"Quantity: {quantity}")
    print(f"Total:    ${total:.2f}")
    print("---------------------\n")

    # Safe continue prompt
    while True:
        again = input("Enter another line item? (y/n): ").strip().lower()

        if again == 'y':
            break
        elif again == 'n':
            print("Program ended safely.")
            exit()
        else:
            print("Please enter 'y' or 'n'.")
