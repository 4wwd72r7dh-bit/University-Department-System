"""Menu-driven program for the University Department System.

Run it from VS Code (or with:  python main.py).
"""

from exceptions import CourseFullError, InvalidGradeError, RecordNotFoundError
from storage import load_data, save_data

MENU = """
===== University Department System =====
 1. List all students
 2. List all courses
 3. Add a student
 4. Add a course
 5. Enrol a student in a course
 6. Drop a student from a course
 7. Record a grade
 8. Show a student's grades
 9. Show a course's students and grades
10. Search students
 0. Save and exit
"""

# The menu options that change the data (the data is saved after them).
CHANGING_OPTIONS = ["3", "4", "5", "6", "7"]


def ask_text(prompt):
    """Ask until the user types some text (not empty)."""
    text = input(prompt).strip()
    while text == "":
        print("Input cannot be empty.")
        text = input(prompt).strip()
    return text


def ask_whole_number(prompt):
    """Ask until the user types a whole number (0, 1, 2, ...)."""
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("Please enter a whole number.")


def ask_number(prompt):
    """Ask until the user types a number (decimals are allowed)."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


def show_students(manager):
    """Print every student."""
    if len(manager.students) == 0:
        print("There are no students yet.")
    for student in manager.students:
        print(student)


def show_courses(manager):
    """Print every course."""
    if len(manager.courses) == 0:
        print("There are no courses yet.")
    for course in manager.courses:
        print(course)


def do_add_student(manager):
    """Ask for the details of a new student and add the student."""
    student_id = ask_text("Student ID (for example S001): ")
    name = ask_text("Full name: ")
    email = ask_text("E-mail address: ")
    student = manager.add_student(student_id, name, email)
    print("Added:", student)


def do_add_course(manager):
    """Ask for the details of a new course and add the course."""
    course_code = ask_text("Course code (for example CS101): ")
    title = ask_text("Title: ")
    credits = ask_whole_number("Credits: ")
    max_students = ask_whole_number("Maximum number of students: ")
    course = manager.add_course(course_code, title, credits, max_students)
    print("Added:", course)


def do_enrol(manager):
    """Enrol a student in a course."""
    student_id = ask_text("Student ID: ")
    course_code = ask_text("Course code: ")
    manager.enroll_student(student_id, course_code)
    print("Enrolment recorded.")


def do_drop(manager):
    """Drop a student from a course."""
    student_id = ask_text("Student ID: ")
    course_code = ask_text("Course code: ")
    manager.drop_student(student_id, course_code)
    print("Student dropped from the course.")


def do_record_grade(manager):
    """Record a score for a student on a course."""
    student_id = ask_text("Student ID: ")
    course_code = ask_text("Course code: ")
    score = ask_number("Score (0-100): ")
    record = manager.add_grade(student_id, course_code, score)
    print("Saved:", record)


def do_student_grades(manager):
    """Print all the grades of one student and the average."""
    student_id = ask_text("Student ID: ")
    student = manager.find_student(student_id)
    print(student)
    found = False
    for record in manager.grades:
        if record.student_id == student.student_id:
            print(f"  {record}")
            found = True
    if not found:
        print("  No grades yet.")
    average = manager.student_average(student.student_id)
    if average is not None:
        print(f"Average score: {average:.1f}")


def do_course_details(manager):
    """Print the students on one course, their grades and the average."""
    course_code = ask_text("Course code: ")
    course = manager.find_course(course_code)
    print(course)
    if len(course.enrolled_students) == 0:
        print("  No students enrolled.")
    for student_id in course.enrolled_students:
        student = manager.find_student(student_id)
        record = manager.find_grade(student_id, course.course_code)
        if record is None:
            result = "no grade yet"
        else:
            result = f"{record.score:.1f} (grade {record.get_letter()})"
        print(f"  {student.student_id}  {student.name}: {result}")
    average = manager.course_average(course.course_code)
    if average is not None:
        print(f"Course average: {average:.1f}")


def do_search(manager):
    """Search students by name or ID."""
    keyword = ask_text("Search for: ")
    results = manager.search_students(keyword)
    if len(results) == 0:
        print("No matching students found.")
    for student in results:
        print(student)


def main():
    """Load the data, then show the menu until the user exits."""
    manager = load_data()
    running = True
    while running:
        print(MENU)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                show_students(manager)
            elif choice == "2":
                show_courses(manager)
            elif choice == "3":
                do_add_student(manager)
            elif choice == "4":
                do_add_course(manager)
            elif choice == "5":
                do_enrol(manager)
            elif choice == "6":
                do_drop(manager)
            elif choice == "7":
                do_record_grade(manager)
            elif choice == "8":
                do_student_grades(manager)
            elif choice == "9":
                do_course_details(manager)
            elif choice == "10":
                do_search(manager)
            elif choice == "0":
                running = False
            else:
                print("Unknown option - please choose a number from 0 to 10.")
        except RecordNotFoundError as error:
            print("Not found:", error)
        except CourseFullError as error:
            print("Course full:", error)
        except InvalidGradeError as error:
            print("Invalid grade:", error)
        except ValueError as error:
            print("Error:", error)
        if choice in CHANGING_OPTIONS:
            save_data(manager)
    save_data(manager)
    print("Data saved. Goodbye!")


if __name__ == "__main__":
    main()