"""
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
"""

# Task 1.2 - Analyze text

text = input("Write a text: ")

while text.strip() == "":
    print("The text can't be empty.")
    text = input("Write a text: ")

number_of_characters = len(text)
text_without_spaces = text.replace(" ", "")
number_without_spaces = len(text_without_spaces)

print("Number of characters:", number_of_characters)
print("Characters without spaces:", number_without_spaces)

print(f"This is the text with lower case: {text.lower()}")

print(f"This is the text backwards: {text[::-1]}")

if "python" in text.lower():
    print("The text contains the word 'python'")
else: print("The text doesn't contains the world 'python'")
