import mysql.connector
from datetime import date


# Database Configuration

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root123",
    "auth_plugin": "mysql_native_password"
}

DB_NAME = "employee_system"


# Database Connections
 
def connect_server():
    return mysql.connector.connect(**DB_CONFIG)

def connect_db():
    return mysql.connector.connect(**DB_CONFIG, database=DB_NAME)


# Setup Database & Tables

def setup_database():
    conn = connect_server()
    cur = conn.cursor()

    cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    conn.commit()
    conn.close()

    conn = connect_db()
    cur = conn.cursor()

    # Employee Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id VARCHAR(20) PRIMARY KEY,
        name VARCHAR(100),
        department VARCHAR(100)
    )
    """)

    # Attendance Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INT AUTO_INCREMENT PRIMARY KEY,
        emp_id VARCHAR(20),
        day DATE,
        status VARCHAR(20),
        FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
    )
    """)

    conn.commit()
    conn.close()
    print("Database & tables ready.")


# Employee CRUD

def add_employee():
    conn = connect_db()
    cur = conn.cursor()

    emp_id = input("Employee ID: ")
    name = input("Name: ")
    dept = input("Department: ")

    try:
        cur.execute(
            "INSERT INTO employees VALUES (%s, %s, %s)",
            (emp_id, name, dept)
        )
        conn.commit()
        print("Employee added.")
    except:
        print("Employee already exists.")

    conn.close()

def view_employees():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM employees")
    for row in cur.fetchall():
        print(row)

    conn.close()

def update_employee():
    conn = connect_db()
    cur = conn.cursor()

    emp_id = input("Employee ID: ")
    name = input("New Name: ")
    dept = input("New Department: ")

    cur.execute(
        "UPDATE employees SET name=%s, department=%s WHERE emp_id=%s",
        (name, dept, emp_id)
    )
    conn.commit()
    print("Employee updated.")
    conn.close()

def delete_employee():
    conn = connect_db()
    cur = conn.cursor()

    emp_id = input("Employee ID: ")
    cur.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
    conn.commit()
    print("Employee deleted.")
    conn.close()


# Attendance

def mark_attendance():
    conn = connect_db()
    cur = conn.cursor()

    emp_id = input("Employee ID: ")
    status = input("Status (Present / Absent / Late): ")

    cur.execute(
        "INSERT INTO attendance (emp_id, day, status) VALUES (%s, %s, %s)",
        (emp_id, date.today(), status)
    )
    conn.commit()
    print("Attendance recorded.")
    conn.close()

def view_attendance():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
    SELECT emp_id, day, status FROM attendance
    """)
    for row in cur.fetchall():
        print(row)

    conn.close()


# Simple AI Analysis

def ai_analysis():
    conn = connect_db()
    cur = conn.cursor()

    print("\n--- AI Attendance Analysis ---")

    # Frequent Absence
    cur.execute("""
    SELECT emp_id, COUNT(*) 
    FROM attendance 
    WHERE status='Absent'
    GROUP BY emp_id
    HAVING COUNT(*) >= 3
    """)
    for row in cur.fetchall():
        print(f"AI: Employee {row[0]} is frequently absent.")

    # Frequent Late
    cur.execute("""
    SELECT emp_id, COUNT(*) 
    FROM attendance 
    WHERE status='Late'
    GROUP BY emp_id
    HAVING COUNT(*) >= 3
    """)
    for row in cur.fetchall():
        print(f"AI: Employee {row[0]} is often late.")

    print("AI analysis complete.\n")
    conn.close()


# Menu

def menu():
    setup_database()
    while True:
        print("""
1. Add Employee
2. View Employees
3. Update Employee
4. Delete Employee
5. Mark Attendance
6. View Attendance
7. AI Attendance Analysis
8. Exit
        """)

        choice = input("Choice: ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            mark_attendance()
        elif choice == "6":
            view_attendance()
        elif choice == "7":
            ai_analysis()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")

menu()