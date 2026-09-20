## Task 2 - Data structures and data processing

I used a list with several dictionaries to store the study sessions.
Each study session contains "topic", "duration" and "status".

I chose dictionaries because I can use the keys in them to search, filter and sort the study sessions.
I could also add new study sessions, which is not possible with a tuple.

I used the status-key to find completed sessions and topic-key to search for words.
I used the duration-key to sort the sessions and calculate the total and average duration.

I used .append() to add new study sessions to the list.
I also used for loops to go through the list and while loop for the menu and search.


## Task 3 - Functions and documentation

Ref. 
Python Library - datetime 
https://docs.python.org/3/library/datetime.html

###  Test 1 - Valid date
Function: "get_date()"
Input: "10.09.2026"
Result: "2026-09-10"

### Test 2 - Invalid date
Function: "get_date()"
Input: "10/09/2026"
Result: "Not valid format. Try again with format dd.mm.åååå"

### Test 3 - Valid start time and duration
Function: "get_end_time()"
Input: "08:00", "45"
Result: "08:45"

### Test 4 - Invalid start time
Function: "get_end_time()"
Input: "08.00"
Result: "Not valid format. Try again with format HH:MM"

### Test 5 - Invalid duration 
Function: "get_end_time()"
Input: "08:00", "-20"
Result: "Not valid format. Write duration in a positive number:"

### Test 6 - Invalid duration 
Function: "get_end_time()"
Input: "08:00", "ten"
Result: "Not valid format. Write a whole number: "

### Test 7 - Valid days between
Function: "get_days_between"
Input: "10.09.2026", "20.09.2026"
Result: "10"


## Task 4.4 - Find and correct errors

### First change: 
Change to "==" to check if the values are equal. "=" is used to assign a value.

if request["is_resolved"] == "yes":

### Second change: 
Change "total = request["minutes"]" to "minutes = int(reques["minutes"])", to convert to an integer. Also change to "total += minutes", to add the minutes to total.

### Third change
Change from "total_minutes" to "total". "total_minutes" doesn't exist. The correct variable in the code is "total".

return total

### Fourth change
Change sum_resolved_minutes() to sum_resolved_minutes(requests), beacause we need the "requests" argument.

print(sum_resolved_minutes(requests))

### Fifth change
Use try/except ValueError when converting minutes to an integer, to check if it's not a valid value.

### File error handling
Added try/except FileNotFoundError when opening CSV file. If file not found, an error message will appear.




