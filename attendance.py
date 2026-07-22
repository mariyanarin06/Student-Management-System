import sqlite3


# Database connection
def connect_db():
    return sqlite3.connect("student_management.db")


# Create attendance table
def create_attendance_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


# Mark attendance
def mark_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))
    date = input("Enter date (DD-MM-YYYY): ")
    status = input("Enter attendance status (Present/Absent): ")

    cursor.execute(
        "INSERT INTO attendance(student_id, date, status) VALUES(?,?,?)",
        (student_id, date, status)
    )

    conn.commit()
    conn.close()

    print("Attendance marked successfully!")


# View attendance
def view_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    records = cursor.fetchall()

    if records:
        for record in records:
            print(record)
    else:
        print("No attendance records found.")

    conn.close()


# Search attendance
def search_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM attendance WHERE student_id=?",
        (student_id,)
    )

    records = cursor.fetchall()

    if records:
        for record in records:
            print(record)
    else:
        print("No attendance found for this student.")

    conn.close()


# Create table when file runs
create_attendance_table()


# Menu for testing
while True:
    print("\n===== Attendance Management System =====")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Search Attendance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        mark_attendance()

    elif choice == "2":
        view_attendance()

    elif choice == "3":
        search_attendance()

    elif choice == "4":
        print("Exit")
        break

    else:
        print("Invalid choice")