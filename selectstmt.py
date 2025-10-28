import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')

# Create a cursor
cursor = conn.cursor()

# Select all rows from the Students table
cursor.execute("SELECT * FROM Students")

# Fetch all results
rows = cursor.fetchall()

# Print the results
for row in rows:
    print(row)

# Close the connection
conn.close()
