# Student Grade Manager

A command-line Student Grade Manager built using Python. This project allows users to manage student records, store marks, calculate averages and grades, identify the topper and lowest scorer, and generate a complete student performance report.

## Features

- **Add Student:** Add a student with their name and marks in three subjects.
- **Input Validation:** Accepts alphabetic names with spaces and integer marks between 0 and 100.
- **Duplicate Prevention:** Prevents adding students with duplicate names.
- **Calculate Average:** Calculates the average marks of a selected student.
- **Calculate Grade:** Assigns grades based on the student's average.
- **Find Topper and Lowest:** Identifies the student with the highest and lowest average marks.
- **Student Report:** Displays all student records in a formatted table with marks, total, average, and grade.
- **Case-Insensitive Name Matching:** Matches student names regardless of uppercase or lowercase letters.
- **Interactive Menu:** Provides a simple menu to perform different operations.

## Grading System

| Average Marks | Grade |
|---|---|
| 90 – 100 | A |
| 75 – 89.99 | B |
| 50 – 74.99 | C |
| Below 50 | F |

## Technologies Used

- Python 3
- Data Structures: Lists and Dictionaries
- Functions and Loops
- Conditional Statements and Match-Case
- Exception Handling (try-except)
- Lambda Functions
- Built-in Functions: sum(), len(), max(), min(), enumerate()
- String Methods: strip(), replace(), lower(), isalpha()

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/Harsh-8590/Student_Grade_Manager.git
```

**2. Open the project folder**

```bash
cd Student_Grade_Manager
```

**3. Run the Python file**

```bash
python Student_Grade_Manager.py
```

No external Python libraries are required.

## Sample Project Execution

The following example demonstrates the complete workflow, including adding students, calculating averages and grades, identifying top performers, and generating the final report.

### 1. Main Menu

```text
========= STUDENT GRADE MANAGER =========

1. Add Student
2. Calculate Average
3. Calculate Grade
4. Find Topper and Lowest
5. Print Report
6. Exit

=========================================

Enter choice:
```

### 2. Add Students

Let's add three students with marks in three subjects.

**Adding Harsh**

```text
Enter choice: 1
Enter name: Harsh
Enter 1 Marks: 85
Enter 2 Marks: 90
Enter 3 Marks: 95

Student Added Successfully!
Student Name: Harsh
Student Marks: [85, 90, 95]
```

**Adding Rahul**

```text
Enter choice: 1
Enter name: Rahul
Enter 1 Marks: 70
Enter 2 Marks: 75
Enter 3 Marks: 80

Student Added Successfully!
Student Name: Rahul
Student Marks: [70, 75, 80]
```

**Adding Priya**

```text
Enter choice: 1
Enter name: Priya
Enter 1 Marks: 40
Enter 2 Marks: 45
Enter 3 Marks: 50

Student Added Successfully!
Student Name: Priya
Student Marks: [40, 45, 50]
```

### 3. Calculate Average

Calculate the average marks of Harsh.

```text
Enter choice: 2
Enter Name for Calculating Average: Harsh

Average: 90.0
```

### 4. Calculate Grade

Calculate the grade of Rahul.

```text
Enter choice: 3
Enter Name for Calculating Average: Rahul

Average: 75.0
Grade B
```

### 5. Find Topper and Lowest

The application calculates the average of every student and identifies the highest and lowest performers.

```text
Enter choice: 4

Topper: Harsh 90.0
Lowest: Priya 45.0
```

### 6. Print Student Report

The final report displays all student records in a formatted table.

```text
Enter choice: 5

===========================================================================
                         STUDENT REPORT
===========================================================================

ID   Name        Sub1    Sub2    Sub3    Total    Average   Grade
---------------------------------------------------------------------------
1    Harsh       85      90      95      270      90.00     A
2    Rahul       70      75      80      225      75.00     B
3    Priya       40      45      50      135      45.00     F
===========================================================================

```

### 7. Exit

```text
Enter choice: 6

Visit Again!
```

## Input Validation Examples

The application also handles incorrect inputs.

**Invalid marks**

```text
Enter 1 Marks: abc
Enter Integers!

Enter 1 Marks: 120
Enter marks between 0 and 100!

Enter 1 Marks: 85
```

**Duplicate student**

```text
Enter name: harsh
Student Already Exists!
```

**Student not found**

```text
Enter Name for Calculating Average: Aman
Student Not Found!
```

## Project Structure

```text
Student_Grade_Manager/
│
├── Student_Grade_Manager.py
└── README.md
```
## Note

Student records are stored temporarily in memory using a Python list.
The records are not saved permanently and will be lost when the program exits.
## Learning Outcomes

This project helped me understand and apply the following Python concepts:

- Working with nested data structures using lists and dictionaries.
- Creating and calling functions.
- Using loops to process student records.
- Handling invalid inputs with `try-except`.
- Applying conditional statements for grade calculation.
- Using `lambda` with `max()` and `min()`.
- Formatting output using f-strings.
- Organizing a menu-driven Python application.

## Future Improvements

- Search and view individual student details.
- Update existing student records.
- Delete student records.
- Store student data permanently using file handling or a database.
- Add more subjects dynamically.

---

**Author:** Harsh Kuhikar
