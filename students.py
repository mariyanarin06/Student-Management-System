import sqlite3

# Database connection
def connect_db():
    return sqlite3.connect("student_management.db")


# Create student table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        course TEXT,
        phone TEXT
    )
    """)

    conn.commit()
    conn.close()


# Add student
def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    course = input("Enter course: ")
    phone = input("Enter phone number: ")

    cursor.execute(
        "INSERT INTO students(name, age, gender, course, phone) VALUES(?,?,?,?,?)",
        (name, age, gender, course, phone)
    )

    conn.commit()
    conn.close()

    print("Student added successfully!")


# View students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        for student in records:
            print(student)
    else:
        print("No student records found.")

    conn.close()


# Search student
def search_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter student name to search: ")

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    records = cursor.fetchall()

    if records:
        for student in records:
            print(student)
    else:
        print("Student not found.")

    conn.close()


# Update student
def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID to update: "))

    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    gender = input("Enter new gender: ")
    course = input("Enter new course: ")
    phone = input("Enter new phone number: ")

    cursor.execute("""
    UPDATE students
    SET name=?, age=?, gender=?, course=?, phone=?
    WHERE id=?
    """,
    (name, age, gender, course, phone, student_id))

    conn.commit()
    conn.close()

    print("Student updated successfully!")


# Delete student
def delete_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    print("Student deleted successfully!")


# Run table creation when file starts
create_table()