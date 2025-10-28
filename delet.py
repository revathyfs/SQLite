import sqlite3

# Connect to database
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Delete a student with id = 3
cursor.execute('DELETE FROM Students WHERE id = 3')

# Commit changes
conn.commit()

# Confirm deletion
print("Student with id=3 deleted.")

# Close connection
conn.close()
