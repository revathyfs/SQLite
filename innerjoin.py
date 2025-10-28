import sqlite3

# Connect to students.db
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Attach marks.db as a second database
cursor.execute("ATTACH DATABASE 'marks.db' AS marksdb")

# Join tables from both databases
cursor.execute('''
    SELECT Students.id, Students.name, Students.age, marksdb.Marks.subject, marksdb.Marks.score
    FROM Students
    INNER JOIN marksdb.Marks ON Students.id = marksdb.Marks.student_id
''')

# Fetch and print results
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close connection
conn.close()
