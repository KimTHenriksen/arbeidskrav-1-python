# date has the format dd.mm.ååå
from datetime import date, datetime, timedelta
from sys import set_coroutine_origin_tracking_depth


# Function to receive a date
def get_date(received_date):

# Split opp date and cast to int
    try:
        parts_of_date = received_date.split(".")

# Verify three parts in the date for correct format
        if len(parts_of_date) != 3:
            print("Not valid format. Try again with format dd.mm.ååå")
            return

        year = int(parts_of_date[2])
        month = int(parts_of_date[1])
        day = int(parts_of_date[0])

        new_date = date(year, month, day)

        return new_date

    except ValueError:
        print("Not valid format. Try again with format dd.mm.ååå")


# Date input from user and convert to library format
# Use while loop to get the correct input
while True:
    received_date = input("Write a date in the format dd.mm.ååå: ")

    new_date = get_date(received_date)

    if new_date:
        print(new_date)
        break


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


# List with dates, return chronological sorted list

