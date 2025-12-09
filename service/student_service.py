class StudentService:
    def total(self, student):
        return sum(student.marks)

    def average(self, student):
        return self.total(student) / len(student.marks)

    def grade(self, student):
        avg = self.average(student)
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def report_card(self, student):
        total = self.total(student)
        average = self.average(student)
        grade = self.grade(student)

        print("\n--- Report Card ---")
        print(f"Name        : {student.name}")
        print(f"Roll Number : {student.rollno}")
        print(f"Total Marks : {total}")
        print(f"Average     : {average:.2f}")
        print(f"Grade       : {grade}")
