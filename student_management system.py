students = []


# ==============================
# ADD STUDENT
# ==============================

def add_student():

    print("\n========== ADD STUDENT ==========")

    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    gender = input("Enter Gender: ")
    email = input("Enter Email: ")

    student = {
        "ID": student_id,
        "Name": name,
        "Age": age,
        "Course": course,
        "Gender": gender,
        "Email": email
    }

    students.append(student)

    print("\n✅ Student added successfully!")


# ==============================
# VIEW STUDENTS
# ==============================

def view_students():

    print("\n========== ALL STUDENTS ==========")

    if not students:
        print("No students found.")
        return

    for student in students:

        print("------------------------------")
        print("ID     :", student["ID"])
        print("Name   :", student["Name"])
        print("Age    :", student["Age"])
        print("Course :", student["Course"])
        print("Gender :", student["Gender"])
        print("Email  :", student["Email"])


# ==============================
# SEARCH STUDENT
# ==============================

def search_student():

    print("\n========== SEARCH STUDENT ==========")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["ID"] == student_id:

            print("\n✅ Student Found")
            print("------------------------------")
            print("ID     :", student["ID"])
            print("Name   :", student["Name"])
            print("Age    :", student["Age"])
            print("Course :", student["Course"])
            print("Gender :", student["Gender"])
            print("Email  :", student["Email"])

            return

    print("❌ Student not found.")


# ==============================
# DELETE STUDENT
# ==============================

def delete_student():

    print("\n========== DELETE STUDENT ==========")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["ID"] == student_id:

            students.remove(student)

            print("✅ Student deleted successfully.")

            return

    print("❌ Student not found.")


# ==============================
# MAIN MENU
# ==============================

def main():

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("\nThank you! 👋")
            break

        else:
            print("❌ Invalid choice.")


# Start program
main()
