class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def PrintDetails(self):
        print("Student name = ", self.name)
        print("Marks = ", self.marks)

    def calculate_grade(self):
        if (self.marks > 85):
            return 'A'
        if(self.marks >60):
            return 'B'
        if(self.marks >35):
            return 'C'
        else:
            return 'Fail'

student = Student("Rahul", 86)

student.PrintDetails()
print("Grade = ", student.calculate_grade())
    