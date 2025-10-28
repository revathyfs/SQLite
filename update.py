import sqlite3

# Connect to database
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Update age
cursor.execute('''
    UPDATE Students
    SET age = 21
    WHERE id = 2
''')

# Commit changes
conn.commit()
print("Student age updated.")

conn.close()
