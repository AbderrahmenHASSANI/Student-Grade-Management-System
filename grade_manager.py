from student import Student
class GradeManager:
    def __init__(self):
        self.students = []    
    def add_student(self,student:Student):
        if self.find_student(student.student_id):
            print(f"  ✖  A student with ID '{student.student_id}' already exists.")
        else:
            self.students.append(student)
            print(f"  ✔  Student '{student.name}' added successfully.")

    def find_student(self, student_id: str) -> Student | None:
        """Return the student with the given ID, or None if not found."""
        for s in self.students:
            if s.student_id==student_id:
                return s
        return None
    def search_by_name(self, keyword: str):
        keyword=keyword.lower()
        results=[s for s in self.students if keyword in s.name.lower()]
        if not results:
            print(f"  No students found matching '{keyword}'.")
        else:
            print(f"\n  Found {len(results)} student(s):\n")
            for s in results:
                status="✔" if s.is_passing() else "✖"
                print(f" {status}  {s}")

    def display_all_students(self):
        """Print a table of all students with their averages."""
        if not self.students:
            print("  No students registered yet.")
            return

        print(f"\n  {'#':<4} {'ID':<12} {'Name':<25} {'Avg':>6}  {'Mention'}")
        print(f"  {'─'*4} {'─'*12} {'─'*25} {'─'*6}  {'─'*12}")
        for i, s in enumerate(self.students, start=1):
            status="✔" if s.is_passing() else "✖"
            avg_str=f"{s.get_average():.2f}" if s.grades else "N/A"
            print(f" {i:<4} {s.student_id:<12} {s.name:<25} "
                  f"{avg_str:>6}  {s.get_mention()}  {status}")
        print(f"\n  Total students: {len(self.students)}")

    def display_statistics(self):
        students_with_grades=[s for s in self.students if s.grades]
        total=len(self.students)
        if total==0:
            print("  No students registered yet.")
            return

        if not students_with_grades:
            print(f"  {total} student(s) registered but no grades entered yet.")
            return

        averages=[s.get_average() for s in students_with_grades]
        class_avg=sum(averages)/len(averages)
        highest=max(averages)
        lowest=min(averages)
        passing=sum(1 for s in students_with_grades if s.is_passing())
        failing=len(students_with_grades) - passing
        best_student=max(students_with_grades, key=lambda s: s.get_average())
        worst_student=min(students_with_grades, key=lambda s: s.get_average())
        print(f"\n  Total students     : {total}")
        print(f"  With grades        : {len(students_with_grades)}")
        print(f"  ─────────────────────────────────")
        print(f"  Class average      : {class_avg:.2f}/20")
        print(f"  Highest average    : {highest:.2f}/20  → {best_student.name}")
        print(f"  Lowest average     : {lowest:.2f}/20  → {worst_student.name}")
        print(f"  ─────────────────────────────────")
        print(f"  ✔ Passing          : {passing} student(s)")
        print(f"  ✖ Failing          : {failing} student(s)")
        mentions = {}
        for s in students_with_grades:
            m=s.get_mention()
            mentions[m]=mentions.get(m, 0) + 1
        print(f"\n  Mention Distribution:")
        for mention, count in sorted(mentions.items()):
            bar = "■" * count
            print(f"    {mention:<14}: {bar} ({count})")

    def display_leaderboard(self, top_n: int = 5):
        students_with_grades=[s for s in self.students if s.grades]
        if not students_with_grades:
            print("  No grades recorded yet.")
            return
        ranked=sorted(students_with_grades,
                        key=lambda s: s.get_average(),
                        reverse=True)
        top=ranked[:top_n]

        medals=["🥇", "🥈", "🥉"]
        print(f"\n  Top {min(top_n, len(top))} Students\n")
        for i, s in enumerate(top):
            medal=medals[i] if i < 3 else f"  {i+1}."
            bar="█" * int(s.get_average() / 2)
            print(f"  {medal}  {s.name:<25} {s.get_average():.2f}/20  {bar}")
