""" Q16. Write a Python program using mysql.connector to connect to a MySQL database,
create a table students, insert multiple records, and display them. And, extend the
program to allow user-driven operations:
• Add new records
• Update marks
• Delete a record
• Search by roll number """

 # pip install mysql-connector-python

import mysql.connector
from mysql.connector import errorcode

# -------------------- CONFIG --------------------
DB_HOST = "127.0.0.1"
DB_USER = "root"
DB_PASS = "secret"
DB_NAME = "school"
TABLE_NAME = "students"
# ------------------------------------------------

def server_connection():
    """Connect to MySQL server (no DB selected)."""
    return mysql.connector.connect(host=DB_HOST, user=DB_USER, password=DB_PASS)

def db_connection():
    """Connect to the specific database."""
    return mysql.connector.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME)

def ensure_database_and_table():
    """Create database and table if they do not exist."""
    conn = cur = None
    try:
        conn = server_connection()
        conn.autocommit = True
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
        cur.close(); conn.close()

        conn = db_connection()
        cur = conn.cursor()
        cur.execute(f"""
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                roll INT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                marks INT NOT NULL CHECK (marks >= 0)
            )
        """)
        conn.commit()
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def insert_initial_records():
    """Insert some seed records (skips duplicates)."""
    rows = [
        (101, "Asha", 88),
        (102, "Rahul", 76),
        (103, "Meera", 92),
        (104, "Vikram", 67),
    ]
    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.executemany(
            f"INSERT IGNORE INTO {TABLE_NAME} (roll, name, marks) VALUES (%s, %s, %s)", rows
        )
        conn.commit()
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def list_students():
    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute(f"SELECT roll, name, marks FROM {TABLE_NAME} ORDER BY roll")
        rows = cur.fetchall()
        if not rows:
            print("\n(No records found)")
            return
        print("\n--- Students ---")
        for r in rows:
            print(f"Roll: {r['roll']:<4}  Name: {r['name']:<15}  Marks: {r['marks']}")
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def add_student():
    try:
        roll = int(input("Enter roll: "))
        name = input("Enter name: ").strip()
        marks = int(input("Enter marks: "))
    except ValueError:
        print("Invalid input. Roll and marks must be integers.")
        return

    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.execute(
            f"INSERT INTO {TABLE_NAME} (roll, name, marks) VALUES (%s, %s, %s)",
            (roll, name, marks)
        )
        conn.commit()
        print("Record added.")
    except mysql.connector.Error as e:
        if e.errno == errorcode.ER_DUP_ENTRY:
            print("A record with this roll already exists.")
        else:
            print("Database error:", e)
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def update_marks():
    try:
        roll = int(input("Enter roll to update: "))
        marks = int(input("Enter new marks: "))
    except ValueError:
        print("Invalid input. Roll and marks must be integers.")
        return

    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.execute(
            f"UPDATE {TABLE_NAME} SET marks = %s WHERE roll = %s",
            (marks, roll)
        )
        conn.commit()
        if cur.rowcount == 0:
            print("No record found for that roll.")
        else:
            print("Marks updated.")
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def delete_student():
    try:
        roll = int(input("Enter roll to delete: "))
    except ValueError:
        print("Invalid input. Roll must be an integer.")
        return

    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.execute(f"DELETE FROM {TABLE_NAME} WHERE roll = %s", (roll,))
        conn.commit()
        if cur.rowcount == 0:
            print("No record found for that roll.")
        else:
            print("Record deleted.")
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def search_by_roll():
    try:
        roll = int(input("Enter roll to search: "))
    except ValueError:
        print("Invalid input. Roll must be an integer.")
        return

    conn = cur = None
    try:
        conn = db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute(f"SELECT roll, name, marks FROM {TABLE_NAME} WHERE roll = %s", (roll,))
        r = cur.fetchone()
        if r:
            print(f"Found → Roll: {r['roll']}  Name: {r['name']}  Marks: {r['marks']}")
        else:
            print("No record found.")
    finally:
        if cur: cur.close()
        if conn and conn.is_connected(): conn.close()

def main_menu():
    while True:
        print("\n====== STUDENTS MENU ======")
        print("1. List all students")
        print("2. Add new record")
        print("3. Update marks")
        print("4. Delete a record")
        print("5. Search by roll number")
        print("6. Exit")
        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            list_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            search_by_roll()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    try:
        ensure_database_and_table()
        insert_initial_records()
        print(f"Connected. Using database '{DB_NAME}', table '{TABLE_NAME}'.")
        list_students()
        main_menu()
    except mysql.connector.Error as e:
        print("MySQL error:", e)
    except Exception as e:
        print("Unexpected error:", e)

