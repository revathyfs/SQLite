import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')

# Create a cursor
cursor = conn.cursor()

# Select all students with grade 'A'
cursor.execute("SELECT * FROM Students WHERE grade = 'A'")

# Fetch all matching rows
rows = cursor.fetchall()

# Print all matching rows
for row in rows:
    print(row)

# Close the connection
conn.close()
