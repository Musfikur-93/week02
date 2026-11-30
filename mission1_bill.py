name = input("Enter the Customer Name: ")
units = int(input("Enter the total Unit: "))

if units < 0:
    print("Unit Can not Minus")
else:
    slab1 = 0
    slab2 = 0
    slab3 = 0
    slab4 = 0

    if units <= 75:
        slab1 = units * 5
    elif units <= 200:
        slab1 = 75 * 5
        slab2 = (units - 75) * 7
    elif units <= 300:
        slab1 = 75 * 5
        slab2 = 125 * 7
        slab3 = (units - 200) * 8
    else:
        slab1 = 75 * 5
        slab2 = 125 * 7
        slab3 = 100 * 8
        slab4 = (units - 300) * 10

    electricity_cost = slab1 + slab2 + slab3 + slab4
    demand_charge = 50
    sub_total = electricity_cost + demand_charge
    vat = sub_total * 0.05
    total_bill = sub_total + vat

    print("\n" + "=" * 42)
    print("            Receipt of Electricity")
    print("=" * 42)
    print(f"Customer Name : {name}")
    print(f"Total Unit    : {units} Unit")
    print("-" * 42)
    print("Slap wise electricity:")

    if units == 0:
        print("0 Unit: 0 × 5 = ৳0.00")
    elif units <= 75:
        print(f"১–{units} Unit: {units} × 5 = ৳{slab1:.2f}")
    elif units <= 200:
        print(f"১–৭৫ Unit: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–{units} Unit: {units - 75} × 7 = ৳{slab2:.2f}")
    elif units <= 300:
        print(f"১–৭৫ Unit: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–২০০ Unit: 125 × 7 = ৳{slab2:.2f}")
        print(f"২০১–{units} Unit: {units - 200} × 8 = ৳{slab3:.2f}")
    else:
        print(f"১–৭৫ Unit: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–২০০ Unit: 125 × 7 = ৳{slab2:.2f}")
        print(f"২০১–৩০০ Unit: 100 × 8 = ৳{slab3:.2f}")
        print(f"৩০১–{units} Unit: {units - 300} × 10 = ৳{slab4:.2f}")

    print("-" * 42)
    print(f"Electicity cost     : ৳{electricity_cost:.2f}")
    print(f"Demand Charge   : ৳{demand_charge:.2f}")
    print(f"VAT (৫%)        : ৳{vat:.2f}")
    print("=" * 42)
    print(f"Grand total     : ৳{total_bill:.2f}")
    print("=" * 42)