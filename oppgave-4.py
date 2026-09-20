# Task 4.1 - Read and check data

from pathlib import Path
import csv

# Find csv file
file_path = Path("data") / "supporthenvendelser.csv"

# Open file and read it
with open(file_path, "r", encoding="UTF-8") as file:
    reader = csv.reader(file)

    # Don't show first row
    next(reader)

    # Go through one row at a time
    row_number = 1

    for row in reader:
        row_number += 1

        # Check id
        if "" in row:
            print(f"Row {row_number} is missing an value.")
            continue


        try:
            id = int(row[0])

            if id <= 0:
                print(f"Row {row_number} has not an id with a positive number.")
                continue

        except ValueError:
            print(f"Row {row_number} has not a valid id.")
            continue

        # Check minutes, valid numbers over 0.
        try:
            minutes = int(row[2])

            if minutes < 0:
                print(f"Row {row_number} has not a valid value because of minutes below 0.")
                continue

        except ValueError:
            print(f"Row {row_number} has not a valid value for minutes.")
            continue


        # Check status
        is_resolved = row[3]

        if is_resolved != "yes" and is_resolved != "no":
            print(f"Row {row_number} has an invalid resolved value.")

