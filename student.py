
from database import connect_db


# ADD STUDENT
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    department = input("Enter department: ")
    email = input("Enter email: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, age, department, email) VALUES (?, ?, ?, ?)",
        (name, age, department, email)
    )

    conn.commit()
    conn.close()

    print("Student added successfully!")


# VIEW STUDENTS
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if len(students) == 0:
        print("No students found!")
    else:
        for student in students:
            print("-------------------------")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Department:", student[3])
            print("Email:", student[4])

    conn.close()


# SEARCH STUDENT
def search_student():
    student_id = int(input("Enter Student ID: "))

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\n===== STUDENT FOUND =====")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])
        print("Email:", student[4])
    else:
        print("Student not found!")

    conn.close()


# UPDATE STUDENT
def update_student():
    student_id = int(input("Enter Student ID to update: "))

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nCurrent Details:")
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])
        print("Email:", student[4])

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        department = input("Enter new department: ")
        email = input("Enter new email: ")

        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, department = ?, email = ?
            WHERE id = ?
        """, (name, age, department, email, student_id))

        conn.commit()
        print("Student updated successfully!")

    else:
        print("Student not found!")

    conn.close()


# DELETE STUDENT
def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Name:", student[1])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (student_id,)
            )

            conn.commit()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled!")

    else:
        print("Student not found!")

    conn.close()
