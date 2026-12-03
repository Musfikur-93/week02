n = int(input("Enter total number of students: "))

if n <= 0:
    print("No students found.")
else:
    total = 0
    highest = -1
    highest_name = ""
    lowest = 101
    lowest_name = ""
    passed = 0
    failed = 0
    a_plus = 0
    table_rows = ""

    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        name = input("Enter name: ")
        marks = int(input("Enter marks (0-100): "))

        while marks < 0 or marks > 100:
            print("Invalid marks! Marks must be between 0 and 100.")
            marks = int(input("Enter valid marks (0-100): "))

        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            a_plus += 1
            passed += 1
        elif marks >= 70:
            grade = "A"
            gpa = 4.00
            passed += 1
        elif marks >= 60:
            grade = "A-"
            gpa = 3.50
            passed += 1
        elif marks >= 50:
            grade = "B"
            gpa = 3.00
            passed += 1
        elif marks >= 40:
            grade = "C"
            gpa = 2.00
            passed += 1
        elif marks >= 33:
            grade = "D"
            gpa = 1.00
            passed += 1
        else:
            grade = "F"
            gpa = 0.00
            failed += 1

        total += marks

        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

        table_rows += f"{name:<10} {marks:<8} {grade:<6} {gpa:.2f}\n"

    average = total / n

    print("\n" + "=" * 36)
    print("        SCHOOL RESULT SHEET")
    print("=" * 36)
    print(f"{'Name':<10} {'Marks':<8} {'Grade':<6} {'GPA'}")
    print("-" * 36)
    print(table_rows, end="")
    print("-" * 36)
    print(f"Class Average   : {average:.2f}")
    print(f"Highest Marks   : {highest} ({highest_name})")
    print(f"Lowest Marks    : {lowest} ({lowest_name})")
    print(f"Total Passed    : {passed}")
    print(f"Total Failed    : {failed}")
    print(f"Total A+        : {a_plus}")
    print("=" * 36)