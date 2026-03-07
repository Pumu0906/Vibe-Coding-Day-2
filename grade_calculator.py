# grade_calculator.py

while True:
    print("\n--- Grade Calculator ---")
    
    # Ask for student's name
    name = input("Enter student's name (or type 'Exit' to quit): ")
    if name.strip().lower() == "exit":
        print("Exiting the program...")
        break

    try:
        # Ask for 3 subject marks
        marks1 = float(input("Enter mark for Subject 1: "))
        marks2 = float(input("Enter mark for Subject 2: "))
        marks3 = float(input("Enter mark for Subject 3: "))
    except ValueError:
        print("Invalid input! Please enter numeric marks.")
        continue

    # Calculate average
    average = (marks1 + marks2 + marks3) / 3

    # Determine grade
    if average >= 75:
        grade = "A"
    elif 60 <= average < 75:
        grade = "B"
    elif 40 <= average < 60:
        grade = "C"
    else:
        grade = "Fail"

    # Print formatted output
    print("\n" + "-"*30)
    print(f"Name    : {name}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
    print("-"*30)