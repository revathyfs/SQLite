import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')

# Create a cursor
cursor = conn.cursor()

# Select only the first 3 rows from the table
cursor.execute("SELECT * FROM Students LIMIT 3")

# Fetch the limited rows
rows = cursor.fetchall()

# Print the rows
for row in rows:
    print(row)

# Close the connection
conn.close()
