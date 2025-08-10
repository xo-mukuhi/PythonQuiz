# Create a class Student with:
# Attributes: name, student_id, and a dictionary grades (subject → marks).
# Methods:
# add_grade(subject, marks) → adds/updates a grade.
# calculate_average() → returns average marks.
# get_grade() → returns grade letter based on average (A, B, C, D, Fail).
# Demonstrate adding grades and printing results for a student.
class Student:
    def __init__(self,name,student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}
    def add_grade(self,subject,grade):
        self.grades[subject] = grade
    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)
    def get_grade(self):
        average = self.calculate_average()
        if average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"
student1 = Student("Faith Mukuhi", "25/06004")
student1.add_grade('Math',60)
student1.add_grade('English',81)
student1.add_grade('Kiswahili',61)
print(f"Student Name: {student1.name}")
print(f"Student ID: {student1.student_id}")
print(f"Average Marks:", student1.calculate_average())
print(f"Student Grade: {student1.grades}")

