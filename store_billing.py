def calculate_total():
    products = ["Shoes", "Clothes", "Smartphone", "Smart watch", "Bluetooth speaker"]
    total_amount = 0.0

    print("\n---Store billing system---")
    for item in products:
        price = float(input(f"Enter the price for {item}: Rs."))
        total_amount += price

    print(f"\nTotal Purchase Amount: Rs.{total_amount:.2f}")

if __name__ == "__main__":
    calculate_total()