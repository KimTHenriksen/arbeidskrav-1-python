# Task 4.1 - Read and check data

from pathlib import Path
import csv

# 4.2
def get_minutes(row):
    return int(row[2])

# Find csv file
file_path = Path("data") / "supporthenvendelser.csv"

# 4.2 Count of valid inquires
valid_inquires = 0

# 4.2 Count categories
innlogging_count = 0
programvare_count = 0
nettverk_count = 0
utstyr_count = 0

# 4.2 Count total minutes
total_minutes = 0

# 4.2 Count resolved/unresolved inquires
resolved_count = 0
unresolved_count = 0

# 4.2 Unresolved inquires, list
unresolved_inquires = []


# Open file and read it
try:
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
                continue

            # Count resolved/unresolved inquires
            if is_resolved == "yes":
                resolved_count += 1
            elif is_resolved == "no":
                unresolved_count += 1

                # 4.2 Add the unresolved row in list
                unresolved_inquires.append(row)

            # 4.2 Get category and count
            category = row[1]

            if category == "innlogging":
                innlogging_count += 1
            elif category == "programvare":
                programvare_count += 1
            elif category == "nettverk":
                nettverk_count += 1
            elif category == "utstyr":
                utstyr_count += 1

            # 4.2 Total minutes count
            total_minutes += minutes

            # 4.2 Count inquires
            valid_inquires += 1
except FileNotFoundError:
        print("CSV file not found")


print(f"Valid inquires: {valid_inquires}")

print(f"Innlogging: {innlogging_count}")
print(f"Programvare: {programvare_count}")
print(f"Nettverk: {nettverk_count}")
print(f"Utstyr: {utstyr_count}")

# 4.2 Average minutes
average_minutes = total_minutes / valid_inquires
print(f"Total time in minutes: {total_minutes} and average in minutes: {average_minutes:.1f}")

print(f"Resolved inquires: {resolved_count}")
print(f"Unresolved inquires: {unresolved_count}")


# 4.2 Category with most inquires, check if true or false
category_with_most_inquires = "innlogging"
category_count = innlogging_count

if programvare_count > category_count:
    category_with_most_inquires = "programvare"
    category_count = programvare_count

if nettverk_count > category_count:
    category_with_most_inquires = "nettverk"
    category_count = nettverk_count

if utstyr_count > category_count:
    category_with_most_inquires = "utstyr"
    category_count = utstyr_count

print(f"Category with most inquiries: {category_with_most_inquires}, with a number of {category_count} inquires.")


# 4.2 Unresolved inquires, sorted by minutes
unresolved_inquires.sort(key=get_minutes, reverse=True)

print("Unresolved inquires: ")

for row in unresolved_inquires:
    print(f"ID: {row[0]}, Category: {row[1]}, Minutes: {row[2]}")


# Task 4.3 Write report
with open("support-rapport.txt", "w", encoding="UTF-8") as file:
    file.write("Support report\n")
    file.write(f"Valid inquiries: {valid_inquires}\n\n")
    file.write("Categories\n")
    file.write(f"Innlogging: {innlogging_count}\n")
    file.write(f"Programvare: {programvare_count}\n")
    file.write(f"Nettverk: {nettverk_count}\n")
    file.write(f"Utstyr: {utstyr_count}\n\n")
    file.write("Time\n")
    file.write(f"Total time in minutes: {total_minutes}\n")
    file.write(f"Average in minutes: {average_minutes:.1f}\n\n")
    file.write("Status\n")
    file.write(f"Resolved Inquires: {resolved_count}\n")
    file.write(f"Unresolved Inquires: {unresolved_count}\n\n")
    file.write("Category with most inquiries\n")
    file.write(f"Category: {category_with_most_inquires}\n")
    file.write(f"Number of inquiries: {category_count}\n\n")
    file.write("Unresolved inquiries\n")

    for row in unresolved_inquires:
        file.write(f"ID: {row[0]}, Category: {row[1]}, Minutes: {row[2]}\n")


# Task 4.4 - Find and correct errors
"""def sum_resolved_minutes(requests: list[dict[str, str | int]]) -> int:
    total = 0
    for request in request:
        if request["is_resolved"] = "yes": 
            total = request["minutes"]
    return total_minutes

print(sum_resolved_minutes())
"""
def sum_resolved_minutes(requests: list[dict[str, str | int]]) -> int:
    total = 0

    for request in requests:
        if request["is_resolved"] == "yes":
            try:
                minutes = int(request["minutes"])
                total += minutes
            except ValueError:
                print(f"\nNot valid minutes value: {request['minutes']}. Write a number.")

    return total

# Test
requests = [
    {"is_resolved": "yes", "minutes": 40},
    {"is_resolved": "no", "minutes": 50},
    {"is_resolved": "yes", "minutes": "ten"}
    ]

print(sum_resolved_minutes(requests))





