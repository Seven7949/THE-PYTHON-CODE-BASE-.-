# Problem: Write a class to represent a student with a name and grade.
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

student = Student("Ava", "A")
print(student.name, student.grade)
