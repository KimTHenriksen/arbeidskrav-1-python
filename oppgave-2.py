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

# Menu

while True:
    print("1. Register at study session.")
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