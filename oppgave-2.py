# Study sessions stored in five dictonaries in the list below.
study_sessions = [
    {
    "topic": "Math",
    "duration_minutes":  60,
    "status": "completed"
    },

    {
    "topic": "English",
    "duration_minutes": 60,
    "status": "completed"
    },

    {
    "topic": "Geography",
    "duration_minutes": 45,
    "status": "planned"
    },
{
    "topic": "Science",
    "duration_minutes": 45,
    "status": "completed"
    },

{
    "topic": "History",
    "duration_minutes": 45,
    "status": "planned"
    }
]

# Function for register a new study session
def register_session():
    topic = input("Topic: ")

# Check that topic isn't empty
    while topic.strip() == "":
        print("Topic can't be empty.")
        topic = input("Topic: ")

# Ask for duration and verfiy it is a postive number
    while True:
        try:
            duration_minutes = int(input("Duration in minutes: "))

            if duration_minutes <= 0:
                print("Please write a positive number.")
            else:
              break

        except ValueError:
            print("Please write a positive number.")

# Ask for if status is planned or completed
    status = input("Status: planned or completed: ")

# Verify status and ask again if not planned or completed
    while status != "planned" and status != "completed":
        print("Status must be planned or completed.")
        status = input("Status: planned or completed: ")

# Use .append to add the new study session to the list
    study_sessions.append({
        "topic": topic,
        "duration_minutes": duration_minutes,
        "status": status
    })

# Function, I use a for loop to go through all study sessions
def show_all_sessions():
    for session in study_sessions:
        print(session)

# Function,  I use a for loop to go through all completed study sessions
def show_completed_sessions():
    for session in study_sessions:
        if session["status"] == "completed":
            print(session)

# Function to search for a word in topic
# result starts False before the for loop
# I use for loop to search through the topics
# I use lower() to be able to search with both capital and small letters
# The result turns True if it's a match and it will print out
# If result still is False, another print with no session found

def search_word_in_topic():
    search_word = input("Search for a word: ")

    while search_word.strip() == "":
        print("Can not be empty,")
        search_word = input("Search for a word: ")

    result = False

    for session in study_sessions:
        if search_word.lower() in session["topic"].lower():
            print(session)
            result = True


    if result == False:
            print("No study session found.")


# Function to return the duration of each study session
def get_duration(session):
    return session["duration_minutes"]

# Function to sort sessions by duration (.sort=key=get_duration)
# Use .reverse to show the longest sessions first
def sort_session_by_duration():
    study_sessions.sort(key=get_duration)
    study_sessions.reverse()
    print(study_sessions)

# Function to show completed sessions and duration
def show_completed_duration():
    total_duration = 0
    completed_count = 0

# I use a for loop to find the completed sessions
# Add the duration to the completed study session in total_duration
# Count completed sessions with completed_count += 1
    for session in study_sessions:
        if session["status"] == "completed":
            total_duration += session["duration_minutes"]
            completed_count += 1

# Check if there are any completed sessions and calculate the average
    if completed_count > 0:
        average_duration = total_duration / completed_count
        print("Total duration for completed sessions:", total_duration)
        print("Average duration for completed sessions:", average_duration)

    else:
        print("Can't find any completed sessions.")


# Menu
# I use a while loop so the menu is shown again after each action until the user Exit
while True:
    print("1. Register a study session.")
    print("2. Show all study sessions.")
    print("3. Show completed study sessions.")
    print("4. Search for a word in topic.")
    print("5. Sort session by duration (longest first).")
    print("6. Show total and average duration for completed sessions.")
    print("7. Exit.")

    option = input("Choose an option: ")

    if option == "1":
        register_session()

    elif option == "2":
        show_all_sessions()

    elif option == "3":
        show_completed_sessions()

    elif option == "4":
        search_word_in_topic()

    elif option == "5":
        sort_session_by_duration()

    elif option == "6":
        show_completed_duration()

    elif option == "7":
        print("Exit")
        break

    else:
        print("Not valid option. Please choose 1-7.")
