"""Saving and loading the DepartmentManager data in three CSV files.

students.csv - one row for each student
courses.csv  - one row for each course (the IDs of the enrolled students
               are stored together in one column)
grades.csv   - one row for each grade record"""

import csv
import os

from exceptions import CourseFullError, InvalidGradeError, RecordNotFoundError
from models import DepartmentManager

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = "students.csv"
COURSES_FILE = "courses.csv"
GRADES_FILE = "grades.csv"


def write_rows(path, header, rows):
    """Write a header row and then all the data rows to a CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)


def read_rows(path):
    """Return the data rows of a CSV file as a list (header skipped)."""
    try:
        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            all_rows = list(reader)
    except FileNotFoundError:
        print(f"Note: {path} not found - starting with no records.")
        return []
    rows = []
    for row in all_rows[1:]:
        if len(row) > 0:  # ignore blank lines
            rows.append(row)
    return rows


def save_data(manager, folder=BASE_FOLDER):
    """Save the three lists of the manager into three CSV files.

    Returns True if everything was saved, otherwise False.
    """
    student_rows = []
    for student in manager.students:
        student_rows.append([student.student_id, student.name,
                             student.email])

    course_rows = []
    for course in manager.courses:
        enrolled = ";".join(course.enrolled_students)
        course_rows.append([course.course_code, course.title, course.credits,
                            course.max_students, enrolled])

    grade_rows = []
    for record in manager.grades:
        grade_rows.append([record.student_id, record.course_code,
                           record.score])

    try:
        write_rows(os.path.join(folder, STUDENTS_FILE),
                   ["student_id", "name", "email"], student_rows)
        write_rows(os.path.join(folder, COURSES_FILE),
                   ["course_code", "title", "credits", "max_students",
                    "enrolled_students"], course_rows)
        write_rows(os.path.join(folder, GRADES_FILE),
                   ["student_id", "course_code", "score"], grade_rows)
    except OSError as error:
        print("Could not save the data:", error)
        return False
    return True


def load_data(folder=BASE_FOLDER):
    """Read the three CSV files and return a filled DepartmentManager.

    Rows that are damaged or break a rule are skipped with a message.
    The files are read in this order: students, courses (with their
    enrolments), grades - because each one depends on the one before.
    """
    manager = DepartmentManager()

    # 1. students.csv: student_id, name, email
    for row in read_rows(os.path.join(folder, STUDENTS_FILE)):
        try:
            manager.add_student(row[0], row[1], row[2])
        except (IndexError, ValueError):
            print("Skipped a bad row in students.csv:", row)

    # 2. courses.csv: course_code, title, credits, max_students, enrolled
    for row in read_rows(os.path.join(folder, COURSES_FILE)):
        try:
            course = manager.add_course(row[0], row[1], int(row[2]),
                                        int(row[3]))
        except (IndexError, ValueError):
            print("Skipped a bad row in courses.csv:", row)
            continue
        # The fifth column looks like "S001;S002;S003" .
        if len(row) > 4:
            for student_id in row[4].split(";"):
                if student_id.strip() == "":
                    continue
                try:
                    manager.enroll_student(student_id, course.course_code)
                except (RecordNotFoundError, CourseFullError, ValueError):
                    print(f"Skipped enrolment of '{student_id}' "
                          f"in {course.course_code}")

    # 3. grades.csv: student_id, course_code, score
    for row in read_rows(os.path.join(folder, GRADES_FILE)):
        try:
            manager.add_grade(row[0], row[1], float(row[2]))
        except (IndexError, ValueError, RecordNotFoundError,
                InvalidGradeError):
            print("Skipped a bad row in grades.csv:", row)

    return manager