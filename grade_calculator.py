print("=== Student Average Calculator ===")

while True:
    # Validate student name - only text allowed
    while True:
        student_name = input("\nEnter the student's name (or type 'exit' to quit): ")
        if student_name.lower() == "exit":
            print("\nExiting the program. Goodbye!")
            exit()
        
        # Check if name contains only letters and spaces
        if student_name.replace(" ", "").isalpha() and len(student_name.strip()) > 0:
            break
        else:
            print("Invalid input. Student name must contain only letters and spaces.")

    subjects = []
    marks = []

    # Get 3 subjects and marks
    for i in range(1, 4):
        # Validate subject name - only text allowed
        while True:
            subject = input(f"Enter Subject {i} name: ")
            if subject.replace(" ", "").isalpha() and len(subject.strip()) > 0:
                break
            else:
                print("Invalid input. Subject name must contain only letters and spaces.")
        
        # Validate mark - only numbers allowed (0-100)
        while True:
            try:
                mark = float(input(f"Enter the mark for {subject}: "))
                if 0 <= mark <= 100:
                    break
                else:
                    print("Mark must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a number.")
        subjects.append(subject)
        marks.append(mark)

    # Calculate average
    average = sum(marks) / len(marks)

    # Assign grade
    if average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"

    # Print formatted output
    print("\n" + "-"*40)
    print(f"Student Name : {student_name}")
    print(f"Average      : {average:.2f}")
    print(f"Grade        : {grade}")
    print("-"*40)