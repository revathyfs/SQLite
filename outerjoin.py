import sqlite3

# Connect to students.db (main)
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Attach marks.db as a second database
cursor.execute("ATTACH DATABASE 'marks.db' AS marks")

# Simulate FULL OUTER JOIN using UNION and aliases
cursor.execute('''
    -- Part 1: LEFT JOIN (students with or without marks)
    SELECT s.id, s.name, s.age, m.subject, m.score
    FROM Students AS s
    LEFT JOIN marks.Marks AS m ON s.id = m.student_id

    UNION

    -- Part 2: RIGHT JOIN simulation (marks with no matching student)
    SELECT m.student_id, NULL, NULL, m.subject, m.score
    FROM marks.Marks AS m
    LEFT JOIN Students AS s ON s.id = m.student_id
    WHERE s.id IS NULL
''')

# Fetch and print results
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close connection
conn.close()
