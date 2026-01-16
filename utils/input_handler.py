def get_rows():
    try:
        rows = int(input("Enter number of rows: "))
        if rows <= 0:
            raise ValueError
        return rows
    except ValueError:
        print("Invalid input. Using default value 5.")
        return 5
