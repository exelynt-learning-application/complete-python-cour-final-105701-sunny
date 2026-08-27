def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


def student_result():
    name = input("Enter student name: ")
    subjects = int(input("Enter number of subjects: "))

    total = 0
    failed = False

    for i in range(1, subjects + 1):
        marks = float(input(f"Enter marks for subject {i}: "))

        # Validate marks
        while marks < 0 or marks > 100:
            print("Invalid marks. Please enter marks between 0 and 100.")
            marks = float(input(f"Enter marks for subject {i}: "))

        total += marks

        # Check if the student failed in any subject
        if marks < 40:
            failed = True

    average = total / subjects

    if failed:
        result = "Fail"
        grade = "Fail"
    else:
        result = "Pass"
        grade = calculate_grade(average)

    print("\n----- Student Result -----")
    print("Student Name:", name)
    print("Number of Subjects:", subjects)
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)


# Run the program
student_result()
