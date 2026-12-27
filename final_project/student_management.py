# Student Management System: manages student records and exam scores

# Stores all student records in memory
students = []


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
    print("Student registered successfully")


# Displays all registered students and their scores
def view():
    if not students:
        print("No students registered yet")

    for student in students:
        print(f"{student['id']} - {student['name']}")
        print(f"Scores: {student['scores']}")


# Finds a student by ID, used by the functions below
def find_student():
    student_id = input("Enter ID: ").strip()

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
        new_name = input("New name: ").strip()

        if new_name:
            student["name"] = new_name
            print("Student updated")
        else:
            print("Name cannot be empty")


# Deletes a student record
def delete():
    student = find_student()

    if student:
        students.remove(student)
        print("Student deleted")


# Adds an examination score to a student's record
def add_scores():
    student = find_student()

    if student:
        try:
            score = float(input("Enter examination score: "))

            if 0 <= score <= 100:
                student["scores"].append(score)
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
            print(f"Average: {average:.2f}")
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

            print(f"Average: {average:.2f}")
            print(f"Grade: {grade}")
        else:
            print("No scores available")


# Main menu: keeps running until the user exits
while True:
    print("\n=============================================")
    print("STUDENT MANAGEMENT SYSTEM".center(45))
    print("=============================================")

    print("1. Register Student")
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
