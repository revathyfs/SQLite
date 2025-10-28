import sqlite3

# Connect to database (where both Students and Marks tables exist)
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

cursor.execute("ATTACH DATABASE 'marks.db' AS marksdb")
# LEFT JOIN: All students + their marks if any
cursor.execute('''
    SELECT Students.id, Students.name, Students.age, Marks.subject, Marks.score
    FROM Students
    LEFT JOIN Marks ON Students.id = Marks.student_id
''')

# Fetch and print results
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()
