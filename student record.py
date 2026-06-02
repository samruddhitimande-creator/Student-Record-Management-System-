students = []

def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    marks = input("Enter Marks: ")
    subjects = input("Enter Subjects: ")

    student = {
        "name": name,
        "age": age,
        "marks": marks,
        "subjects": subjects
    }

    students.append(student)
    save_data()
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No records found.")
        return

    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])
        print("Subjects:", student["subjects"])


def edit_student():
    name = input("Enter student name to edit: ")

    for student in students:
        if student["name"] == name:
            student["age"] = input("Enter new Age: ")
            student["marks"] = input("Enter new Marks: ")
            student["subjects"] = input("Enter new Subjects: ")
            save_data()
            print("Student updated successfully!")
            return

    print("Student not found.")


def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"] == name:
            students.remove(student)
            save_data()
            print("Student deleted successfully!")
            return

    print("Student not found.")


def save_data():
    file = open("students.txt", "w")

    for student in students:
        file.write(
            student["name"] + "," +
            student["age"] + "," +
            student["marks"] + "," +
            student["subjects"] + "\n"
        )

    file.close()


def load_data():
    try:
        file = open("students.txt", "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 4:
                students.append({
                    "name": data[0],
                    "age": data[1],
                    "marks": data[2],
                    "subjects": data[3]
                })

        file.close()

    except FileNotFoundError:
        pass


load_data()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Edit Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        edit_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")