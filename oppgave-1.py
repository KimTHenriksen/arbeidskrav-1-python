# Task 1.1 - Calculate time spent

def calculate_time_spent():
    study_sessions = input("Number of study sessions: ")

    # Check if positive whole number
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


# Task 1.2 - Analyze text

def analyze_text():
    text = input("Write a text: ")

    while text.strip() == "":
        print("The text can't be empty.")
        text = input("Write a text: ")

    # Count characters with and without spaces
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


# Task 1.3 - Analyze a number interval

def analyze_number_interval():
    start = input("Write a start number: ")
    end = input("Write an end number: ")

    # Check that the numbers are whole numbers and that the start number is bigger than the end number
    while True:
        try:
            start = int(start)
            end = int(end)

            if start > end:
                print("Start number can't be bigger then end number'.")
                start = input("Write a start number: ")
                end = input("Write an end number: ")
            else:
                break

        except ValueError:
            print("Write whole number, not text or decimals.")
            start = input("Write a start number: ")
            end = input("Write an end number: ")


    sum_numbers = 0

    # Go through all the numbers in the interval
    for number in range(start, end + 1):
        if number % 2 == 0:
            print(f"Even number: {number}")
        if number % 3 == 0:
            print(f"Number divisible by 3: {number}")

        sum_numbers += number

    print(f"The sum of all number: {sum_numbers}")


#  Task 1 - Create a menu

while True:
    print("1. Calculate time spent")
    print("2. Analyze text")
    print("3. Analyse number interval")
    print("4. Exit")

    option = input("Choose an option: (1-4)")

    if option == "1":
        calculate_time_spent()
    elif option == "2":
        analyze_text()
    elif option == "3":
        analyze_number_interval()
    elif option == "4":
        print("Exit")
        break
    else:
        print("Invalid option. Choose 1, 2, 3 or 4.")


