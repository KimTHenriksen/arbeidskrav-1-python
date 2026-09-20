
# date has the format dd.mm.åååå
from datetime import date, datetime, timedelta


# Function to receive a date
def get_date(received_date):

    # Split opp date and cast to int
    try:
        parts_of_date = received_date.split(".")

        # Verify three parts in the date for correct format
        if len(parts_of_date) != 3:
            print("Not valid format. Try again with format dd.mm.åååå")
            return

        year = int(parts_of_date[2])
        month = int(parts_of_date[1])
        day = int(parts_of_date[0])

        new_date = date(year, month, day)

        return new_date

    except ValueError:
        print("Not valid format. Try again with format dd.mm.åååå")


# Function to return end time
def get_end_time(start_time, minutes):

    # Turn the start time into a datetime-object, with format hours:minutes
    start = datetime.strptime(start_time, "%H:%M")

    #Add the minutes to the start time with timedelta
    duration = timedelta(minutes=minutes)

    end_time = start + duration

    # Return end time in format hours:minutes
    return end_time.strftime("%H:%M")



# Function that receives two dates, and return a positive number days between them
def get_days_between(first_date, second_date):
    difference = first_date - second_date

    if difference.days < 0:
        difference = second_date - first_date

    return difference.days


# Function to sort dates in chronologic order
def sort_dates(date_list):
    date_list.sort()
    return date_list


# Get data from user and convert to library format
# Use while loop to get the correct input
while True:
    received_date = input("Write a date in the format dd.mm.åååå: ")

    new_date = get_date(received_date)

    if new_date:
        print(new_date)
        break


# Get start time and duration from user
while True:
    start_time = input("Write start time (hours:minutes): ")

    try:
        datetime.strptime(start_time, "%H:%M")
        break
    except ValueError:
        print("Not valid format. Try again with format HH:MM")

while True:
    try:
        minutes = int(input("Write duration in minutes: "))

        if minutes > 0:
             break
        print("Not valid format. Write duration in a positive number:  ")

    except ValueError:
                print("Not valid format. Write a whole number: ")


# Call function to get end time
end_time = get_end_time(start_time, minutes)
print(f"Endtime: {end_time}")

# Get second date
while True:
    second_date_text = input("Write a second date in the format dd.mm.åååå: ")

    second_date = get_date(second_date_text)

    if second_date:
        print(second_date)
        break

# Call function to get days between the two days
days_between = get_days_between(new_date, second_date)
print(f"Days between: {days_between}")


# Make a list and sort
date_list = [new_date, second_date]

# Call function and sort dates
sorted_dates = sort_dates(date_list)
print(sorted_dates)

