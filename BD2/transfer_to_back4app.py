import sqlite3
import requests

# Back4App keys
APP_ID = "PKcGQYUHturKAqgAzf3TcbboikpJlnZCpVe22zKY"
REST_KEY = "GaOTn6qDDOAm4WmPMghxj8VqONKGac8toMKX25IO"
BASE_URL = "https://parseapi.back4app.com/classes"

headers = {
    "X-Parse-Application-Id": APP_ID,
    "X-Parse-REST-API-Key": REST_KEY,
    "Content-Type": "application/json"
}

# connect SQLite
conn = sqlite3.connect("University.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# ID mappings
students_map = {}
departments_map = {}
professors_map = {}
courses_map = {}
homeworks_map = {}

def create(class_name, data):
    r = requests.post(
        f"{BASE_URL}/{class_name}",
        json=data,
        headers=headers
    )
    if r.status_code != 201:
        print("Error:", r.text)
    data = r.json()

    if "objectId" not in data:
        print("FULL ERROR:", data)
        return None

    return data["objectId"]

# 1. Departments
print("Uploading Departments...")
cursor.execute("SELECT * FROM Departments")
for row in cursor.fetchall():
    objectId = create("Departments", {
        "departmentName": row["departmentName"],
        "description": row["description"]
    })
    departments_map[row["departmentID"]] = objectId

# 2. Students
print("Uploading Students...")
cursor.execute("SELECT * FROM Students")
for row in cursor.fetchall():
    objectId = create("Students", {
        "Name": row["Name"],
        "lastName": row["lastName"],
        "fatherName": row["fatherName"],
        "phone": row["phone"]
    })
    students_map[row["studentID"]] = objectId

# 3. Professors
print("Uploading Professors...")
cursor.execute("SELECT * FROM Professors")
for row in cursor.fetchall():

    dept_pointer = None
    if row["departmentID"]:
        dept_pointer = {
            "__type": "Pointer",
            "className": "Departments",
            "objectId": departments_map[row["departmentID"]]
        }

    objectId = create("Professors", {
        "Name": row["Name"],
        "lastName": row["lastName"],
        "fatherName": row["fatherName"],
        "phone": row["phone"],
        "department": dept_pointer
    })

    professors_map[row["professorID"]] = objectId

# 4. Courses
print("Uploading Courses...")
cursor.execute("SELECT * FROM Courses")
for row in cursor.fetchall():

    prof_pointer = {
        "__type": "Pointer",
        "className": "Professors",
        "objectId": professors_map[row["professorID"]]
    }

    objectId = create("Courses", {
        "courseName": row["courseName"],
        "courseDescription": row["courseDescription"],
        "courseTime": row["courseTime"],
        "professor": prof_pointer
    })

    courses_map[row["courseID"]] = objectId

# 5. Homeworks
print("Uploading Homeworks...")
cursor.execute("SELECT * FROM Homeworks")
for row in cursor.fetchall():

    objectId = create("Homeworks", {
        "homeworkDescription": row["homeworkDescription"]
    })

    homeworks_map[row["homeworkID"]] = objectId

# 6. Students_Courses
print("Uploading Students_Courses...")
cursor.execute("SELECT * FROM Students_Courses")
for row in cursor.fetchall():

    create("Students_Courses", {
        "student": {
            "__type": "Pointer",
            "className": "Students",
            "objectId": students_map[row["studentID"]]
        },
        "course": {
            "__type": "Pointer",
            "className": "Courses",
            "objectId": courses_map[row["courseID"]]
        },
        "enrollmentDate": {
            "__type": "Date",
            "iso": "2024-01-01T00:00:00.000Z"
        }
    })

# 7. Students_Homeworks
print("Uploading Students_Homeworks...")
cursor.execute("SELECT * FROM Students_Homeworks")
for row in cursor.fetchall():

    create("Students_Homeworks", {
        "student": {
            "__type": "Pointer",
            "className": "Students",
            "objectId": students_map[row["studentID"]]
        },
        "homework": {
            "__type": "Pointer",
            "className": "Homeworks",
            "objectId": homeworks_map[row["homeworkID"]]
        },
        "mark": row["mark"]
    })

# 8. Homeworks_Courses
print("Uploading Homeworks_Courses...")
cursor.execute("SELECT * FROM Homeworks_Courses")
for row in cursor.fetchall():

    create("Homeworks_Courses", {
        "homework": {
            "__type": "Pointer",
            "className": "Homeworks",
            "objectId": homeworks_map[row["homeworkID"]]
        },
        "course": {
            "__type": "Pointer",
            "className": "Courses",
            "objectId": courses_map[row["courseID"]]
        }
    })

print("TRANSFER COMPLETE")