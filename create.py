import sqlite3

# Connect to (or create) the database
conn = sqlite3.connect('students.db')

# Create a cursor
cur = conn.cursor()

# Create a new table
cur.execute('''
    CREATE TABLE Students (
        id INTEGER,
        name TEXT,
        age INTEGER,
        grade TEXT
    )
''')

# Commit and close
conn.commit()
conn.close()

print("Table created successfully.")
