import json

# Function to load student records from file
def load_students():
    try:
        file = open("students.json", "r")
        students = json.load(file)
        file.close()
        return students

    except FileNotFoundError:
        return []


# Function to save student records
def save_students(students):
    file = open("students.json", "w")
    json.dump(students, file, indent=4)
    file.close()


# Function to add a student
def add_student(students):

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    # Check if roll number already exists
    for student in students:
        if student["roll"] == roll:
            print("Student with this roll number already exists!")
            return

    marks = []

    print("Enter marks for 3 subjects:")

    for i in range(3):
        while True:
            try:
                mark = float(input(f"Subject {i+1}: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Create a dictionary for the student
    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)

    save_students(students)

    print("Student added successfully!")


# Function to view all students
def view_students(students):

    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print("\n----------------------")
        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])


# Function to search for a student
def search_student(students):

    roll = input("Enter roll number to search: ")

    for student in students:

        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


# Function to calculate average marks
def calculate_average(students):

    roll = input("Enter roll number: ")

    for student in students:

        if student["roll"] == roll:

            marks = student["marks"]

            average = sum(marks) / len(marks)

            print("Student:", student["name"])
            print("Average Marks:", round(average, 2))

            return

    print("Student not found.")


# Main program
students = load_students()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        calculate_average(students)

    elif choice == "5":
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid choice! Please try again.")
