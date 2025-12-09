from dto.student import Student
from service.student_service import StudentService

def main():
    service = StudentService()
    students = []

    
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n <= 0:
                raise ValueError("Number of students must be greater than 0.")
            break
        except ValueError as q:
            print("WARNING", q)

    for i in range(n):
        print(f"\nEnter details for Student {i + 1}:")

        
        while True:
            name = input("Enter student name: ").strip()
            if not name:
                print("WARNING!. Name cannot be empty.")
            elif not name.replace(" ", "").isalpha():
                print("WARNING!. Name must contain only letters.")
            else:
                break

        
        while True:
            try:
                roll_number = int(input("Enter roll number: "))
                if roll_number <= 0:
                    raise ValueError("Roll number must be greather than 0.")
                break
            except ValueError:
                print("WARNING!.Enter a valid  roll number.")

       
        while True:
            try:
                k = int(input("Enter number of subjects: "))
                if k <= 0:
                    raise ValueError("SUBJECT must be grether than 0.")
                break
            except ValueError as e:
                print("WARNING!.", e)

        marks = []
        for j in range(k):
            sub = input(f"Enter the name of subject {j+1}: ").strip()
            while True:
                try:
                    mark = int(input(f"Enter the mark for {sub}: "))
                    if mark < 0 or mark > 100:
                        raise ValueError("Marks must be between 0 & 100.")
                    marks.append(mark)
                    break
                except ValueError as e:
                    print("WARNING!.", e)

        student = Student(name, roll_number, marks)
        students.append(student)

    
    for student in students:
        service.report_card(student)

if __name__ == "__main__":
    main()
