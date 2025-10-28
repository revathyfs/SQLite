import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')

# Create a cursor
cursor = conn.cursor()

# Select all students, ordered by age in ascending order
cursor.execute("SELECT * FROM Students ORDER BY age ASC")

# Fetch all sorted rows
rows = cursor.fetchall()

# Print the sorted rows
for row in rows:
    print(row)

# Close the connection
conn.close()
