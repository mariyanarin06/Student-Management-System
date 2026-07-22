import sqlite3

# Create database connection
def create_connection():
    conn = sqlite3.connect("student_management.db")
    return conn


# Create all tables
def create_tables():

    conn = create_connection()
    cursor = conn.cursor()

    # Student table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        course TEXT,
        phone TEXT
    )
    """)

    # Marks table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS marks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject TEXT,
        marks INTEGER
    )
    """)

    # Attendance table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully!")
    print("Students table created!")
    print("Marks table created!")
    print("Attendance table created!")


# Run program
create_tables()