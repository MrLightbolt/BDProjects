import sqlite3
import random
from faker import Faker

fake = Faker()

conn = sqlite3.connect("university.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

NUM_STUDENTS = 200
NUM_PROFESSORS = 20
NUM_DEPARTMENTS = 5
NUM_COURSES = 15
NUM_HOMEWORKS = 40

# Departments
for _ in range(NUM_DEPARTMENTS):
    cursor.execute("""
    INSERT INTO Departments (departmentName, description)
    VALUES (?, ?)
    """, (
        fake.company(),
        fake.text(50)
    ))

# Professors
for _ in range(NUM_PROFESSORS):
    cursor.execute("""
    INSERT INTO Professors
    (Name, lastName, fatherName, birthday, phone, departmentID)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.first_name_male(),
        fake.date_of_birth(minimum_age=30, maximum_age=70),
        fake.phone_number(),
        random.randint(1, NUM_DEPARTMENTS)
    ))

# Assign department bosses
for dep_id in range(1, NUM_DEPARTMENTS+1):
    cursor.execute("""
    UPDATE Departments
    SET dep_bossID = ?
    WHERE departmentID = ?
    """, (
        random.randint(1, NUM_PROFESSORS),
        dep_id
    ))

# Students
for _ in range(NUM_STUDENTS):
    cursor.execute("""
    INSERT INTO Students
    (Name, lastName, fatherName, birthday, phone)
    VALUES (?, ?, ?, ?, ?)
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.first_name_male(),
        fake.date_of_birth(minimum_age=18, maximum_age=30),
        fake.phone_number()
    ))

# Courses
for _ in range(NUM_COURSES):
    cursor.execute("""
    INSERT INTO Courses
    (courseName, courseDescription, courseTime, professorID)
    VALUES (?, ?, ?, ?)
    """, (
        fake.job(),
        fake.text(100),
        random.randint(20, 120),
        random.randint(1, NUM_PROFESSORS)
    ))

# Homeworks
for _ in range(NUM_HOMEWORKS):
    cursor.execute("""
    INSERT INTO Homeworks (homeworkDescription)
    VALUES (?)
    """, (fake.sentence(),))

# Students_Courses
for student_id in range(1, NUM_STUDENTS+1):
    for _ in range(random.randint(1, 3)):
        cursor.execute("""
        INSERT OR IGNORE INTO Students_Courses
        VALUES (?, ?, ?)
        """, (
            student_id,
            random.randint(1, NUM_COURSES),
            fake.date_this_decade()
        ))

# Homeworks_Courses
for hw_id in range(1, NUM_HOMEWORKS+1):
    cursor.execute("""
    INSERT INTO Homeworks_Courses
    VALUES (?, ?)
    """, (
        hw_id,
        random.randint(1, NUM_COURSES)
    ))

# Students_Homeworks
for student_id in range(1, NUM_STUDENTS+1):
    for _ in range(random.randint(1, 5)):
        cursor.execute("""
        INSERT OR IGNORE INTO Students_Homeworks
        VALUES (?, ?, ?)
        """, (
            student_id,
            random.randint(1, NUM_HOMEWORKS),
            random.randint(60, 100)
        ))

conn.commit()
conn.close()

print("Database filled successfully")