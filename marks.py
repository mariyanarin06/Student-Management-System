import sqlite3

# Database connection
def connect_db():
    return sqlite3.connect("student_management.db")


# Create marks table
def create_marks_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS marks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject TEXT,
        marks INTEGER
    )
    """)

    conn.commit()
    conn.close()


# Add marks
def add_marks():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))
    subject = input("Enter subject: ")
    marks = int(input("Enter marks: "))

    cursor.execute(
        "INSERT INTO marks(student_id, subject, marks) VALUES(?,?,?)",
        (student_id, subject, marks)
    )

    conn.commit()
    conn.close()

    print("Marks added successfully!")


# View marks
def view_marks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM marks")
    data = cursor.fetchall()

    if data:
        for row in data:
            print(row)
    else:
        print("No marks found.")

    conn.close()


# Calculate grade
def calculate_grade():
    student_id = int(input("Enter student ID: "))

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT SUM(marks) FROM marks WHERE student_id=?",
        (student_id,)
    )

    result = cursor.fetchone()[0]

    if result is None:
        print("No marks found.")
    else:
        percentage = result / 5

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "Fail"

        print("Total Marks:", result)
        print("Percentage:", percentage)
        print("Grade:", grade)

    conn.close()


# Menu
create_marks_table()

while True:
    print("\n===== Marks Management System =====")
    print("1. Add Marks")
    print("2. View Marks")
    print("3. Calculate Grade")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_marks()

    elif choice == "2":
        view_marks()

    elif choice == "3":
        calculate_grade()

    elif choice == "4":
        print("Exit")
        break

    else:
        print("Invalid choice")