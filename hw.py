import sqlite3
conn = sqlite3.connect(':memory:')
conn.execute("PRAGMA foreign_keys = ON;")
cursor = conn.cursor()

def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 30)

    for row in rows:
        print(" | ".join(str(value) for value in row))

cursor.execute("""
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)""")
cursor.execute("""
CREATE TABLE registered_courses (
    student_id INT,
    course_id INT,
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)""")
cursor.execute("""
CREATE TABLE grades (
    student_id INT,
    course_id INT,
    grade INT,
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)"""
)

students = [
    (1, 'Alice', 20),
    (2, 'Bob', 22),
    (3, 'Charlie', 21)
]
cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)
registered = [
    (1, 101),
    (1, 102),
    (2, 101),
    (3, 103)
]
cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", registered)
grades = [
    (1, 101, 85),
    (1, 102, 92),
    (2, 101, 78),
    (3, 103, 90)
]
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", grades)
conn.commit()
cursor.execute("""
SELECT student_id, course_id, MAX(grade) 
FROM grades """)
print("\nMax grade:")
print(cursor.fetchall())

cursor.execute("""
SELECT student_id, AVG(grade)
FROM grades
GROUP BY student_id
""")
print("\nAverage grade per student:")
print(cursor.fetchall())
conn.close()
