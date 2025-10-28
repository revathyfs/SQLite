import sqlite3

# ------------------ Database Setup ------------------
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Always recreate the table with correct columns
cursor.execute('DROP TABLE IF EXISTS students')
cursor.execute('''
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
''')
conn.commit()


# ------------------ CRUD Functions ------------------
def add_student(name, age, course):
    cursor.execute(
        'INSERT INTO students (name, age, course) VALUES (?, ?, ?)',
        (name, age, course)
    )
    conn.commit()
    print(f"Student '{name}' added successfully!")


def view_students():
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    print("\n Student Records:")
    if not rows:
        print("No records found.")
    for row in rows:
        print(row)


def search_student(student_id):
    cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
    result = cursor.fetchone()
    if result:
        print("Student found:", result)
    else:
        print("Student not found.")


def update_student(student_id, name, age, course):
    cursor.execute(
        'UPDATE students SET name=?, age=?, course=? WHERE id=?',
        (name, age, course, student_id)
    )
    conn.commit()
    print("Student record updated successfully.")


def delete_student(student_id):
    cursor.execute('DELETE FROM students WHERE id=?', (student_id,))
    conn.commit()
    print("Student deleted successfully.")


# ------------------ Menu System ------------------
while True:
    print("\n===== Student Database Menu =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        add_student(name, age, course)

    elif choice == '2':
        view_students()

    elif choice == '3':
        sid = int(input("Enter student ID to search: "))
        search_student(sid)

    elif choice == '4':
        sid = int(input("Enter student ID to update: "))
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        update_student(sid, name, age, course)

    elif choice == '5':
        sid = int(input("Enter student ID to delete: "))
        delete_student(sid)

    elif choice == '6':
        print("Exiting program.")
        break

    else:
        print("Invalid choice! Try again.")

# ------------------ Close Connection ------------------
conn.close()
