"""Classes for the University Department System.

Student, Course and GradeRecord hold the data.
DepartmentManager keeps the lists of everything and does the searching,
adding and calculating.
"""

from exceptions import CourseFullError, InvalidGradeError, RecordNotFoundError

PASS_MARK = 50  # Passing Marks is atleast 50 :)


class Student:
    """A student with an ID, a name and an e-mail address."""

    def __init__(self, student_id, name, email):
        """Create a student (the name and the e-mail are checked)."""
        self.student_id = student_id
        self.name = ""
        self.email = ""
        self.update_name(name)
        self.set_email(email)

    def is_valid_email(self, email):
        """Return True if the e-mail has an '@' followed by a '.'."""
        at_position = email.find("@")
        return at_position > 0 and "." in email[at_position:]

    def set_email(self, email):
        """Change the e-mail address (it must be valid)."""
        email = email.strip()
        if not self.is_valid_email(email):
            raise ValueError("Please enter a valid e-mail address.")
        self.email = email

    def update_name(self, name):
        """Change the name (it should not be empty)."""
        name = name.strip()
        if name == "":
            raise ValueError("The name cannot be empty.")
        self.name = name

    def to_list(self):
        """Return the student's data as a list."""
        return [self.student_id, self.name, self.email]

    def __str__(self):
        """Return the student as text."""
        return f"{self.student_id}  {self.name} <{self.email}>"


class Course:
    """A course with a limited number of places."""

    def __init__(self, course_code, title, credits, max_students=30):
        """Create a course with no students."""
        if credits < 1:
            raise ValueError("Credits must be at least 1.")
        if max_students < 1:
            raise ValueError("A course needs at least 1 place.")
        self.course_code = course_code
        self.title = title
        self.credits = credits
        self.max_students = max_students
        self.enrolled_students = []  # the list of student IDs

    def is_full(self):
        """Return True if there are no free places."""
        return len(self.enrolled_students) >= self.max_students

    def seats_left(self):
        """Return the number of free places."""
        return self.max_students - len(self.enrolled_students)
    def enroll_student(self, student_id):
        """Add a student ID to the course."""
        if student_id in self.enrolled_students:
            raise ValueError(f"{student_id} is already enrolled.")
        if self.is_full():
            raise CourseFullError(
                f"{self.course_code} is full ({self.max_students} students).")
        self.enrolled_students.append(student_id)

    def drop_student(self, student_id):
        """Remove the student ID from the course."""
        if student_id not in self.enrolled_students:
            raise ValueError(f"{student_id} is not enrolled.")
        self.enrolled_students.remove(student_id)

    def to_list(self):
        """Return the course's data as a list."""
        return [self.course_code, self.title, self.credits,
                self.max_students]

    def __str__(self):
        """Return the course as text."""
        return (f"{self.course_code}  {self.title} ({self.credits} credits)"
                f" - {len(self.enrolled_students)}/{self.max_students} "
                f"enrolled")


class GradeRecord:
    """Links one student and one course to a numeric score."""

    def __init__(self, student_id, course_code, score):
        """Create a grade record ."""
        self.student_id = student_id
        self.course_code = course_code
        self.score = 0
        self.set_score(score)

    def set_score(self, score):
        """Change the score (it must be from 0 to 100)."""
        if not 0 <= score <= 100:
            raise InvalidGradeError("A score must be between 0 and 100.")
        self.score = score

    def is_passing(self):
        """Return True if the score is a pass."""
        return self.score >= PASS_MARK

    def get_letter(self):
        """Return the letter grade for the score."""
        if self.score >= 70:
            return "A"
        elif self.score >= 60:
            return "B"
        elif self.score >= PASS_MARK:
            return "C"
        else:
            return "F"

    def to_list(self):
        """Return the record's data as a list (useful for CSV files)."""
        return [self.student_id, self.course_code, self.score]

    def __str__(self):
        """Return the grade record as text."""
        if self.is_passing():
            result = "Pass"
        else:
            result = "Fail"
        return (f"{self.student_id} - {self.course_code}: "
                f"{self.score:.1f} (grade {self.get_letter()}, {result})")


