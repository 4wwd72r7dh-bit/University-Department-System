"""Custom exceptions for the University Department System."""


class InvalidGradeError(Exception):
    """Raised when a grade (score) is outside the range 0 to 100."""


class CourseFullError(Exception):
    """Raised when a course has reached its maximum number of students."""


class RecordNotFoundError(Exception):
    """Raised when a student ID or a course code does not exist."""
