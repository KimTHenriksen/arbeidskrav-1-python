# date has the format dd.mm.ååå
from datetime import date

# Function to recieve a date
def get_date(recieved_date):
    recieved_date = input(("Write a date in the format dd.mm.ååå: "))

# Split opp date and cast to int
    parts_of_date = recieved_date.split()(".")
    year = int(parts_of_date[2])
    month = int(parts_of_date[1])
    day = int(parts_of_date[0])

    new_date = date(year, month, day)






# Return end time

# Date and return positive number of days

# List with dates, return chronological sorted list

