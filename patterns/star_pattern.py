from utils.input_handler import get_rows

def star_menu():
    rows = get_rows()

    print("\n--- STAR PATTERNS ---")
    print("1. Right Triangle")
    print("2. Pyramid")

    choice = input("Choose pattern (1-2): ")

    if choice == "1":
        right_triangle(rows)
    elif choice == "2":
        pyramid(rows)
    else:
        print("Invalid choice.")

def right_triangle(rows):
    print("\nRight Triangle Pattern:\n")
    for i in range(1, rows + 1):
        print("* " * i)

def pyramid(rows):
    print("\nPyramid Pattern:\n")
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "* " * i)
