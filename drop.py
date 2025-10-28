import sqlite3

# Connect to the database
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Drop the Students table
cursor.execute('DROP TABLE Students')

conn.commit()
print("Table 'Students' has been dropped.")

conn.close()
