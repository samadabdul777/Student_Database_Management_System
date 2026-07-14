import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    branch TEXT
)
""")
conn.commit()


# ---------------- FUNCTIONS ---------------- #

def add_student():
    try:
        id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        branch = input("Enter Branch: ")

        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?)",
            (id, name, age, branch)
        )

        conn.commit()
        print("\n✅ Student Added Successfully!\n")

    except sqlite3.IntegrityError:
        print("\n❌ ID already exists!\n")

    except ValueError:
        print("\n❌ Invalid Input!\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if len(students) == 0:
        print("\nNo Students Found.\n")
        return

    print("\n------ STUDENT LIST ------")
    for student in students:
        print(student)
    print()


def search_student():
    id = int(input("Enter Student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found:")
        print(student)
    else:
        print("\nStudent Not Found!")


def update_student():
    id = int(input("Enter Student ID: "))
    branch = input("Enter New Branch: ")

    cursor.execute(
        "UPDATE students SET branch=? WHERE id=?",
        (branch, id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print("\nStudent Not Found!")
    else:
        print("\nStudent Updated Successfully!")


def delete_student():
    id = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print("\nStudent Not Found!")
    else:
        print("\nStudent Deleted Successfully!")


# ---------- BONUS FEATURES ---------- #

def search_by_name():
    name = input("Enter Student Name: ")

    cursor.execute(
        "SELECT * FROM students WHERE name=?",
        (name,)
    )

    students = cursor.fetchall()

    if students:
        print()
        for student in students:
            print(student)
    else:
        print("\nStudent Not Found!")


def total_students():
    cursor.execute("SELECT COUNT(*) FROM students")

    total = cursor.fetchone()[0]

    print(f"\nTotal Students = {total}")


def sort_by_age():
    cursor.execute("SELECT * FROM students ORDER BY age")

    students = cursor.fetchall()

    print("\nStudents Sorted By Age:\n")

    for student in students:
        print(student)


def view_branch():
    branch = input("Enter Branch: ")

    cursor.execute(
        "SELECT * FROM students WHERE branch=?",
        (branch,)
    )

    students = cursor.fetchall()

    if students:
        print()
        for student in students:
            print(student)
    else:
        print("\nNo Students Found.")


# ---------------- MENU ---------------- #

while True:

    print("\n========== STUDENT DATABASE ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student (ID)")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Search By Name")
    print("7. Total Students")
    print("8. Sort By Age")
    print("9. View By Branch")
    print("10. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        search_by_name()

    elif choice == "7":
        total_students()

    elif choice == "8":
        sort_by_age()

    elif choice == "9":
        view_branch()

    elif choice == "10":
        conn.close()
        print("\nThank You! Database Closed.")
        break

    else:
        print("\nInvalid Choice!")