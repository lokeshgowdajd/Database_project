import sqlite3

# 1. Connect to SQLite database (creates 'students.db' file if it doesn't exist)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# 2. Enable foreign key support in SQLite (disabled by default)
cursor.execute("PRAGMA foreign_keys = ON;")

# 3. Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS StudentDetails (
    id INT PRIMARY KEY,
    name VARCHAR(50),   
    location VARCHAR(50),   
    email VARCHAR(100),
    join_Date DATE
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS StudentScores (
    id INT,
    subject VARCHAR(50),
    marks INT,
    FOREIGN KEY (id) REFERENCES StudentDetails(id)
);
""")

# 4. Define Data to Insert
student_details = [
    (1, "Lokesh", "Karnataka", "lokesh@example.com", "2026-07-07"),
    (2, "Ananya Rao", "Maharashtra", "ananya@example.com", "2026-07-01"),
    (3, "Arjun Mehta", "Delhi", "arjun@example.com", "2026-07-02"),
    (4, "Saniya Khan", "karnataka", "saniya@example.com", "2026-07-02"),
    (5, "Rahul Sharma", "Uttar Pradesh", "rahul@example.com", "2026-07-03"),
    (6, "Priya Nair", "Kerala", "priya@example.com", "2026-07-04"),
    (7, "Vikram Das", "West Bengal", "vikram@example.com", "2026-07-04"),
    (8, "Sneha Patel", "kerala", "sneha@example.com", "2026-07-05"),
    (9, "Rohan Joshi", "Madhya Pradesh", "rohan@example.com", "2026-07-06"),
    (10, "Divya Teja", "Andhra Pradesh", "divya@example.com", "2026-07-07"),
]

student_scores = [
    (1, "Mathematics", 95),
    (2, "Science", 88),
    (3, "Mathematics", 76),
    (4, "English", 91),
    (5, "Science", 84),
    (6, "History", 89),
    (7, "Mathematics", 95),
    (8, "English", 72),
    (9, "Computer Science", 98),
    (10, "Science", 81),
]

# 5. Insert Data Safely (using executemany to avoid duplicate code blocks)
try:
    cursor.executemany(
        "INSERT INTO StudentDetails VALUES (?, ?, ?, ?, ?);", student_details
    )
    cursor.executemany("INSERT INTO StudentScores VALUES (?, ?, ?);", student_scores)
    # Commit changes to database file
    conn.commit()
    print("Database created and 10 records inserted successfully!")
except sqlite3.IntegrityError:
    print("Data already exists in the database.")

conn.close()