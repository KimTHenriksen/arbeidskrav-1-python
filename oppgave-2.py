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


    duration_minutes = int(input("Duration in minutes: "))

    while duration_minutes <= 0:
        print("Duration must be a positive number: ")
        duration_minutes = int(input("Duration in minutes: "))

    status = input("Status: planned or completed: ")

    while status != "planned" and status != "completed":
        print("Status must be planned or completed.")
        status = input("Status: planned or completed: ")


    study_sessions.append({
        "topic": topic,
        "duration_minutes": duration_minutes,
        "status": status
    })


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

    if option == 7:
        print("Exit")
        break

