# Task 5 - Mini-project: Activity planner
from calendar import month
from pathlib import Path
from datetime import datetime

data_folder = Path("data")
path = data_folder / "activities.txt"

# 1. REGISTRY AN ACTIVITY
# Create Activity class with attributes
class Activity:
    def __init__(self, title, category, date, estimated_minutes, status):
        self.title = title
        self.category = category
        self.date = date
        self.estimated_minutes = estimated_minutes
        self.status = status

    # Method "show_info", inside the Activity-class
    def show_info(self):
        print(f"{self.title} - {self.category} - {self.date} - {self.estimated_minutes} - {self.status}")

# Create objects to the Activity class
activity = Activity("Swimming school", "Exercise", "20.09.2026", 30, "completed")
activity2 = Activity("Thai boxing", "Exercise", "28.10.2026", 60, "planned")
activity3 = Activity("Football", "Exercise", "15.09.2026", 60, "completed")
activity4 = Activity("Brazilian jiu jitsu", "Exercise", "26.09.2026", 60, "planned")

# List for the activities
activities = [activity, activity2, activity3, activity4]

# Function, add a new activity
def add_activity():
    title = input("New activity: ")

    while title.strip() == "":
        print("Can't be empty. Write a titel.")
        title = input("New activity: ")


    category = input("Category: ")

    while category.strip() == "":
        print("Can't be empty. Write a category.")
        category = input("Category: ")


    date = input("Date (DD.MM.YYYY): ")

    while True:
       try:
           parts = date.split(".")
           day = int(parts[0])
           month = int(parts[1])
           year = int(parts[2])

           datetime(year, month, day)
           break

       except (ValueError, IndexError):
           print("Not valid date. Write in format DD.MM.YYYY.")
           date = input("Date (DD.MM.YYYY): ")

    while True:
        try:
            estimated_minutes = int(input("Estimated minutes: "))

            if estimated_minutes <= 0:
                print("Not valid. Write a positive number.")
            else:
                break

        except ValueError:
            print("Not valid. Write a positive number.")

    status = input("Status: (planned/completed):")

    while status != "planned" and status != "completed":
        print("Status must be planned or completed.")
        status = input("Status: (planned/completed):")

    new_activity = Activity(title, category, date, estimated_minutes, status)
    activities.append(new_activity) # Add the new activity to the list
    new_activity.show_info()

#add_activity()

# Use the show_info method in a for loop to show all activities in the list
for activity in activities:
    activity.show_info()


# Function, search title or category
def search_activities():
    search = input("Search for a title or a category: ")
    result = False

    for activity in activities:
        if search in activity.title or search in activity.category:
            activity.show_info()
            result = True

    if result == False:
        print("Can not find an activity.")


#search_activities()


# 3. FILTER BY STATUS
# Function, filter by status

def filter_activities():
    filter_activity = input("Search for status: (planned/completed): ")

    for activity in activities:
        if activity.status  == filter_activity:
            activity.show_info()

#filter_activities()

# 4. SORT AFTER DATE OR DURATION
# Function, filter for sort on date and duration

def get_duration(activity):
    return activity.estimated_minutes

def get_date(activity):
    parts = activity.date.split(".")
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return datetime(year, month, day)


def sort_duration_activities():
    activities.sort(key=get_duration)

    for activity in activities:
        activity.show_info()


def sort_date_activities():
    activities.sort(key=get_date)

    for activity in activities:
        activity.show_info()

# Sort on date or duration
def sort_activities():
    sort_by = input("Sort by date or duration: ")

    if sort_by == "date":
        sort_date_activities()
    elif sort_by == "duration":
        sort_duration_activities()
    else:
        print("Write date or duration.")


#sort_activities()


#5. MARK ACTIVITY AS COMPLETED
# Function, mark activity as completed

def mark_activity_completed():
    title = input("Write the title of the activity: ")

    for activity in activities:
        if activity.title == title:
            activity.status = "completed"
            print("Activity is now completed")
            return

    print("Can not find activity.")

#mark_activity_completed()

# 6. SHOW ACTIVITIES, TOTAL EST. TIME AND COMPLETED ACTIVITIES
# Function, show statistics
def show_statistics():
    print(f"Number of activities: {len(activities)}")

    # Count minutes
    total_minutes = 0

    for activity in activities:
        total_minutes += activity.estimated_minutes # Add the minutes to the total

    print(f"Total estimated time: {total_minutes} minutes")

    # Count completed activites
    completed_activities = 0

    for activity in activities:
        if activity.status == "completed":
            completed_activities += 1

    print(f"Completed activities: {completed_activities}")

#show_statistics()


# 7. SAVE ACTIVITIES TO FILE AND READ THEM AGAIN
# Function, save activities
def save_activities_to_file():
    with path.open("w", encoding="UTF-8") as file:
        for activity in activities:
            file.write(f"{activity.title}|{activity.category}|{activity.date}|{activity.estimated_minutes}|{activity.status}\n")

# Function, read activities
def read_activities():
    activities.clear()

    try:
        with path.open("r", encoding="UTF-8") as file:
            for line in file:

                # Split the activity line into parts
                activity_parts = line.strip().split("|")

                title = activity_parts[0]
                category = activity_parts[1]
                date = activity_parts[2]
                estimated_minutes = int(activity_parts[3])
                status = activity_parts[4]

                # Create an Activity object
                activity = Activity(title, category, date, estimated_minutes, status)
                activities.append(activity)
                activity.show_info()

    except FileNotFoundError:
        print("Can't find activites file")


#save_activities_to_file()
#read_activities()


# MENU
while True:
    print("\n1. Register and show activities")
    print("2. Search by title or category")
    print("3. Filter by status")
    print("4. Sort by date or duration")
    print("5. Mark activity as completed")
    print("6. Show activities, total est. time and completed activities")
    print("7. Save activities to file and read them from file")
    print("8. Exit")

    menu_choice = input("Choose an option: ")

    if menu_choice == "1":
        add_activity()

        for activity in activities:
            activity.show_info()

    elif menu_choice == "2":
        search_activities()
    elif menu_choice == "3":
        filter_activities()
    elif menu_choice == "4":
        sort_activities()
    elif menu_choice == "5":
        mark_activity_completed()
    elif menu_choice == "6":
        show_statistics()
    elif menu_choice == "7":
        save_activities_to_file()
        read_activities()
    elif menu_choice == "8":
        break

    else:
        print("Not valid choice. Please try again.")

