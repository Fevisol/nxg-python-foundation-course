# Project 04: NXG Course Management & Student Score Analyzer

## Student Information

- **Student Name:** Feven Solomon
- **Institution:** NXG Tech Academy
- **Course:** Python Foundation
- **Project Number:** 04
- **GitHub:** [Feven Solomon]

---

## 1. Project Description

The NXG Course Management & Student Score Analyzer is a Python-based command-line application designed to manage available courses and analyze student examination scores.

The application demonstrates the practical use of Python lists, list manipulation methods, indexing, built-in functions, and basic mathematical calculations.

This project simulates a simple educational management system that can be used to organize courses and evaluate student performance.

---

## 2. Project Objectives

The main objectives of this project are to:

- Understand how to create and manage Python lists.
- Access individual list elements using indexing.
- Add and remove elements from a list.
- Sort list elements alphabetically.
- Calculate the highest and lowest student scores.
- Calculate total and average examination scores.
- Display structured and professional application reports.
- Practice software documentation and version control.

---

## 3. Application Features

### Part A: Course Management

The course management system performs the following operations:

1. Creates a list of five available courses.
2. Displays the third course using list indexing.
3. Adds Artificial Intelligence as a sixth course.
4. Removes the first course from the list.
5. Sorts the remaining courses alphabetically.
6. Displays the updated course list.
7. Displays the total number of available courses.

### Part B: Student Score Analyzer

The student score analyzer performs the following operations:

1. Creates a list of five student examination scores.
2. Calculates the highest score.
3. Calculates the lowest score.
4. Calculates the total score.
5. Calculates the average score.
6. Displays a structured student performance report.

---

## 4. Technologies Used

| Technology | Purpose |
| --- | --- |
| Python 3 | Application development |
| Visual Studio Code | Code development and execution |
| Git | Version control |
| GitHub | Source code hosting |
| Markdown | Project documentation |

---

## 5. Python Concepts Applied

| Python Concept | Technique | Purpose |
| --- | --- | --- |
| Lists | `[]` | Store multiple values |
| Indexing | `[2]` | Access the third element |
| List append | `.append()` | Add a new course |
| List pop | `.pop(0)` | Remove the first course |
| List sorting | `.sort()` | Arrange courses alphabetically |
| Maximum value | `max()` | Find the highest score |
| Minimum value | `min()` | Find the lowest score |
| Summation | `sum()` | Calculate total scores |
| List length | `len()` | Count list elements |
| Arithmetic operators | `/` | Calculate the average |
| Rounding | `round()` | Control decimal precision |
| Output | `print()` | Display application results |

---

## 6. Project Structure

```text
course-management-score-analyzer/
├── course_analyzer.py
├── README.md
└── screenshots/
```

| File or Folder | Description |
| --- | --- |
| `course_analyzer.py` | Main Python application |
| `README.md` | Project documentation |
| `screenshots/` | Application execution screenshots |

---

## 7. Application Workflow

### Course Management Workflow

1. Initialize the course list.
2. Access the third course.
3. Add a new course.
4. Remove the first course.
5. Sort the updated course list.
6. Display the final results.

### Student Score Analysis Workflow

1. Initialize the student score list.
2. Identify the highest score.
3. Identify the lowest score.
4. Calculate the total score.
5. Calculate the average score.
6. Generate the final score report.

---

## 8. Input Data

### Original Course List

| Course Number | Course Name |
| --- | --- |
| 1 | Python Programming |
| 2 | Web Development |
| 3 | Database Management |
| 4 | Cybersecurity |
| 5 | Data Analysis |

### Student Examination Scores

| Student | Score |
| --- | --- |
| Student 01 | 85 |
| Student 02 | 92 |
| Student 03 | 78 |
| Student 04 | 88 |
| Student 05 | 95 |

All data used in this application is for educational purposes.

---

## 9. Expected Results

### Course Management Results

| Operation | Expected Result |
| --- | --- |
| Third Course | Database Management |
| Added Course | Artificial Intelligence |
| Removed Course | Python Programming |
| Total Available Courses | 5 |

### Updated Course List

1. Artificial Intelligence
2. Cybersecurity
3. Data Analysis
4. Database Management
5. Web Development

### Student Score Analysis Results

| Performance Indicator | Expected Result |
| --- | --- |
| Number of Students | 5 |
| Highest Score | 95 |
| Lowest Score | 78 |
| Total Score | 438 |
| Average Score | 87.6 |

### Average Score Calculation

The average score is calculated using the following formula:

```text
Average Score = Total Score / Number of Students

Average Score = 438 / 5

Average Score = 87.6
```

---

## 10. How to Run the Application

### Prerequisites

- Python 3 installed
- Visual Studio Code installed

No external Python libraries are required.

### Execution Instructions

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Navigate to the project directory.
4. Execute the following command:

```bash
python course_analyzer.py
```

5. Review the course management and student score analysis reports displayed in the terminal.

---

## 11. Test Cases

| Test ID | Test Description | Expected Result | Status |
| --- | --- | --- | --- |
| TC-01 | Access the third course | Database Management | Pending |
| TC-02 | Add a sixth course | Artificial Intelligence added | Pending |
| TC-03 | Remove the first course | Python Programming removed | Pending |
| TC-04 | Sort courses | Alphabetical order | Pending |
| TC-05 | Count available courses | 5 | Pending |
| TC-06 | Calculate highest score | 95 | Pending |
| TC-07 | Calculate lowest score | 78 | Pending |
| TC-08 | Calculate total score | 438 | Pending |
| TC-09 | Calculate average score | 87.6 | Pending |

Test results will be updated after application execution and verification.

---

## 12. Application Screenshots

Application execution screenshots will be stored in the `screenshots/` directory.

After capturing the application output, add the screenshot using the following Markdown syntax:

```markdown
![Application Output](screenshots/application-output.png)
```

---

## 13. Learning Outcomes

Through this project, I aim to develop practical skills in:

- Python list creation and manipulation.
- Accessing data using list indexing.
- Adding, removing, and sorting list elements.
- Using Python built-in functions.
- Performing mathematical calculations.
- Generating structured application reports.
- Testing and verifying application results.
- Writing professional software documentation.
- Managing source code using Git and GitHub.

---

## 14. Future Improvements

Potential improvements to this application include:

- Allowing users to enter courses dynamically.
- Allowing users to enter student examination scores.
- Adding input validation.
- Associating student names with examination scores.
- Adding student grade classification.
- Saving course and student information to files.
- Implementing automated unit tests.
- Developing an interactive menu-driven interface.

---

## 15. Conclusion

The NXG Course Management & Student Score Analyzer demonstrates how Python lists and built-in functions can be used to solve practical educational management problems.

This project establishes a foundation for developing more advanced Python applications involving data management, mathematical calculations, and student performance analysis.

---

**Developed as part of the NXG Tech Academy Python Foundation Course.**
