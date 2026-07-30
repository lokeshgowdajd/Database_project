import sqlite3

# 1. Connect to SQLite database (creates 'Data_base.db' file if it doesn't exist)
conn = sqlite3.connect("Data_base.db")
cursor = conn.cursor()

# 2. Enable foreign key support in SQLite (disabled by default)
cursor.execute("PRAGMA foreign_keys = ON;")

# 3. Create Tables
cursor.execute("""
CREATE TABLE OrderDetails (
    OrderID INT PRIMARY KEY,
    CustomerID INT,
    ProductName VARCHAR(100) NOT NULL,
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10,2) NOT NULL,
    OrderDate DATE,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);
""")

cursor.execute("""
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY,
    CustomerName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    Phone VARCHAR(15),
    City VARCHAR(50),
    Country VARCHAR(50)
);
""")

# 4. Define Data to Insert
Customers = [
    (101, 'Lokesh', 'lokesh@gmail.com', '9876543210', 'Bangalore', 'India'),
    (102, 'Rahul', 'rahul@gmail.com', '9876543211', 'Mysore', 'India'),
    (103, 'Ananya', 'ananya@gmail.com', '9876543212', 'Mangalore', 'India'),
    (104, 'Priya', 'priya@gmail.com', '9876543213', 'Chennai', 'India'),
    (105, 'Karthika', 'karthika@gmail.com', '9876543214', 'Hyderabad', 'India'),
    (106, 'Kiran', 'kiran@gmail.com', '9876443254', 'Hyderabad', 'India'),
    (107, 'Kiran', 'kiran123@gmail.com', '9876543218', 'Pune', 'India'),
    (108, 'sathish', 'sathish@gmail.com', '9876643214', 'Dhelli', 'India')
]

OrderDetails = [
    (1001, 101, 'Laptop', 1, 55000.00, '2026-07-10'),
    (1002, 102, 'Mouse', 2, 500.00, '2026-07-11'),
    (1003, 101, 'Keyboard', 1, 1200.00, '2026-07-12'),
    (1004, 103, 'Monitor', 2, 15000.00, '2026-07-13'),
    (1005, 105, 'Printer', 1, 8500.00, '2026-04-4'),
    (1006, 106, 'Books', 11, 500.00, '2026-09-1')
]

# 5. Insert Data Safely (using executemany to avoid duplicate code blocks)
try:
    cursor.executemany(
        "INSERT INTO Customers VALUES (?, ?, ?, ?, ?, ?);", Customers
    )
    cursor.executemany("INSERT INTO OrderDetails VALUES (?, ?, ?, ?, ?, ?);", OrderDetails)
    # Commit changes to database file
    conn.commit()
    print("Database created and 10 records inserted successfully!")
except sqlite3.IntegrityError:
    print("Data already exists in the database.")

conn.close()