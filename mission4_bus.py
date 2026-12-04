route = "Dhaka -> Chattogram"
total_seats = 40
available_seats = 40
ticket_price = 800

sold_tickets = 0
total_revenue = 0

while True:
    print(f"\n=== BUS TICKET COUNTER ({route}) ===")
    print("1. Buy Tickets")
    print("2. Check Remaining Seats")
    print("3. Today's Summary")
    print("4. Close Counter")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        if available_seats == 0:
            print("Housefull! No seats available.")
            continue

        try:
            tickets = int(input("How many tickets do you need?: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue

        if tickets <= 0:
            print("Number of tickets must be at least 1.")
            continue

        if tickets > available_seats:
            print(f"Sorry, only {available_seats} seat(s) left.")
            continue

        passenger_type = input("Enter passenger type (General / Student / Child): ").strip().lower()
        base_price = tickets * ticket_price

        if passenger_type == "general":
            discount = 0
        elif passenger_type == "student":
            discount = base_price * 0.20
        elif passenger_type == "child":
            discount = base_price * 0.50
        else:
            print("Please enter a valid passenger type (General / Student / Child).")
            continue

        price_after_discount = base_price - discount

        bulk_discount = 0
        if tickets >= 5:
            bulk_discount = 100

        final_price = price_after_discount - bulk_discount

        available_seats -= tickets
        sold_tickets += tickets
        total_revenue += final_price

        print("\n" + "=" * 40)
        print("          BUS TICKET RECEIPT")
        print("=" * 40)
        print(f"Route              : {route}")
        print(f"Passenger Type     : {passenger_type.title()}")
        print(f"Total Tickets      : {tickets}")
        print(f"Base Fare          : BDT {base_price:.2f}")
        print(f"Special Discount   : BDT {discount:.2f}")
        print(f"Bulk Discount (5+) : BDT {bulk_discount:.2f}")
        print("-" * 40)
        print(f"Total Bill         : BDT {final_price:.2f}")
        print("=" * 40)

        if available_seats == 0:
            print("Housefull!")

    elif choice == "2":
        if available_seats == 0:
            print("Housefull!")
        else:
            print(f"Remaining seats: {available_seats} (out of {total_seats})")

    elif choice == "3":
        print("\n--- Today's Summary ---")
        print(f"Total Tickets Sold : {sold_tickets}")
        print(f"Total Revenue      : BDT {total_revenue:.2f}")

    elif choice == "4":
        print("\n" + "=" * 36)
        print("       TODAY'S FINAL SUMMARY")
        print("=" * 36)
        print(f"Total Tickets Sold : {sold_tickets}")
        print(f"Remaining Seats    : {available_seats}")
        print(f"Total Revenue      : BDT {total_revenue:.2f}")
        print("=" * 36)
        print("Counter closed. Thank you!")
        break
    
    else:
        print("Please enter a valid option.")