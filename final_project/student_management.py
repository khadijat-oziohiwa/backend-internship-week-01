
import json

# Stores all student records
students = []


# Loads previously saved student records
def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []


# Saves student records to a JSON file
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Registers a new student
def register():
    name = input("Name: ").strip()
    student_id = input("ID: ").strip()

    if not name or not student_id:
        print("Name and ID cannot be empty")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists")
            return

    students.append({"name": name, "id": student_id, "scores": []})
    save_students()

    print("Student registered successfully")


# Displays all registered students and their scores
def view():
    for student in students:
        print(f"{student['id']} - {student['name']}")
        print(f"Scores: {student['scores']}")


# Searches for a student using their ID
def find_student():
    student_id = input("Enter ID: ")

    for student in students:
        if student["id"] == student_id:
            return student

    print("Student not found")
    return None


# Searches and displays a particular student
def search():
    student = find_student()

    if student:
        print(f"{student['id']} - {student['name']}")


# Updates a student's name
def update():
    student = find_student()

    if student:
        student["name"] = input("New name: ")
        save_students()

        print("Student updated")


# Deletes a student record
def delete():
    student = find_student()

    if student:
        students.remove(student)
        save_students()

        print("Student deleted")


# Adds examination scores to a student's record
def add_scores():
    student = find_student()

    if student:
        try:
            score = float(input("Enter examination score: "))

            if 0 <= score <= 100:
                student["scores"].append(score)
                save_students()
                print("Score added successfully")
            else:
                print("Score must be between 0 and 100")

        except ValueError:
            print("Invalid input. Enter a number.")


# Calculates the average of a student's scores
def calculate_average():
    student = find_student()

    if student:
        if student["scores"]:
            average = sum(student["scores"]) / len(student["scores"])
            print(f"Average: {average}")
        else:
            print("No scores available")


# Calculates a student's average and assigns a grade
def grade_student():
    student = find_student()

    if student:
        if student["scores"]:
            average = sum(student["scores"]) / len(student["scores"])

            if average >= 70:
                grade = "A"
            elif average >= 60:
                grade = "B"
            elif average >= 50:
                grade = "C"
            else:
                grade = "F"

            print(f"Average: {average}")
            print(f"Grade: {grade}")

        else:
            print("No scores available")


# Loads saved records when the program starts
load_students()


# Main menu: keeps the program running until the user exits
while True:
    print("\n===============================================")
    print("STUDENT MANAGEMENT SYSTEM".center(45))
    print("===============================================")

    print("\n1. Register Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Add Examination Scores")
    print("7. Calculate Average")
    print("8. Grade Student")
    print("9. Exit")

    choice = input("Select: ")

    if choice == "1":
        register()
    elif choice == "2":
        view()
    elif choice == "3":
        search()
    elif choice == "4":
        update()
    elif choice == "5":
        delete()
    elif choice == "6":
        add_scores()
    elif choice == "7":
        calculate_average()
    elif choice == "8":
        grade_student()
    elif choice == "9":
        print("Exiting Student Management System...")
        break
    else:
        print("Invalid option")
