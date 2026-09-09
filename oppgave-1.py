# Task 1.1 - Calculate time spent

study_sessions = int(input("Number of study sessions: "))

while study_sessions <= 0:
    print("Please write a positive number.")
    study_sessions = int(input("Number of study sessions: "))


minutes_per_session = int(input("Minutes per session: "))

while minutes_per_session <= 0:
    print("Please write a positive number.")
    minutes_per_session = int(input("Minutes per session: "))


total_time = study_sessions * minutes_per_session

hours = total_time // 60
minutes = total_time % 60

print(f"Total time {hours} hours and {minutes} minutes.")