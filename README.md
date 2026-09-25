# Arbeidskrav 1 - Kim T Henriksen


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


## Task 5 - Mini-project: Activity planner

### Function
In task 5 I have made a simple activity planner.

I have worked from the structure in the menu:

1. Register and show activities
2. Search by title or category
3. Filter by status
4. Sort by date or duration
5. Mark activity as completed
6. Show statistics
7. Save and read activities from file
8. Exit

I started with making the Activity-class, with the attributes: title, category, date, estimated_minutes and status (planned or completed).
I also made a method to the class, show_info().

I used a list to store the activities.

After this I focused to make a function to each choice in the menu. 
Because of the time pressure, I choose to focus on the main functionality and keeping forward, without using too much time thinking about the validations.
The functions I made was:
add_activity()
search_activities()
filter_activities()
sort_activities() - uses get_duration() and get_date()
mark_activity_completed()
show_statistics()
save_activities_to_file()
read_activities()

The activities can be saved to the text file "activities.txt", and it can be reloaded. I also added error handling with "FileNotFoundError" if the file is not there.

When I felt I had the basic structure in the program, I began to look at the validations I could add. I began from the top in the menu, and continued step by step.
I added validations for the menu choice, empty title and category, date, estimated minutes and status.
For the date, I checked if it was a valid date, and I had to do som changes in my list because changing the format.
For estimated minutes, I checked if it was a positive number.
I used while loops to validate the input and let the user try again if the input was wrong. 
For checking the date and estimated minutes, I used try/except so the program does not stop if the input is wrong.

### How to use
When the program starts, the menu is shown.
You can choose an option from 1-8 and follow the instructions.
The activities are saved in "data/activities.txt".

### File structure
- oppgave-5.py
- data/activities.txt
- README.md

### Choices 
I used an Activity-class because all the activities has the same attributes.
I used a list to store the activities. I used search, filter and sort in the list.
I used different functions for the different options in the menu.

### Test cases
1. I added a new activity and checked that it was shown.
2. Tested an empty title and got an error message.
3. Tested an invalid date and got an error message.
4. Tested negative estimated minutes and got an error message.
5. Tested an invalid menu choice and got an error message.
6. Marked an activity as completed and checked that the status changed.
7. Saved activities to the file and read them again.

### Known errors
The program does not check if two activities have the same title. I discovered this when I marked an activity as completed.

### Improvements 
I could make the search work with both capital and small letters.
I could add more error handling if there is something wrong in the file.


## References
- Python documentation: 
Python Tutorial, https://docs.python.org/3/tutorial/index.html
Control Flow, https://docs.python.org/3/tutorial/controlflow.html
Built-in Types, https://docs.python.org/3/builtins/stdtypes.html
datetime, https://docs.python.org/3/library/datetime.html
Errors and Exceptions, https://docs.python.org/3/tutorial/errors.html
pathlib, https://docs.python.org/3/library/pathlib.html

- W3Schools,
Python Lists, https://www.w3schools.com/python/python_lists_sort.asp
Python String isdigit() Method, https://www.w3schools.com/Python/ref_string_isdigit.asp

### Books
- Matthes, Eric. "Python Crash Course". No Starch Press. 2023.

### Teaching and exercises
- Lectures with Tomas Sandnes, Teams
- Exercise sessions with Ørjan Sønvisen, Teams


## AI Documentation
Example 1. 
Task 2 - Search function

Prompt: "Why don't I return to the menu when using 'search_word_in_topic()'?" 

Response: AI explained that the function had a "while True" loop with no way to exit. 

Comment: I understood that I did not need "while True" because I already had "result = False" to check if a session was found. 
I built further on the code I already had.

Example 2.
Task 5 - Sort by date

Prompt: "Why isn't the sort by date working? " 

Response: AI explained that the date I had stored in activity.date was text, because I had written the date: "20.09.2026". 

Comment: I remembered that I had used datetime in Task 3. I used the same approach here and split the date into day, month and year before using datetime. 

I have used AS as support for learning during the work. I have mainly used it when I was stuck or when I did not understand something,
to get an explanation in simpler words. I have tested and worked with the code myself, and used what I learned from the explanations.
The examples above show the AI prompts and responses that directly affected my solution.


