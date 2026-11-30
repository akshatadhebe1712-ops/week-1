
# STUDENT GRADE MANAGEMENT SYSTEM

students = []

# Function to calculate grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"


# Function to add student
def add_student():

    print("\n--- Add Student Details ---")

    name = input("Enter Student Name: ")

    roll_no = input("Enter Roll Number: ")

    marks = []

    for i in range(1, 4):

        while True:
            try:
                mark = float(input("Enter Subject " + str(i) + " Marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter valid numeric marks.")

    total = sum(marks)
    percentage = total / 3

    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

    print("\nStudent Added Successfully!")


# Function to display students
def display_students():

    print("\n--- All Student Records ---")

    if len(students) == 0:
        print("No Student Records Found.")
        return

    for student in students:

        print("\nStudent Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", student["marks"])
        print("Total:", student["total"])
        print("Percentage:", round(student["percentage"], 2), "%")
        print("Grade:", student["grade"])


# Function to search student
def search_student():

    name = input("Enter Student Name to Search: ")

    found = False

    for student in students:

        if student["name"].lower() == name.lower():

            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Percentage:", round(student["percentage"], 2), "%")
            print("Grade:", student["grade"])

            found = True

    if not found:
        print("Student Not Found.")


# Main Menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            print("Thank You for Using Student Management System!")
            break

        else:
            print("Invalid Choice! Try Again.")


main()
