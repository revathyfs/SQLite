import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')

# Create a cursor
cursor = conn.cursor()

# Insert data (manually specify id)  for insert single values

# cursor.execute("INSERT INTO Students (id, name, age, grade) VALUES (1, 'Alice', 20, 'A')")
# cursor.execute("INSERT INTO Students (id, name, age, grade) VALUES (2, 'Bob', 19, 'B')")
# cursor.execute("INSERT INTO Students (id, name, age, grade) VALUES (3, 'Charlie', 21, 'A+')")


# for multiple value insertion create array and executemany()
multival=[
    (4,'Subi',25,'A+'),
    (5,'Revathy',22,'A+')
]

cursor.executemany("INSERT INTO Students (id, name, age, grade) VALUES (?,?,?,?)",multival)
# Commit and close
conn.commit()
conn.close()

print("Data inserted successfully.")