class DepartmentManager:
    """Holds all students, courses and grades and works with them."""

    def __init__(self):
        """Create a manager with empty lists."""
        self.students = []
        self.courses = []
        self.grades = [] 
    def add_student(self, student_id, name, email):
        """Create a student, store the student and return it."""
        student_id = student_id.strip().upper()
        if student_id == "":
            raise ValueError("The student ID cannot be empty.")
        for student in self.students:
            if student.student_id == student_id:
                raise ValueError(f"Student ID {student_id} already exists.")
        student = Student(student_id, name, email)
        self.students.append(student)
        return student

    def add_course(self, course_code, title, credits, max_students=30):
        """Create a course, store the course and return it."""
        course_code = course_code.strip().upper()
        if course_code == "":
            raise ValueError("The course code cannot be empty.")
        for course in self.courses:
            if course.course_code == course_code:
                raise ValueError(f"Course {course_code} already exists.")
        course = Course(course_code, title, credits, max_students)
        self.courses.append(course)
        return course

    def find_student(self, student_id):
        """Return the student with this ID or raise RecordNotFoundError."""
        student_id = student_id.strip().upper()
        for student in self.students:
            if student.student_id == student_id:
                return student
        raise RecordNotFoundError(f"No student with ID {student_id}.")

    def find_course(self, course_code):
        """Return the course with this code or raise RecordNotFoundError."""
        course_code = course_code.strip().upper()
        for course in self.courses:
            if course.course_code == course_code:
                return course
        raise RecordNotFoundError(f"No course with code {course_code}.")

    def find_grade(self, student_id, course_code):
        """Return the GradeRecord for a student and course, or None."""
        for record in self.grades:
            if (record.student_id == student_id
                    and record.course_code == course_code):
                return record
        return None

    def search_students(self, keyword):
        """Return a list of students whose ID or name contains the keyword."""
        keyword = keyword.strip().lower()
        results = []
        for student in self.students:
            if (keyword in student.name.lower()
                    or keyword in student.student_id.lower()):
                results.append(student)
        return results

    def enroll_student(self, student_id, course_code):
        """Enrol a student in a course."""
        student = self.find_student(student_id)
        course = self.find_course(course_code)
        course.enroll_student(student.student_id)

    def drop_student(self, student_id, course_code):
        """Remove a student from a course that has no grade yet."""
        student = self.find_student(student_id)
        course = self.find_course(course_code)
        if self.find_grade(student.student_id, course.course_code):
            raise ValueError(
                f"{student.name} already has a grade for "
                f"{course.course_code}.")
        course.drop_student(student.student_id)
    def add_grade(self, student_id, course_code, score):
        """Save a score for an enrolled student and return the record."""
        student = self.find_student(student_id)
        course = self.find_course(course_code)
        if student.student_id not in course.enrolled_students:
            raise ValueError(
                f"{student.name} is not enrolled in {course.course_code}.")
        record = self.find_grade(student.student_id, course.course_code)
        if record is None:
            record = GradeRecord(student.student_id, course.course_code,
                                 score)
            self.grades.append(record)
        else:
            record.set_score(score)
        return record

    def student_average(self, student_id):
        """Return a student's average score, or None if there are none."""
        student = self.find_student(student_id)
        total = 0
        count = 0
        for record in self.grades:
            if record.student_id == student.student_id:
                total = total + record.score
                count = count + 1
        if count == 0:
            return None
        return total / count

    def course_average(self, course_code):
        """Return a course's average score, or None if there are none."""
        course = self.find_course(course_code)
        total = 0
        count = 0
        for record in self.grades:
            if record.course_code == course.course_code:
                total = total + record.score
                count = count + 1
        if count == 0:
            return None
        return total / count