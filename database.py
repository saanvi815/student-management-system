
import sqlite3

def connect_db():
    conn = sqlite3.connect("database/students.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            department TEXT,
            email TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_sample_students():
    first_names = [
        "Arun", "Rahul", "Priya", "Sneha", "Kavin",
        "Divya", "Vijay", "Anu", "Rohit", "Meena"
    ]

    last_names = [
        "Kumar", "Sharma", "Reddy", "Patel", "Singh"
    ]

    departments = ["CSE", "IT", "ECE", "EEE", "MECH"]

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT email FROM students")
    existing_emails = {row[0] for row in cursor.fetchall()}

    students = []

    for i, first in enumerate(first_names):
        for j, last in enumerate(last_names):
            name = first + " " + last
            age = 18 + ((i + j) % 5)
            department = departments[(i + j) % 5]
            email = (first + "." + last + "@gmail.com").lower()

            if email not in existing_emails:
                students.append((name, age, department, email))

    cursor.executemany("""
        INSERT INTO students (name, age, department, email)
        VALUES (?, ?, ?, ?)
    """, students)

    conn.commit()
    conn.close()

    if students:
        print(len(students), "sample students added!")
