# Study sessions, a list of dict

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


def register_session():
    topic = input("Topic: ")

    while topic.strip() == "":
        print("Topic can't be empty.")
        topic = input("Topic: ")

    while True:
        try:
            duration_minutes = int(input("Duration in minutes: "))

            if duration_minutes <= 0:
                print("Please write a number.")
            else:
              break

        except ValueError:
            print("Please write a number.")

    status = input("Status: planned or completed: ")


    while status != "planned" and status != "completed":
        print("Status must be planned or completed.")
        status = input("Status: planned or completed: ")


    study_sessions.append({
        "topic": topic,
        "duration_minutes": duration_minutes,
        "status": status
    })

def show_all_sessions():
    for session in study_sessions:
        print(session)


def show_completed_sessions():
    for session in study_sessions:
        if session["status"] == "completed":
            print(session)

def search_word_in_topic():
    while True:
        search_word = input("Search for a word: ")
        result = False

        for session in study_sessions:
            if search_word.lower() in session["topic"].lower():
                print(session)
                result = True


        if result == False:
                print("No study session found.")


def get_duration(session):
    return session["duration_minutes"]

def sort_session_by_duration():
    study_sessions.sort(key=get_duration)
    study_sessions.reverse()
    print(study_sessions)

def show_completed_duration():
    total_duration = 0
    completed_count = 0

    for session in study_sessions:
        if session["status"] == "completed":
            total_duration += session["duration_minutes"]
            completed_count += 1

    if completed_count > 0:
        average_duration = total_duration / completed_count
        print("Total duration for completed sessions:", total_duration)
        print("Average duration for completed sessions:", average_duration)

    else:
        print("Can't find any completed sessions.")


# Menu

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
