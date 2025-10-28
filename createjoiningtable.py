import sqlite3

# Connect to a new database file called marks.db
conn = sqlite3.connect('marks.db')
cursor = conn.cursor()


# Create the Marks table
cursor.execute('''
    CREATE TABLE Marks (
        student_id INTEGER,
        subject TEXT,
        score INTEGER
    )
''')

# Insert sample data
marks_data = [
    (1, 'Math', 95),
    (1, 'English', 88),
    (2, 'Math', 80)
]

cursor.executemany("INSERT INTO Marks (student_id, subject, score) VALUES (?, ?, ?)", marks_data)

# Commit and close connection
conn.commit()
conn.close()

print("marks.db created and data inserted into Marks table.")
