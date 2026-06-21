class Student:
    def __init__(self,student_id:str, name:str):
        self.student_id=student_id
        self.name=name
        self.grades={}  
    def add_grade(self, subject: str, grade: float):
        self.grades[subject]=grade

    def get_average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades.values())/len(self.grades)

    def get_mention(self) -> str:
        avg=self.get_average()
        if avg>=16:
            return "Excellent"
        elif avg>=14:
            return "Very Good"
        elif avg>=12:
            return "Good"
        elif avg>=10:
            return "Satisfactory"
        else:
            return "Failing"

    def is_passing(self)->bool:
        return self.get_average()>=10

    def print_report(self):
        sep="─" * 44
        print(f"\n  {sep}")
        print(f"  📋  REPORT CARD")
        print(f"  {sep}")
        print(f"  Name       : {self.name}")
        print(f"  Student ID : {self.student_id}")
        print(f"  {sep}")
        if not self.grades:
            print(" No grades recorded yet.")
        else:
            print(f" {'Subject':<20} {'Grade':>6}/20")
            print(f" {'─'*20} {'─'*7}")
            for subject, grade in self.grades.items():
                bar="█" * int(grade / 2)   # visual bar out of 10 chars
                print(f"  {subject:<20} {grade:>6.2f}  {bar}")
            print(f"  {sep}")
            print(f"  Average    : {self.get_average():.2f}/20")
            print(f"  Mention    : {self.get_mention()}")
            status="✔ PASS" if self.is_passing() else "✖ FAIL"
            print(f"  Status     : {status}")

        print(f"  {sep}\n")

    def __str__(self):
        return (f"[{self.student_id}] {self.name:<25} "
                f"Avg: {self.get_average():.2f}/20  "
                f"({self.get_mention()})")
