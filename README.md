# 🎓 Student Grade Management System
**First Year CS Project — Python**

---

## 📌 Project Overview

A console-based application that allows you to manage students and their academic grades.  

---

## 📁 Project Structure

```
student_grade_system/
│
├── main.py           # Entry point — main loop & menu navigation
├── student.py        # Student class (attributes + methods)
├── grade_manager.py  # GradeManager class (collection + statistics)
├── display.py        # UI helpers: banner and menu
└── README.md         # This file
```

---

## ▶️ How to Run

```bash
python main.py
```
> Requires Python 3.10 or higher.

---

## ✨ Features

| Feature | Description |
|---|---|
| Add Student | Register a student with a unique ID and name |
| Add Grades | Assign grades (0–20) per subject |
| Report Card | View detailed grades + average + mention |
| All Students | See a table of all students and their averages |
| Statistics | Class average, highest/lowest, pass/fail count |
| Leaderboard | Top 5 students ranked by average |
| Search | Find students by name keyword |

---

## 📊 Grading Scale (0–20, Tunisian System)

| Average | Mention |
|---|---|
| 16 – 20 | Excellent |
| 14 – 15.99 | Very Good |
| 12 – 13.99 | Good |
| 10 – 11.99 | Satisfactory |
| 0 – 9.99 | Failing |

---

## 🧠 Concepts Covered
- **Data structures**: lists, dictionaries
- **Functions**: modular design, single responsibility
- **Control flow**: `if/elif/else`, `while` loop, `for` loop
- **String formatting**: f-strings, alignment
- **Input validation**: type checking, range checking
- **Searching & sorting**: name search, average-based leaderboard

---

## 💡 Possible Improvements (for advanced students)

- Save/load data using files (`json` or `csv`)
- Add subject coefficients (weighted average)
- GUI version using `tkinter`
- Export report cards to PDF
