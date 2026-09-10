# Task 1.1 - Calculate time spent

study_sessions = input("Number of study sessions: ")

while not study_sessions.isdigit() or int(study_sessions) <= 0:
    print("Please write a positive number.")
    study_sessions = (input("Number of study sessions: "))

study_sessions = int(study_sessions)


minutes_per_session = (input("Minutes per session: "))

while not minutes_per_session.isdigit() or int(minutes_per_session) <= 0:
    print("Please write a positive number.")
    minutes_per_session = (input("Minutes per session: "))

minutes_per_session = int(minutes_per_session)


total_time = study_sessions * minutes_per_session

hours = total_time // 60
minutes = total_time % 60

print(f"Total time {hours} hours and {minutes} minutes.")