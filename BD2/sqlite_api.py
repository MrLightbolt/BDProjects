import sqlite3

DB = "University.db"


def get_student_average(student_id):

    conn = sqlite3.connect(DB)

    query = """
    SELECT s.Name, s.lastName, AVG(sh.mark)
    FROM Students s
    JOIN Students_Homeworks sh ON s.studentID = sh.studentID
    WHERE s.studentID = ?
    """

    result = conn.execute(query, (student_id,)).fetchone()
    conn.close()

    return {
        "Name": result[0],
        "LastName": result[1],
        "Average": round(result[2], 2)
    }


def get_best_student():

    conn = sqlite3.connect(DB)

    query = """
    SELECT s.Name, s.lastName, AVG(sh.mark) avgMark
    FROM Students s
    JOIN Students_Homeworks sh ON s.studentID = sh.studentID
    GROUP BY s.studentID
    ORDER BY avgMark DESC
    LIMIT 1
    """

    result = conn.execute(query).fetchone()
    conn.close()

    return {
        "Name": result[0],
        "LastName": result[1],
        "Average": round(result[2], 2)
    }


def get_professor_load():

    conn = sqlite3.connect(DB)

    query = """
    SELECT p.Name, p.lastName, COUNT(c.courseID)
    FROM Professors p
    LEFT JOIN Courses c ON p.professorID = c.professorID
    GROUP BY p.professorID
    ORDER BY COUNT(c.courseID) DESC
    LIMIT 1
    """

    result = conn.execute(query).fetchone()
    conn.close()

    return {
        "Name": result[0],
        "LastName": result[1],
        "Courses": result[2]
    }


def get_hardest_course():

    conn = sqlite3.connect(DB)

    query = """
    SELECT c.courseName, AVG(sh.mark) avgMark
    FROM Courses c
    JOIN Homeworks_Courses hc ON c.courseID = hc.courseID
    JOIN Students_Homeworks sh ON hc.homeworkID = sh.homeworkID
    GROUP BY c.courseID
    ORDER BY avgMark ASC
    LIMIT 1
    """

    result = conn.execute(query).fetchone()
    conn.close()

    return {
        "Course": result[0],
        "AverageMark": round(result[1], 2)
    }


def get_best_professor():

    conn = sqlite3.connect(DB)

    query = """
    SELECT p.Name, p.lastName, AVG(sh.mark) avgMark
    FROM Professors p
    JOIN Courses c ON p.professorID = c.professorID
    JOIN Homeworks_Courses hc ON c.courseID = hc.courseID
    JOIN Students_Homeworks sh ON hc.homeworkID = sh.homeworkID
    GROUP BY p.professorID
    ORDER BY avgMark DESC
    LIMIT 1
    """

    result = conn.execute(query).fetchone()
    conn.close()

    return {
        "Name": result[0],
        "LastName": result[1],
        "AverageStudentMark": round(result[2], 2)
    }