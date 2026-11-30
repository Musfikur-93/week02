name = input("গ্রাহকের নাম লিখুন: ")
units = int(input("মোট ব্যবহৃত ইউনিট লিখুন: "))

if units < 0:
    print("ইউনিট মাইনাস হতে পারে না")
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
    print("            বিদ্যুৎ বিলের রসিদ")
    print("=" * 42)
    print(f"গ্রাহকের নাম : {name}")
    print(f"মোট ইউনিট    : {units} ইউনিট")
    print("-" * 42)
    print("ধাপ অনুযায়ী বিদ্যুৎ খরচের হিসাব:")

    if units == 0:
        print("০ ইউনিট: 0 × 5 = ৳0.00")
    elif units <= 75:
        print(f"১–{units} ইউনিট: {units} × 5 = ৳{slab1:.2f}")
    elif units <= 200:
        print(f"১–৭৫ ইউনিট: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–{units} ইউনিট: {units - 75} × 7 = ৳{slab2:.2f}")
    elif units <= 300:
        print(f"১–৭৫ ইউনিট: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–২০০ ইউনিট: 125 × 7 = ৳{slab2:.2f}")
        print(f"২০১–{units} ইউনিট: {units - 200} × 8 = ৳{slab3:.2f}")
    else:
        print(f"১–৭৫ ইউনিট: 75 × 5 = ৳{slab1:.2f}")
        print(f"৭৬–২০০ ইউনিট: 125 × 7 = ৳{slab2:.2f}")
        print(f"২০১–৩০০ ইউনিট: 100 × 8 = ৳{slab3:.2f}")
        print(f"৩০১–{units} ইউনিট: {units - 300} × 10 = ৳{slab4:.2f}")

    print("-" * 42)
    print(f"বিদ্যুৎ খরচ     : ৳{electricity_cost:.2f}")
    print(f"ডিমান্ড চার্জ   : ৳{demand_charge:.2f}")
    print(f"VAT (৫%)        : ৳{vat:.2f}")
    print("=" * 42)
    print(f"সর্বমোট বিল     : ৳{total_bill:.2f}")
    print("=" * 42)