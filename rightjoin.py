import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

cursor.execute("ATTACH DATABASE 'marks.db' AS marksdb")

# Simulated RIGHT JOIN: all Marks (even if no matching student)
cursor.execute('''
    SELECT Marks.student_id, Students.name, Students.age, Marks.subject, Marks.score
    FROM Marks
    LEFT JOIN Students ON Students.id = Marks.student_id
''')

# Fetch and print
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()
