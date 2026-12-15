# University Department System

A menu-driven Python console application that helps a university department manage **students**, **courses**, **enrolments**, and **grades**. It enforces department rules (such as course capacity and valid score ranges), calculates averages, and stores all records in CSV files so data persists across sessions.

Built for **B100: Introduction to Computer Programming with Python** to demonstrate OOP (classes and methods), control structures, CSV file handling, custom exception handling, modular architecture, and PEP 8 standards.

---

## Table of Contents

1. [Purpose and Scope](#purpose-and-scope)
2. [Key Features](#key-features)
3. [Requirements and Installation](#requirements-and-installation)
4. [How to Run](#how-to-run)
5. [Menu Options](#menu-options)
6. [Example Usage](#example-usage)
7. [Rules and Validation](#rules-and-validation)
8. [Data Files](#data-files)
9. [Project Files](#project-files)
10. [Classes and Methods](#classes-and-methods)
11. [Error Handling](#error-handling)
12. [Testing and Troubleshooting](#testing-and-troubleshooting)
13. [Future Improvements](#future-improvements)
14. [Author](#author)

---

## Purpose and Scope

Tracking students, courses, and grades on paper or in separate spreadsheets leads to over-enrolled courses, invalid scores, and manual calculation mistakes. This application automates those tasks for department staff through a single text-based interface.

**Scope:** A single-user, command-line Python program using local CSV storage (no graphical interface, user logins, or external database server).

---

## Key Features

- **Student & Course Management:** Register unique students and courses with validation checks, and search students by name or ID.
- **Enrolment Control:** Enrol or drop students while blocking duplicate enrolments, full courses, or dropping already-graded courses.
- **Grading & Averages:** Record scores (`0–100`), automatically assign letter grades (`A–F`) and pass/fail status, and compute student or course averages.
- **Automatic CSV Persistence:** Saves changes immediately to three CSV files and reloads them on startup.
- **Custom Exception Handling:** Catches invalid inputs and rule violations cleanly without crashing.

---

## Requirements and Installation

- **Python 3.8 or newer** (no third-party packages required; uses only Python's built-in `csv` and `os` modules).

```bash
git clone https://github.com
cd University-Department-System
```

Ensure `main.py`, `models.py`, `exceptions.py`, and `storage.py` remain in the same folder.

---

## How to Run

**In VS Code:** Open `main.py` and click the **Run Python File (`▷`)** button in the top-right corner.

**In a Terminal:**
```bash
python3 main.py
```

*(Note: On the very first run without existing CSV files, the program prints a brief notice and creates the CSV files automatically once data is added).*

---

## Menu Options

IDs and course codes are case-insensitive (`gh005` and `GH005` are treated identically). Options **3–7** save automatically after every change.

| Option | Action |
| :--- | :--- |
| **1** | List all students |
| **2** | List all courses |
| **3** | Add a student (ID, name, e-mail) |
| **4** | Add a course (code, title, credits, max students) |
| **5** | Enrol a student in a course |
| **6** | Drop a student from a course (if not yet graded) |
| **7** | Record a grade (`0–100`) |
| **8** | Show a student's grades and average |
| **9** | Show a course's enrolled students, grades, and average |
| **10** | Search students by name or ID |
| **0** | Save and exit |

---

## Example Usage

### Normal Execution
```text
Choose an option: 3
Student ID (for example S001): GH005
Full name: Babu Abhinav
E-mail address: BabuAbinav07@gmail.com
Added: GH005  Babu Abhinav <BabuAbinav07@gmail.com>

Choose an option: 5
Student ID: GH004
Course code: B103
Enrolment recorded.

Choose an option: 7
Student ID: GH004
Course code: B103
Score (0-100): 50
Saved: GH004 - B103: 50.0 (grade C, Pass)

Choose an option: 0
Data saved. Goodbye!
```

### Error Handling Examples
```text
Choose an option: 7
Student ID: GH003
Course code: B103
Score (0-100): 78
Error: Tom Cruise is not enrolled in B103.

Choose an option: 7
Student ID: GH004
Course code: B103
Score (0-100): 150
Invalid grade: A score must be between 0 and 100.

Choose an option: 8
Student ID: S999
Not found: No student with ID S999.
```

---

## Rules and Validation

| Item | Validation Rule |
| :--- | :--- |
| **IDs & Course Codes** | Cannot be empty; must be unique; stored in uppercase |
| **Name** | Cannot be empty |
| **E-mail** | Must contain `@` (not as the first character) followed later by `.` |
| **Credits & Max Students** | Whole numbers, at least `1` (default max students is `30`) |
| **Enrolment** | Once per course; blocked if the course is full |
| **Dropping** | Blocked once a student has a recorded grade in that course |
| **Grade** | Student must be enrolled; score must be between `0` and `100` |

A score of **50 or more** (`PASS_MARK = 50` in `models.py`) is a **Pass** (`A`: 70+, `B`: 60–69.9, `C`: 50–59.9, `D`: 40–49.9, `F`: below 40).

---

## Data Files

Three CSV files are created and updated automatically in the project folder:

- **`students.csv`**: `student_id, name, email`
- **`courses.csv`**: `course_code, title, credits, max_students, enrolled_students` (enrolled IDs separated by `;`, e.g., `GH004;GH005`)
- **`grades.csv`**: `student_id, course_code, score`

Files load in dependency order (**students \(\rightarrow\) courses \(\rightarrow\) grades**), skipping any corrupted rows with a warning. Close CSV files in Excel before running the program so writes are not blocked.

---

## Project Files

```text
University-Department-System/
├── main.py          # Interactive menu loop, input helpers, and exception catching
├── models.py        # Core classes (Student, Course, GradeRecord, DepartmentManager)
├── exceptions.py    # Custom exceptions (InvalidGradeError, CourseFullError, RecordNotFoundError)
├── storage.py       # CSV reading and writing functions (save_data, load_data)
├── students.csv     # Saved student records
├── courses.csv      # Saved course records and enrolments
├── grades.csv       # Saved grade records
└── README.md        # Project documentation
```

---

## Classes and Methods

| Class | Attributes | Methods |
| :--- | :--- | :--- |
| **`Student`** | `student_id`, `name`, `email` | `__init__`, `is_valid_email`, `set_email`, `update_name`, `to_list`, `__str__` |
| **`Course`** | `course_code`, `title`, `credits`, `max_students`, `enrolled_students` | `__init__`, `is_full`, `seats_left`, `enroll_student`, `drop_student`, `to_list`, `__str__` |
| **`GradeRecord`** | `student_id`, `course_code`, `score` | `__init__`, `set_score`, `is_passing`, `get_letter`, `to_list`, `__str__` |
| **`DepartmentManager`** | `students`, `courses`, `grades` | `__init__`, `add_student`, `add_course`, `find_student`, `find_course`, `find_grade`, `search_students`, `enroll_student`, `drop_student`, `add_grade`, `student_average`, `course_average` |

`main.py` handles user interaction, `DepartmentManager` enforces all business rules, and `storage.py` manages CSV persistence.

---

## Error Handling

| Situation | Program Response |
| :--- | :--- |
| Score outside `0–100` | Raises `InvalidGradeError` and prints `Invalid grade: ...` |
| Enrolling in a full course | Raises `CourseFullError` and prints `Course full: ...` |
| Unknown student ID or course code | Raises `RecordNotFoundError` and prints `Not found: ...` |
| Duplicate ID, invalid e-mail, or rule break | Raises `ValueError` and prints `Error: ...` |
| Non-numeric input for numbers | Re-prompts the user cleanly |
| Missing or corrupted CSV file/row | Starts empty or skips the bad row with a warning |
| File locked (e.g., open in Excel) | Catches `OSError` and prints `Could not save the data` |

---

## Testing and Troubleshooting

**Testing:** Verified every menu option with valid and invalid inputs (bad e-mails, duplicate IDs, full courses, out-of-range scores, and unknown IDs), confirmed CSV persistence across restarts, and tested corrupted CSV row recovery.

**Troubleshooting:**
- **`python` not found:** Use `python3 main.py` (macOS/Linux) or `py main.py` (Windows).
- **`ModuleNotFoundError`:** Ensure all four `.py` files are in the same folder with exact filenames.
- **`Could not save the data`:** Close any open `.csv` files in Excel before running the program.

---

## Future Improvements

- Migrate storage from CSV files to an **SQLite** database.
- Add a **GUI** (Tkinter) or web interface.
- Add a `Lecturer` class with course-load limits and credit-weighted GPA calculations.
- Add automated unit tests using `unittest` and PDF transcript export.

---

## Author

- **Name:** [Mustafa Nasiri]
- **Student ID:** [GH1025848]
- **Module:** B100 – Introduction to Computer Programming with Python
