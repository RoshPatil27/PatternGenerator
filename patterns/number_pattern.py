from utils.input_handler import get_rows

def number_menu():
    rows = get_rows()

    print("\n--- NUMBER PATTERNS ---")
    print("1. Increasing Numbers")
    print("2. Repeated Numbers")

    choice = input("Choose pattern (1-2): ")

    if choice == "1":
        increasing_numbers(rows)
    elif choice == "2":
        repeated_numbers(rows)
    else:
        print("Invalid choice.")

def increasing_numbers(rows):
    print("\nIncreasing Number Pattern:\n")
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def repeated_numbers(rows):
    print("\nRepeated Number Pattern:\n")
    for i in range(1, rows + 1):
        print((str(i) + " ") * i)
