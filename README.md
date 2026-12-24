# Student Management System (JSON Storage)

A menu-driven command-line Python application for managing student records with persistent storage. Unlike in-memory programs, all data is saved to a `students.json` file, so records are still there the next time the program runs.

---

## Features

- Add a student with roll number, name and marks (0-100)
- Prevent duplicate roll numbers
- View all student records
- Search a student by roll number
- Update a student's name and marks
- Delete a student record
- Calculate the total number of students and the average marks
- Data is saved automatically to `students.json` after every change
- Handles a missing or unreadable data file without crashing
- Input validation for empty fields, non-numeric marks and out-of-range marks

---

## Concepts Practiced

- File handling: reading and writing files with `open()` and `with`
- JSON serialization using `json.load()` and `json.dump()`
- Checking file existence with `os.path.exists()`
- Exception handling (`json.JSONDecodeError`, `OSError`, `ValueError`)
- Lists of dictionaries for structured records
- CRUD operations (Create, Read, Update, Delete)
- Functions to organize code, with a `main()` entry point
- Generator expression with `sum()`
- Chained comparison (`0 <= marks <= 100`)
- `while True` menu loop with `break`

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add Student |
| 2 | View Students |
| 3 | Search Student |
| 4 | Update Student |
| 5 | Delete Student |
| 6 | Calculate Average |
| 7 | Exit |

---

## Data Storage

Records are stored in `students.json`, created automatically in the folder where the program is run:

```json
[
    {
        "roll_no": "101",
        "name": "Rahul Sharma",
        "marks": 85.0
    },
    {
        "roll_no": "102",
        "name": "Priya Patel",
        "marks": 92.0
    }
]
```

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python student_management.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

No external libraries are required. `json` and `os` are part of Python's standard library.

---

## Sample Output

**Adding a student**

```
========== STUDENT MANAGEMENT ==========
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Average
7. Exit

Enter your choice: 1

===== ADD STUDENT =====
Enter roll number: 101
Enter student name: Rahul Sharma
Enter marks (0-100): 85
Student added successfully!
```

**Viewing students**

```
===== ALL STUDENTS =====

Roll Number: 101
Name: Rahul Sharma
Marks: 85.0
```

**Calculating the average**

```
===== STUDENT AVERAGE =====
Total students: 2
Average marks: 88.5
```

**Validation messages**

```
This roll number already exists.
Name cannot be empty.
Marks must be between 0 and 100.
Please enter valid numeric marks.
Student not found.
```

---

## Known Limitations

- If `students.json` is corrupted, the program starts with an empty list, and the next save overwrites the file
- Roll numbers are stored as text, and names can be duplicated
- Saving does not handle file write errors

---

## Possible Improvements

- Back up the data file before overwriting it when it cannot be read
- Add grades and pass/fail status
- Sort students by marks or name
- Export records to CSV
- Use a class-based design (OOP)
- Use a database such as SQLite instead of a JSON file
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Storage:** JSON file
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
