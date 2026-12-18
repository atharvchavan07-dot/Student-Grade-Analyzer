
# Student Grade Analyzer Using Python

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
        return "F"


def analyze_student():
    print("STUDENT GRADE ANALYZER")
    print("----------------------")

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    subjects = ["Maths", "Python", "DBMS", "DSA", "English"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                score = float(input("Enter marks in " + subject + ": "))
                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                else:
                    print("Enter marks between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    if all(score >= 40 for score in marks.values()):
        status = "PASS"
    else:
        status = "FAIL"

    print("\n===== STUDENT REPORT =====")
    print("Name:", name)
    print("Roll Number:", roll_no)

    for subject, score in marks.items():
        print(subject, ":", score)

    print("Total Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)
    print("Result:", status)


analyze_student()
