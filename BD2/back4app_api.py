import requests

APP_ID = "PKcGQYUHturKAqgAzf3TcbboikpJlnZCpVe22zKY"
MASTER_KEY = "gllbQsIblMkpRYIi3riu5QvozN7N9098hsjX8lzx"


HEADERS = {
    "X-Parse-Application-Id": APP_ID,
    "X-Parse-Master-Key": MASTER_KEY,
    "Content-Type": "application/json"
}

BASE_URL = "https://parseapi.back4app.com/functions"


def call(function_name, params=None):

    try:

        r = requests.post(
            f"{BASE_URL}/{function_name}",
            headers=HEADERS,
            json=params or {}
        )

        data = r.json()

        if "error" in data:
            print("\nBack4App Error:")
            print(data["error"])
            return None

        return data.get("result")

    except Exception as e:
        print("Connection error:", e)
        return None


def get_student_average(student_id):
    return call("getStudentAverage", {"studentId": student_id})


def get_best_student():
    return call("getBestStudent")


def get_professor_load():
    return call("getProfessorLoad")


def get_hardest_course():
    return call("getHardestCourse")


def get_best_professor():
    return call("getBestProfessor")