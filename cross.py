import sqlite3

# Connect to students.db
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Attach marks.db
cursor.execute("ATTACH DATABASE 'marks.db' AS marks")

# CROSS JOIN query
cursor.execute('''
    SELECT s.id, s.name, s.age, m.subject, m.score
    FROM Students s
    CROSS JOIN marks.Marks m
''')

# Fetch and print all combinations
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()
