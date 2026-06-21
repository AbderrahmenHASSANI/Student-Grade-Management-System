from student import Student
from grade_manager import GradeManager
from display import display_menu, display_banner

def main():
    manager=GradeManager()
    display_banner()
    while True:
        display_menu()
        choice=input("\n➤ Enter your choice (1-8):").strip()
        if choice=="1":
            # Add a new student
            print("\n── Add New Student ──────────────")
            name=input(" Student name : ").strip()
            student_id=input("  Student ID   : ").strip()
            if not name or not student_id:
                print("  ✖  Name and ID cannot be empty.")
                continue
            manager.add_student(Student(student_id, name))

        elif choice=="2":
            # Add grades for a student
            print("\n── Add Grades ───────────────────")
            student_id=input("  Student ID: ").strip()
            student=manager.find_student(student_id)
            if not student:
                print("  ✖  Student not found.")
                continue
            print(f" Adding grades for: {student.name}")
            subject=input("  Subject name : ").strip()
            try:
                grade=float(input("  Grade (0–20) : "))
                if not (0 <= grade <= 20):
                    print("  ✖  Grade must be between 0 and 20.")
                    continue
                student.add_grade(subject, grade)
                print(f"  ✔  Grade added for {subject}.")
            except ValueError:
                print("  ✖  Invalid grade. Please enter a number.")

        elif choice=="3":
            # View a single student's report
            print("\n── Student Report ───────────────")
            student_id=input("  Student ID: ").strip()
            student=manager.find_student(student_id)
            if not student:
                print("  ✖  Student not found.")
            else:
                student.print_report()

        elif choice=="4":
            # View all students
            print("\n── All Students ─────────────────")
            manager.display_all_students()

        elif choice=="5":
            # Class statistics
            print("\n── Class Statistics ─────────────")
            manager.display_statistics()

        elif choice=="6":
            # Top students leaderboard
            print("\n── Leaderboard ──────────────────")
            manager.display_leaderboard()

        elif choice=="7":
            # Search student by name
            print("\n── Search by Name ───────────────")
            keyword=input("  Enter name keyword: ").strip()
            manager.search_by_name(keyword)

        elif choice=="8":
            print("\n  Goodbye! 👋\n")
            break
        else:
            print("  ✖  Invalid choice. Please enter a number from 1 to 8.")

        input("\n  Press Enter to continue...")


if __name__ == "__main__":
    main()
