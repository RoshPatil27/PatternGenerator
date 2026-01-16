
from patterns.star_pattern import star_menu
from patterns.number_pattern import number_menu

def main():
    while True:
        print("\n--- PATTERN GENERATOR ---")
        print("1. Star Patterns")
        print("2. Number Patterns")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            star_menu()
        elif choice == "2":
            number_menu()
        elif choice == "3":
            print("Exiting Pattern Generator...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
